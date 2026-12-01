from __future__ import annotations

from typing import Dict

from .palette import C, color
from .uihelpers import prompt
from .encodings import ENCODINGS

# ─── SHARED CONFIG PROMPT ─────────────────────────────────────
def ask_config():
    """Returns (max_trav, encodings, php_wrappers, threads, timeout, proxies, rps, stop_on_n, headers)."""
    print()
    trav_r   = prompt("Max traversal depth", "8")
    max_trav = int(trav_r) if trav_r.isdigit() else 8
    max_trav = max(0, min(max_trav, 20))

    print()
    print(color("  [*] Available encodings:", C.DIM))
    for k in ENCODINGS:
        print(f"    {color('»', C.DIM)} {color(k, C.CYAN)}")
    print()
    enc_r = prompt("Encodings (comma-separated or 'all')", "none,url,null_byte")
    if enc_r.lower() == "all":
        encodings = list(ENCODINGS.keys())
    elif enc_r:
        encodings = [e.strip() for e in enc_r.split(",") if e.strip() in ENCODINGS]
        if not encodings:
            encodings = ["none", "url", "null_byte"]
    else:
        encodings = ["none", "url", "null_byte"]

    wrap_r      = prompt("Test PHP wrappers?", "y/N")
    php_wrappers = wrap_r.lower() == "y"

    threads_r = prompt("Threads (1–100)", "20")
    threads   = int(threads_r) if threads_r.isdigit() else 20
    threads   = min(max(threads, 1), 100)

    timeout_r = prompt("Request timeout (seconds)", "7")
    try:
        timeout = float(timeout_r) if timeout_r else 7.0
    except ValueError:
        timeout = 7.0
    timeout = max(1.0, min(timeout, 60.0))

    proxy_r = prompt("Proxy URL (skip=blank)", "")
    proxies = proxy_r if proxy_r else None

    rps_r = prompt("Max requests/second (0=unlimited)", "0")
    try:
        rps = float(rps_r) if rps_r else 0.0
    except ValueError:
        rps = 0.0

    stop_r = prompt("Stop after N findings (0=all)", "0")
    stop_on_n = int(stop_r) if stop_r.isdigit() else 0

    headers: Dict[str, str] = {}
    cookie_r = prompt("Cookie header (skip=blank)", "")
    if cookie_r:
        headers["Cookie"] = cookie_r
    auth_r = prompt("Extra Header Name (skip=blank)", "")
    if auth_r:
        headers[auth_r] = prompt(f"Value for {auth_r}", "")

    return max_trav, encodings, php_wrappers, threads, timeout, proxies, rps, stop_on_n, headers

