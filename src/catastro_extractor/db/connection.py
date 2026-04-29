import pathlib

import psycopg
import psycopg_pool

SQL_DIR = pathlib.Path(__file__).parent.parent.parent.parent / "sql"


def create_pool(database_url: str) -> psycopg_pool.AsyncConnectionPool:
    return psycopg_pool.AsyncConnectionPool(
        database_url,
        min_size=2,
        max_size=20,
        open=False,
    )


async def apply_schema(database_url: str) -> None:
    async with await psycopg.AsyncConnection.connect(database_url, autocommit=True) as conn:
        for sql_file in sorted(SQL_DIR.glob("*.sql")):
            sql = sql_file.read_text(encoding="utf-8")
            await conn.execute(sql)
