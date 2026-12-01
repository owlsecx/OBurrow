from __future__ import annotations

import threading
import time

# ─── RATE LIMITER ─────────────────────────────────────────────
class RateLimiter:
    """Token bucket — limits requests per second."""
    def __init__(self, rps: float = 0.0):
        self.rps     = rps
        self._lock   = threading.Lock()
        self._last   = 0.0

    def wait(self) -> None:
        if self.rps <= 0:
            return
        with self._lock:
            interval = 1.0 / self.rps
            elapsed  = time.monotonic() - self._last
            if elapsed < interval:
                time.sleep(interval - elapsed)
            self._last = time.monotonic()

_rate_limiter = RateLimiter()

