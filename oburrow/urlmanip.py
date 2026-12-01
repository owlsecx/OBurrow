from __future__ import annotations

import urllib.error
import urllib.parse
import urllib.request
from typing import List

from .keywords import SUCCESS_KEYWORDS

# ─── URL MANIPULATION ─────────────────────────────────────────
def inject_url(base_url: str, param: str, payload: str) -> str:
    """Inject payload into target URL parameter. Validates URL scheme."""
    parsed = urllib.parse.urlparse(base_url)
    if parsed.scheme not in ("http", "https"):
        raise ValueError(f"Invalid URL scheme: {parsed.scheme!r}")
    qs = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)
    qs[param] = [payload]
    new_q = urllib.parse.urlencode(qs, doseq=True)
    return urllib.parse.urlunparse(parsed._replace(query=new_q))

def validate_url(url: str) -> bool:
    """Basic URL sanity check."""
    try:
        p = urllib.parse.urlparse(url)
        return p.scheme in ("http", "https") and bool(p.netloc)
    except Exception:
        return False

def get_keywords(path: str) -> List[str]:
    """Return best matching keyword list for a file path."""
    for key, kws in SUCCESS_KEYWORDS.items():
        if key in path:
            return kws
    return SUCCESS_KEYWORDS["default"]

