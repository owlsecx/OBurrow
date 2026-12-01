from __future__ import annotations

import signal
import sys
import time
from typing import Any

from .palette import C, clear, color, pause, safe_exit
from .logging_ import logger
from .banner import banner
from .uihelpers import err
from .history import show_history
from .module1 import module_standard_scan
from .module2 import module_single_test
from .module3 import module_payload_gen
from .module4 import module_path_viewer
from .helptext import show_help

# ══════════════════════════════════════════════════════════════
# MAIN MENU
# ══════════════════════════════════════════════════════════════
def main_menu() -> None:
    # Graceful SIGINT handler
    def _sigint(sig: int, frame: Any) -> None:
        print(color("\n\n  [!] Interrupted. Exiting...\n", C.YELLOW))
        sys.exit(0)

    signal.signal(signal.SIGINT, _sigint)

    while True:
        clear()
        banner()
        print(color("  [1]", C.GREEN)  + color("  Standard Scan     ", C.WHITE) + color("— Full LFI scan, Linux/Windows/custom paths", C.DIM))
        print(color("  [2]", C.GREEN)  + color("  Single Path Test  ", C.WHITE) + color("— Deep-test one file with all encodings",     C.DIM))
        print(color("  [3]", C.GREEN)  + color("  Payload Generator ", C.WHITE) + color("— Build & export payload wordlist",            C.DIM))
        print(color("  [4]", C.GREEN)  + color("  Path Viewer       ", C.WHITE) + color("— Browse built-in path library",               C.DIM))
        print(color("  [5]", C.GREEN)  + color("  History           ", C.WHITE) + color("— View & manage past sessions",                C.DIM))
        print(color("  [H]", C.YELLOW) + color("  Help              ", C.WHITE) + color("— Usage guide & encoding reference",           C.DIM))
        print(color("  [X]", C.RED)    + color("  Exit", C.WHITE))
        print()
        print(color("─" * 62, C.CYAN))
        try:
            choice = input(color("[»] Select option: ", C.YELLOW)).strip().upper()
        except (EOFError, KeyboardInterrupt):
            choice = "X"

        menu_map = {
            "1": module_standard_scan,
            "2": module_single_test,
            "3": module_payload_gen,
            "4": module_path_viewer,
            "5": show_history,
            "H": lambda: (clear(), banner(), show_help()),
        }

        if choice == "X":
            safe_exit()
        elif choice in menu_map:
            clear()
            try:
                menu_map[choice]()
            except KeyboardInterrupt:
                print(color("\n  [!] Module interrupted.", C.YELLOW))
            except Exception as exc:
                err(f"Unexpected error in module: {exc}")
                logger.exception("Unhandled exception in module %s", choice)
            pause()
        else:
            print(color("  [✘] Invalid option. Type H for help.", C.RED))
            time.sleep(0.8)

