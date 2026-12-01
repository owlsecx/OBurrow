from __future__ import annotations

from .palette import C, color

# ─── UI HELPERS ───────────────────────────────────────────────
def print_header(title: str) -> None:
    print()
    print(color("─" * 62, C.CYAN))
    print(color(f"  {title}", C.BOLD + C.CYAN))
    print(color("─" * 62, C.CYAN))

def section(title: str) -> None:
    print()
    print(color(f"  ┌─ {title}", C.YELLOW + C.BOLD))

def ok(msg: str)     -> None: print(f"  {color('[✔]', C.GREEN)} {color(msg, C.WHITE)}")
def err(msg: str)    -> None: print(f"  {color('[✘]', C.RED)} {color(msg, C.WHITE)}")
def info(msg: str)   -> None: print(f"  {color('[*]', C.YELLOW)} {color(msg, C.DIM)}")
def vuln(msg: str)   -> None: print(f"  {color('[VULN]', C.RED + C.BOLD)} {color(msg, C.RED + C.BOLD)}")
def warn(msg: str)   -> None: print(f"  {color('[!]', C.ORANGE)} {color(msg, C.WHITE)}")
def tested(msg: str) -> None: print(f"  {color('[~]', C.DIM)} {color(msg, C.DIM)}")

def prompt(msg: str, default: str = "") -> str:
    """Consistent prompt with optional default hint."""
    hint = f" [{color(default, C.DIM)}]" if default else ""
    try:
        raw = input(color(f"  [»] {msg}{hint}: ", C.CYAN)).strip()
    except (EOFError, KeyboardInterrupt):
        return default
    return raw if raw else default

