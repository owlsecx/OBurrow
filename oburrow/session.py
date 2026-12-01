from __future__ import annotations

import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional, Tuple

from . import deps_compat

# ─── HTTP SESSION (thread-local) ──────────────────────────────
_tls = threading.local()

def _get_session(proxies: Optional[str] = None) -> Any:
    """Return a per-thread requests.Session for connection pooling."""
    if not deps_compat.HAVE_REQUESTS:
        return None
    sess = getattr(_tls, "session", None)
    if sess is None:
        sess = deps_compat.requests.Session()
        sess.verify = False
        adapter = deps_compat.requests.adapters.HTTPAdapter(
            pool_connections=10,
            pool_maxsize=20,
            max_retries=0,
        )
        sess.mount("http://", adapter)
        sess.mount("https://", adapter)
        _tls.session = sess
    if proxies:
        sess.proxies = {"http": proxies, "https": proxies}
    else:
        sess.proxies = {}
    return sess

DEFAULT_HEADERS: Dict[str, str] = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate",
    "Connection": "keep-alive",
}

def http_get(
    url: str,
    timeout: float = 7.0,
    proxies: Optional[str] = None,
    headers: Optional[Dict[str, str]] = None,
    verify: bool = False,
    retries: int = 1,
) -> Tuple[int, int, str]:
    """
    Unified HTTP GET.
    Returns (status_code, content_length_bytes, response_body).
    Raises on network error after retries.
    """
    hdrs = {**DEFAULT_HEADERS}
    if headers:
        hdrs.update(headers)

    last_exc: Optional[Exception] = None
    for attempt in range(max(1, retries)):
        try:
            if deps_compat.HAVE_REQUESTS:
                sess = _get_session(proxies)
                r = sess.get(url, timeout=timeout, headers=hdrs, allow_redirects=True)
                return r.status_code, len(r.content), r.text
            else:
                ctx = ssl.create_default_context()
                ctx.check_hostname = False
                ctx.verify_mode = ssl.CERT_NONE
                req = urllib.request.Request(url, headers=hdrs)
                opener_args = []
                if proxies:
                    opener_args.append(urllib.request.ProxyHandler(
                        {"http": proxies, "https": proxies}))
                opener_args.append(urllib.request.HTTPSHandler(context=ctx))
                opener = urllib.request.build_opener(*opener_args)
                with opener.open(req, timeout=timeout) as resp:
                    raw = resp.read()
                    body = raw.decode("utf-8", errors="replace")
                    return resp.getcode(), len(raw), body
        except Exception as exc:
            last_exc = exc
            if attempt < retries - 1:
                time.sleep(0.2)

    raise last_exc  # type: ignore[misc]

