import io
import zipfile
from xml.etree import ElementTree as ET

import httpx
import psycopg_pool
from lxml import etree
from tqdm import tqdm

from catastro_extractor.db.models import Parcela
from catastro_extractor.db.repository import (
    get_done_inspire_keys,
    mark_done,
    mark_error,
    upsert_parcela,
)
from catastro_extractor.utils.logging import get_logger

logger = get_logger(__name__)

INSPIRE_FEED = "https://www.catastro.hacienda.gob.es/INSPIRE/CadastralParcels/ES.SDGC.CP.atom.xml"

_ATOM = "http://www.w3.org/2005/Atom"
_CP = "http://inspire.ec.europa.eu/schemas/cp/4.0"

_PARCEL_TAG = f"{{{_CP}}}CadastralParcel"
_NAT_REF = f"{{{_CP}}}nationalCadastralReference"
_AREA_VAL = f"{{{_CP}}}areaValue"


def _a(tag: str) -> str:
    return f"{{{_ATOM}}}{tag}"


async def run(pool: psycopg_pool.AsyncConnectionPool, http: httpx.AsyncClient) -> None:
    logger.info("inspire_start", feed=INSPIRE_FEED)

    resp = await http.get(INSPIRE_FEED)
    resp.raise_for_status()
    top = ET.fromstring(resp.content)

    # Collect province sub-feed URLs (rel="enclosure", type contains "atom")
    sub_feeds: list[str] = []
    for entry in top.findall(_a("entry")):
        for link in entry.findall(_a("link")):
            href = link.get("href", "")
            if link.get("rel") == "enclosure" and "atom" in link.get("type", "").lower():
                sub_feeds.append(href)
                break
        else:
            # fallback: use <id> if it looks like a sub-feed
            entry_id = (entry.findtext(_a("id")) or "").strip()
            if entry_id and "atom" in entry_id.lower() and entry_id not in sub_feeds:
                sub_feeds.append(entry_id)

    logger.info("inspire_province_feeds", count=len(sub_feeds))

    # Collect (key, download_url) for each municipality
    mun_entries: list[tuple[str, str]] = []
    for sf_url in sub_feeds:
        resp = await http.get(sf_url)
        resp.raise_for_status()
        sf = ET.fromstring(resp.content)

        for entry in sf.findall(_a("entry")):
            key = (entry.findtext(_a("id")) or "").strip()
            dl_url: str | None = None
            for link in entry.findall(_a("link")):
                href = link.get("href", "")
                mime = link.get("type", "")
                rel = link.get("rel", "")
                if rel == "enclosure" and (
                    "zip" in mime.lower() or href.lower().endswith(".zip")
                ):
                    dl_url = href
                    break
            if key and dl_url:
                mun_entries.append((key, dl_url))

    logger.info("inspire_total_municipalities", count=len(mun_entries))

    async with pool.connection() as conn:
        done = await get_done_inspire_keys(conn)

    pending = [(k, u) for k, u in mun_entries if k not in done]
    logger.info("inspire_pending", count=len(pending))

    progress = tqdm(total=len(pending), desc="INSPIRE parcelas", unit="mun")
    for key, url in pending:
        try:
            n = await _process_municipality(pool, http, url)
            async with pool.connection() as conn:
                await mark_done(conn, "inspire", key)
            logger.debug("inspire_mun_done", key=key, parcelas=n)
        except Exception as exc:
            async with pool.connection() as conn:
                await mark_error(conn, "inspire", key, str(exc))
            logger.warning("inspire_mun_error", key=key, error=str(exc))
        finally:
            progress.update(1)


async def _process_municipality(
    pool: psycopg_pool.AsyncConnectionPool,
    http: httpx.AsyncClient,
    url: str,
) -> int:
    resp = await http.get(url)
    resp.raise_for_status()

    total = 0
    with zipfile.ZipFile(io.BytesIO(resp.content)) as zf:
        gml_names = [n for n in zf.namelist() if n.lower().endswith(".gml")]
        for gml_name in gml_names:
            parcelas = _parse_parcelas(zf.read(gml_name))
            if not parcelas:
                continue
            async with pool.connection() as conn:
                async with conn.transaction():
                    for p in parcelas:
                        await upsert_parcela(conn, p)
            total += len(parcelas)

    return total


def _parse_parcelas(gml_bytes: bytes) -> list[Parcela]:
    parcelas: list[Parcela] = []
    try:
        context = etree.iterparse(
            io.BytesIO(gml_bytes), events=("end",), tag=_PARCEL_TAG, recover=True
        )
        for _, elem in context:
            rc_el = elem.find(f".//{_NAT_REF}")
            area_el = elem.find(f".//{_AREA_VAL}")

            rc = rc_el.text.strip() if rc_el is not None and rc_el.text else None
            if not rc:
                elem.clear()
                continue

            area: float | None = None
            if area_el is not None and area_el.text:
                try:
                    area = float(area_el.text)
                except ValueError:
                    pass

            parcelas.append(Parcela(rc=rc, area_m2=area))
            elem.clear()
    except etree.XMLSyntaxError as exc:
        logger.warning("gml_parse_error", error=str(exc))

    return parcelas
