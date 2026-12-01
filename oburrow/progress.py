from __future__ import annotations

import sys
import threading
import time

from .palette import C, color

# ─── PROGRESS TRACKER ─────────────────────────────────────────
class _Counter:
    __slots__ = ("n", "found", "errors", "_lock")

    def __init__(self) -> None:
        self.n      = 0
        self.found  = 0
        self.errors = 0
        self._lock  = threading.Lock()

    def inc(self, found: bool = False, error: bool = False) -> None:
        with self._lock:
            self.n += 1
            if found:  self.found  += 1
            if error:  self.errors += 1

def _prog(counter: _Counter, total: int, stop: threading.Event) -> None:
    while not stop.is_set():
        n = counter.n; f = counter.found; e = counter.errors
        pct    = n / max(total, 1) * 100
        filled = int(n / max(total, 1) * 30)
        bar    = color("█" * filled, C.CYAN) + color("░" * (30 - filled), C.DIM)
        f_clr  = C.RED + C.BOLD if f > 0 else C.DIM
        e_clr  = C.ORANGE if e > 0 else C.DIM
        sys.stdout.write(
            f"\r  {color('[»]', C.CYAN)} {bar}  "
            f"{color(str(n), C.WHITE)}/{color(str(total), C.DIM)}  "
            f"Vulns: {color(str(f), f_clr)}  "
            f"Errs: {color(str(e), e_clr)}  "
            f"{color(f'{pct:.0f}%', C.YELLOW)}   "
        )
        sys.stdout.flush()
        time.sleep(0.12)
    sys.stdout.write("\r" + " " * 80 + "\r")
    sys.stdout.flush()

