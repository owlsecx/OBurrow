from __future__ import annotations

import os
import sys
from datetime import datetime

# ─── COLORS ──────────────────────────────────────────────────
class C:
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"
    DIM     = "\033[2m"
    ORANGE  = "\033[38;5;214m"
    ITALIC  = "\033[3m"

    @staticmethod
    def supports_color() -> bool:
        """Check if terminal supports ANSI colors."""
        if os.getenv("NO_COLOR") or not sys.stdout.isatty():
            return False
        return True

_COLOR_ENABLED = C.supports_color()

def color(text: str, clr: str) -> str:
    """Apply color only if terminal supports it."""
    if _COLOR_ENABLED:
        return f"{clr}{text}{C.RESET}"
    return text

def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")

def pause() -> None:
    try:
        input(color("\n  [↩] Press Enter to return to main menu...", C.YELLOW))
    except (EOFError, KeyboardInterrupt):
        pass

def stamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def safe_exit(code: int = 0) -> None:
    print(color("\n  [✔] Goodbye! — owlsec.org\n", C.GREEN))
    sys.exit(code)

