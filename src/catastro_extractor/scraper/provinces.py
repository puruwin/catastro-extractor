import psycopg_pool
from tqdm import tqdm

from catastro_extractor.api.client import CatastroClient
from catastro_extractor.api.endpoints import get_provincias
from catastro_extractor.api.parsers import parse_provincia
from catastro_extractor.db.repository import mark_done, upsert_provincia
from catastro_extractor.utils.logging import get_logger

logger = get_logger(__name__)


async def run(pool: psycopg_pool.AsyncConnectionPool, client: CatastroClient) -> None:
    logger.info("scraping_provinces_start")
    raw_list = await get_provincias(client)
    provincias = [parse_provincia(r) for r in raw_list]

    async with pool.connection() as conn:
        async with conn.transaction():
            for p in tqdm(provincias, desc="Provincias", unit="prov"):
                await upsert_provincia(conn, p)
            await mark_done(conn, "provincias", "all")

    logger.info("scraping_provinces_done", count=len(provincias))
