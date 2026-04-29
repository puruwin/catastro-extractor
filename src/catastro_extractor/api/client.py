import asyncio
import logging

import httpx
from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)

from catastro_extractor.config import Settings
from catastro_extractor.utils.rate_limiter import RateLimiter

BASE_CALLEJERO = (
    "https://ovc.catastro.meh.es/OVCServWeb/OVCWcfCallejero/COVCCallejero.svc/json/"
)

logger = logging.getLogger(__name__)


class CatastroAPIError(Exception):
    def __init__(self, code: str, message: str):
        self.code = code
        super().__init__(f"[{code}] {message}")


class RateLimitedError(Exception):
    """403/429 from the API — caller should back off."""


class CatastroClient:
    def __init__(self, limiter: RateLimiter, settings: Settings):
        self._limiter = limiter
        self._settings = settings
        self._client: httpx.AsyncClient | None = None

    async def __aenter__(self) -> "CatastroClient":
        self._client = httpx.AsyncClient(
            timeout=self._settings.request_timeout,
            headers={"Accept": "application/json"},
            follow_redirects=True,
        )
        return self

    async def __aexit__(self, *args: object) -> None:
        if self._client:
            await self._client.aclose()

    async def get(self, base: str, path: str, params: dict, check_errors: bool = True) -> dict:
        data = await self._get_with_retry(base + path, params)
        if check_errors:
            _check_catastro_error(data)
        return data

    @retry(
        # Many attempts: cada 403 activa un cooldown de varios minutos, así que
        # no queremos quedarnos sin reintentos tras uno o dos 403 seguidos.
        stop=stop_after_attempt(20),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type(
            (httpx.TransportError, httpx.TimeoutException, RateLimitedError)
        ),
        reraise=True,
    )
    async def _get_with_retry(self, url: str, params: dict) -> dict:
        # acquire() bloquea durante el cooldown, por eso está dentro del retry
        await self._limiter.acquire()
        assert self._client is not None
        async with self._limiter.semaphore:
            resp = await self._client.get(url, params=params)
            if resp.status_code in (403, 429):
                await self._limiter.notify_rate_limited()
                raise RateLimitedError(f"HTTP {resp.status_code}")
            if resp.status_code >= 500:
                resp.raise_for_status()
            resp.raise_for_status()
            return resp.json()


def _check_catastro_error(data: dict) -> None:
    err = data.get("lerr") or data.get("err")
    if not err:
        return
    if isinstance(err, dict):
        err = [err]
    for e in err:
        cod = str(e.get("cod", ""))
        des = e.get("des", "")
        if cod and cod != "0":
            raise CatastroAPIError(cod, des)
