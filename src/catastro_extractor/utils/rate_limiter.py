import asyncio
import logging
import time

logger = logging.getLogger(__name__)


class RateLimiter:
    def __init__(
        self,
        max_concurrent: int = 3,
        max_per_second: float = 1.0,
        cooldown_seconds: float = 300.0,
    ):
        self.semaphore = asyncio.Semaphore(max_concurrent)
        self._rate = max_per_second
        self._tokens = max_per_second
        self._last_refill = time.monotonic()
        self._lock = asyncio.Lock()
        self._cooldown_seconds = cooldown_seconds
        self._cooldown_until: float = 0.0

    def get_semaphore(self) -> asyncio.Semaphore:
        return self.semaphore

    async def notify_rate_limited(self) -> None:
        """Call when the API returns 403/429 to pause all requests globally."""
        async with self._lock:
            now = time.monotonic()
            new_until = now + self._cooldown_seconds
            if new_until > self._cooldown_until:
                self._cooldown_until = new_until
                self._tokens = 0
                resume_in = int(self._cooldown_seconds)
                logger.warning(
                    "rate_limited_cooldown",
                    cooldown_seconds=resume_in,
                    message=f"API devolvió 403 — pausando {resume_in}s antes de continuar",
                )

    async def acquire(self) -> None:
        while True:
            async with self._lock:
                now = time.monotonic()
                if now < self._cooldown_until:
                    wait = self._cooldown_until - now
                else:
                    elapsed = now - self._last_refill
                    self._tokens = min(self._rate, self._tokens + elapsed * self._rate)
                    self._last_refill = now
                    if self._tokens >= 1:
                        self._tokens -= 1
                        return
                    wait = (1 - self._tokens) / self._rate
            # Cap sleep so we don't overshoot by too much
            await asyncio.sleep(min(wait, 30))
