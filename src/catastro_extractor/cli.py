import asyncio
import selectors
import sys

import click

from catastro_extractor.config import settings
from catastro_extractor.db.connection import apply_schema, create_pool
from catastro_extractor.utils.logging import configure_logging, get_logger
from catastro_extractor.utils.rate_limiter import RateLimiter

logger = get_logger(__name__)


def _selector_loop() -> asyncio.SelectorEventLoop:
    return asyncio.SelectorEventLoop(selectors.SelectSelector())


def _run_async(coro):
    """Run a coroutine using SelectorEventLoop, required for psycopg3 on Windows."""
    if sys.platform == "win32":
        asyncio.run(coro, loop_factory=_selector_loop)
    else:
        asyncio.run(coro)


@click.group()
def main() -> None:
    """catastro-extractor: scrape the Spanish cadastre into PostgreSQL."""
    configure_logging(settings.log_level)


@main.command("init-db")
def cmd_init_db() -> None:
    """Create extensions, tables, indexes and the autocomplete view."""
    _run_async(apply_schema(settings.database_url))
    click.echo("Schema applied successfully.")


@main.command("scrape")
@click.argument(
    "phase",
    type=click.Choice(["provinces", "municipios", "vias", "inspire", "all"]),
)
@click.option(
    "--concurrency",
    default=None,
    type=int,
    help="Max concurrent HTTP requests (overrides .env).",
)
def cmd_scrape(phase: str, concurrency: int | None) -> None:
    """Run a scraping phase. Use 'all' to run phases 1–3 sequentially."""
    effective = concurrency or settings.max_concurrency
    _run_async(_run(phase, effective))


async def _run(phase: str, concurrency: int) -> None:
    import httpx

    from catastro_extractor.api.client import CatastroClient
    from catastro_extractor.scraper import inspire, municipios, provinces, vias

    limiter = RateLimiter(concurrency, settings.max_requests_per_second, settings.cooldown_seconds)
    pool = create_pool(settings.database_url)
    await pool.open()

    try:
        async with CatastroClient(limiter, settings) as client:
            if phase in ("provinces", "all"):
                await provinces.run(pool, client)
            if phase in ("municipios", "all"):
                await municipios.run(pool, client)
            if phase in ("vias", "all"):
                await vias.run(pool, client)
        if phase in ("inspire", "all"):
            async with httpx.AsyncClient(
                timeout=httpx.Timeout(connect=30, read=300, write=30, pool=30),
                follow_redirects=True,
                headers={"Accept": "application/xml, application/zip, */*"},
            ) as http:
                await inspire.run(pool, http)
    finally:
        await pool.close()
