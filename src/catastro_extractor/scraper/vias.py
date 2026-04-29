import asyncio

import psycopg_pool
from tqdm import tqdm

from catastro_extractor.api.client import CatastroAPIError, CatastroClient
from catastro_extractor.api.endpoints import get_vias
from catastro_extractor.api.parsers import parse_via
from catastro_extractor.db.repository import (
    get_pending_municipios,
    mark_done,
    mark_error,
    upsert_via,
)
from catastro_extractor.utils.logging import get_logger

logger = get_logger(__name__)

BATCH_SIZE = 500


async def run(pool: psycopg_pool.AsyncConnectionPool, client: CatastroClient) -> None:
    async with pool.connection() as conn:
        pending = await get_pending_municipios(conn)

    logger.info("vias_pending", count=len(pending))
    progress = tqdm(total=len(pending), desc="Vias", unit="muni")

    for i in range(0, len(pending), BATCH_SIZE):
        batch = pending[i : i + BATCH_SIZE]
        async with asyncio.TaskGroup() as tg:
            for cpine, cm, pnombre, mnombre in batch:
                tg.create_task(
                    _scrape_vias_for_municipio(pool, client, cpine, cm, pnombre, mnombre, progress)
                )


async def _scrape_vias_for_municipio(
    pool: psycopg_pool.AsyncConnectionPool,
    client: CatastroClient,
    cpine: str,
    cm: str,
    pnombre: str,
    mnombre: str,
    progress: tqdm,
) -> None:
    key = f"{cpine}:{cm}"
    try:
        raw_list = await get_vias(client, pnombre, mnombre)
        vias = [parse_via(r, cpine, cm) for r in raw_list]
        async with pool.connection() as conn:
            async with conn.transaction():
                for v in vias:
                    await upsert_via(conn, v)
                await mark_done(conn, "vias", key)
    except CatastroAPIError as exc:
        async with pool.connection() as conn:
            await mark_error(conn, "vias", key, str(exc))
        logger.warning("vias_error", cpine=cpine, cm=cm, error=str(exc))
    except Exception as exc:
        logger.error("vias_unexpected_error", cpine=cpine, cm=cm, error=str(exc))
    finally:
        progress.update(1)
