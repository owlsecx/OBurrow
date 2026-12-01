from __future__ import annotations

import sys

from .palette import C, color
from .logging_ import logger
from .menu import main_menu

def main():
    try:
        main_menu()
    except KeyboardInterrupt:
        print(color("\n\n  [!] Keyboard interrupt. Bye!\n", C.YELLOW))
        sys.exit(0)
    except Exception as exc:
        print(color(f"\n  [✘] Fatal error: {exc}\n", C.RED))
        logger.exception("Fatal unhandled exception")
        sys.exit(1)
