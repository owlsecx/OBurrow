from __future__ import annotations

import sys

__version__ = "1.1.0"
TOOL_NAME = "OBurrow"
DEV = "khaled.s.haddad"
SITE = "owlsec.org"

# ─── PYTHON VERSION CHECK ────────────────────────────────────
if sys.version_info < (3, 8):
    print("[!] OBurrow requires Python 3.8 or later.")
    sys.exit(1)

