from __future__ import annotations

import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict

# ─── ENCODINGS ────────────────────────────────────────────────
ENCODINGS: Dict[str, Any] = {
    "none":          lambda s: s,
    "url":           lambda s: urllib.parse.quote(s, safe=""),
    "double_url":    lambda s: urllib.parse.quote(urllib.parse.quote(s, safe=""), safe=""),
    "unicode":       lambda s: s.replace("../", "..%c0%af"),
    "unicode_alt":   lambda s: s.replace("../", "..%c1%9c"),
    "null_byte":     lambda s: s + "%00",
    "dot_dot_slash": lambda s: s.replace("../", "..%2F"),
    "backslash":     lambda s: s.replace("/", "\\"),
    "mixed_case":    lambda s: s.replace("../", "..%2f"),
    "overlong_utf8": lambda s: s.replace("/", "%c0%af"),
}

