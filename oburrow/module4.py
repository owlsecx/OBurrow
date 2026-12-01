from __future__ import annotations

from .palette import C, color
from .uihelpers import err, print_header, prompt, section
from .payloads import LINUX_PATHS, PHP_WRAPPERS, WINDOWS_PATHS

# ══════════════════════════════════════════════════════════════
# MODULE 4 — PATH VIEWER
# ══════════════════════════════════════════════════════════════
def module_path_viewer() -> None:
    print_header("Path Reference — Built-in Payloads")
    section("Categories")
    print(color("  [1]", C.GREEN) + color("  Linux / Unix paths", C.WHITE)  + color(f"  ({len(LINUX_PATHS)})", C.DIM))
    print(color("  [2]", C.GREEN) + color("  Windows paths",      C.WHITE)  + color(f"  ({len(WINDOWS_PATHS)})", C.DIM))
    print(color("  [3]", C.GREEN) + color("  PHP Wrappers",        C.WHITE) + color(f"  ({len(PHP_WRAPPERS)})", C.DIM))
    print()
    ch = prompt("Choose", "1")
    if ch == "1":
        section(f"Linux Paths ({len(LINUX_PATHS)})")
        for i, p in enumerate(LINUX_PATHS, 1):
            print(f"  {color(f'{i}. ', C.DIM)}{color(p, C.CYAN)}")
    elif ch == "2":
        section(f"Windows Paths ({len(WINDOWS_PATHS)})")
        for i, p in enumerate(WINDOWS_PATHS, 1):
            print(f"  {color(f'{i}. ', C.DIM)}{color(p, C.YELLOW)}")
    elif ch == "3":
        section(f"PHP Wrappers ({len(PHP_WRAPPERS)})")
        for i, p in enumerate(PHP_WRAPPERS, 1):
            print(f"  {color(f'{i}. ', C.DIM)}{color(p, C.MAGENTA)}")
    else:
        err("Invalid choice.")

