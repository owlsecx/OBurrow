from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List

from .palette import C, color, stamp
from .logging_ import logger
from .uihelpers import err, ok, print_header, prompt, section

# ─── HISTORY ──────────────────────────────────────────────────
HISTORY_FILE = Path.home() / ".oburrow_history.json"
MAX_HISTORY  = 200

@dataclass
class HistoryEntry:
    timestamp: str
    target:    str
    param:     str
    total:     int
    found:     int
    duration:  float

def log_session(target: str, param: str, total: int, found: int, duration: float) -> None:
    try:
        history: List[Dict[str, Any]] = []
        if HISTORY_FILE.exists():
            try:
                history = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
                if not isinstance(history, list):
                    history = []
            except json.JSONDecodeError:
                history = []
        entry = asdict(HistoryEntry(
            timestamp=stamp(), target=target, param=param,
            total=total, found=found, duration=round(duration, 2),
        ))
        history.append(entry)
        HISTORY_FILE.write_text(
            json.dumps(history[-MAX_HISTORY:], indent=2),
            encoding="utf-8",
        )
        logger.info("Session logged: target=%s found=%d/%d", target, found, total)
    except Exception as exc:
        logger.warning("Failed to log session: %s", exc)

def show_history() -> None:
    print_header("Scan History")
    if not HISTORY_FILE.exists():
        err("No history found.")
        return
    try:
        history: List[Dict[str, Any]] = json.loads(
            HISTORY_FILE.read_text(encoding="utf-8")
        )
        if not isinstance(history, list):
            raise ValueError
    except Exception:
        err("Could not read history (corrupt file).")
        return

    section(f"Records — {len(history)} total (showing last 25)")
    print(color(f"    {'Timestamp':<21} {'Target':<32} {'Param':<10} {'Found'}", C.DIM))
    print(color("  " + "─" * 60, C.DIM))
    for e in history[-25:]:
        found_val = int(e.get("found", 0))
        found_clr = C.RED + C.BOLD if found_val > 0 else C.DIM
        tgt  = str(e.get("target", ""))[:30]
        par  = str(e.get("param",  ""))[:10]
        ts   = str(e.get("timestamp", ""))[:19]
        print(
            f"    {color(ts, C.WHITE)}  "
            f"{color(f'{tgt:<32}', C.CYAN)}"
            f"{color(f'{par:<10}', C.DIM)}"
            f"{color(str(found_val), found_clr)}"
        )

    print()
    clear_r = prompt("Clear all history? [y/N]", "N")
    if clear_r.lower() == "y":
        HISTORY_FILE.unlink(missing_ok=True)
        ok("History cleared.")

