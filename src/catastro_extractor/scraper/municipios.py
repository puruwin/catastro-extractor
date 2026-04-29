import asyncio

import psycopg_pool
from tqdm import tqdm

from catastro_extractor.api.client import CatastroAPIError, CatastroClient
from catastro_extractor.api.endpoints import get_municipios, get_provincias
from catastro_extractor.api.parsers import parse_municipio, parse_provincia
from catastro_extractor.db.repository import mark_done, mark_error, upsert_municipio
from catastro_extractor.utils.logging import get_logger

logger = get_logger(__name__)


async def run(pool: psycopg_pool.AsyncConnectionPool, client: CatastroClient) -> None:
    raw_provs = await get_provincias(client)
    provincias = [parse_provincia(r) for r in raw_provs]
    progress = tqdm(total=len(provincias), desc="Municipios", unit="prov")

    BATCH = 50
    for i in range(0, len(provincias), BATCH):
        batch = provincias[i : i + BATCH]
        async with asyncio.TaskGroup() as tg:
            for p in batch:
                tg.create_task(
                    _scrape_municipios_for_provincia(pool, client, p.cpine, p.nombre, progress)
                )


async def _scrape_municipios_for_provincia(
    pool: psycopg_pool.AsyncConnectionPool,
    client: CatastroClient,
    cpine: str,
    pnombre: str,
    progress: tqdm,
) -> None:
    try:
        raw_list = await get_municipios(client, pnombre)
        munis = [parse_municipio(r, cpine) for r in raw_list]
        async with pool.connection() as conn:
            async with conn.transaction():
                for m in munis:
                    await upsert_municipio(conn, m)
                await mark_done(conn, "municipios", cpine)
        logger.info("municipios_done", cpine=cpine, pnombre=pnombre, count=len(munis))
    except CatastroAPIError as exc:
        async with pool.connection() as conn:
            await mark_error(conn, "municipios", cpine, str(exc))
        logger.warning("municipios_error", cpine=cpine, error=str(exc))
    except Exception as exc:
        logger.error("municipios_unexpected_error", cpine=cpine, error=str(exc))
    finally:
        progress.update(1)
