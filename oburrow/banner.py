from __future__ import annotations

from . import deps_compat
from .constants import DEV, SITE, __version__
from .palette import C, color

# ─── BANNER ──────────────────────────────────────────────────
BANNER_ART = r"""
  ██████╗ ██████╗ ██╗   ██╗██████╗ ██████╗  ██████╗ ██╗    ██╗
 ██╔═══██╗██╔══██╗██║   ██║██╔══██╗██╔══██╗██╔═══██╗██║    ██║
 ██║   ██║██████╔╝██║   ██║██████╔╝██████╔╝██║   ██║██║ █╗ ██║
 ██║   ██║██╔══██╗██║   ██║██╔══██╗██╔══██╗██║   ██║██║███╗██║
 ╚██████╔╝██████╔╝╚██████╔╝██║  ██║██║  ██║╚██████╔╝╚███╔███╔╝
  ╚═════╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝  ╚══╝╚══╝
"""

def banner() -> None:
    print(color(BANNER_ART, C.CYAN))
    print(color(f"           Local File Inclusion Hunter  v{__version__}", C.MAGENTA))
    print(color("   Traversal | Encode | Diff | Fuzz | Report | Retry", C.WHITE))
    print()
    engine = (
        color("requests ✔  (session pooling active)", C.GREEN)
        if deps_compat.HAVE_REQUESTS
        else color("urllib fallback — pip install requests for best performance", C.YELLOW)
    )
    print(
        color("  Author  : ", C.DIM) + color(DEV, C.CYAN) +
        color("   |   Website : ", C.DIM) + color(SITE, C.CYAN)
    )
    print(color("  Engine  : ", C.DIM) + engine)
    print(color("─" * 62, C.CYAN))
    print()

