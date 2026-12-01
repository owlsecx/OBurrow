from __future__ import annotations

import logging
from pathlib import Path

# ─── LOGGING SETUP ────────────────────────────────────────────
LOG_FILE = Path.home() / ".oburrow.log"
logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("oburrow")

