from __future__ import annotations

import hashlib
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from . import ratelimit
from .palette import C, color
from .logging_ import logger
from .session import http_get
from .uihelpers import info, section, warn
from .history import log_session
from .payloads import PHP_WRAPPERS
from .urlmanip import get_keywords, inject_url
from .paygen import PayloadTuple, generate_payloads
from .ratelimit import RateLimiter
from .progress import _Counter, _prog

# ─── CORE SCAN ────────────────────────────────────────────────
@dataclass
class Finding:
    url:      str
    payload:  str
    encoding: str
    depth:    int
    path:     str
    keyword:  str
    status:   int
    size:     int
    checksum: str = field(default="")

    def __post_init__(self) -> None:
        if not self.checksum:
            self.checksum = hashlib.md5(
                f"{self.path}{self.encoding}{self.depth}".encode()
            ).hexdigest()[:8]

def run_lfi_scan(
    target_url:    str,
    param:         str,
    paths:         List[str],
    max_traversal: int,
    timeout:       float,
    threads:       int,
    encodings:     List[str],
    php_wrappers:  bool,
    diff_mode:     bool,
    baseline_size: int,
    verbose:       bool,
    proxies:       Optional[str],
    rps:           float = 0.0,
    stop_on_n:     int = 0,
    extra_headers: Optional[Dict[str, str]] = None,
    min_status:    int = 200,
    max_status:    int = 399,
) -> Tuple[List[Finding], int, float]:
    """
    Main scan engine. Returns (findings, total_payloads, duration_seconds).
    """
    ratelimit._rate_limiter = RateLimiter(rps)

    # Build all payloads (wrappers once, not per path)
    all_payloads: List[PayloadTuple] = []
    for path in paths:
        all_payloads.extend(
            generate_payloads(path, max_traversal, encodings, wrappers=False)
        )
    if php_wrappers:
        seen_p = {p[0] for p in all_payloads}
        for w in PHP_WRAPPERS:
            if w not in seen_p:
                all_payloads.append((w, "php_wrapper", 0, w))
                seen_p.add(w)
    total = len(all_payloads)

    section("Scan Configuration")
    print(f"    {color('Target    :', C.CYAN)} {color(target_url, C.WHITE + C.BOLD)}")
    print(f"    {color('Parameter :', C.CYAN)} {color(param, C.WHITE)}")
    print(f"    {color('Paths     :', C.CYAN)} {color(str(len(paths)), C.WHITE)}")
    print(f"    {color('Payloads  :', C.CYAN)} {color(f'{total:,}', C.WHITE)}")
    print(f"    {color('Traversal :', C.CYAN)} {color(f'0–{max_traversal}', C.WHITE)}")
    print(f"    {color('Threads   :', C.CYAN)} {color(str(threads), C.WHITE)}")
    print(f"    {color('Encodings :', C.CYAN)} {color(', '.join(encodings), C.DIM)}")
    print(f"    {color('PHP Wrap  :', C.CYAN)} {color('Yes', C.YELLOW) if php_wrappers else color('No', C.DIM)}")
    if rps > 0:
        print(f"    {color('Rate Limit:', C.CYAN)} {color(f'{rps:.1f} req/s', C.WHITE)}")
    if diff_mode:
        print(f"    {color('Diff Mode :', C.CYAN)} {color(f'Yes (baseline {baseline_size:,} bytes)', C.GREEN)}")
    print()
    warn("Ensure you have written authorization to test this target.")
    print()

    findings: List[Finding] = []
    counter  = _Counter()
    stop_flg = threading.Event()
    halt_flg = threading.Event()
    prog_t   = threading.Thread(
        target=_prog, args=(counter, total, stop_flg), daemon=True
    )
    prog_t.start()
    lock = threading.Lock()
    hdrs = dict(extra_headers or {})

    def test_one(item: PayloadTuple) -> None:
        if halt_flg.is_set() or stop_flg.is_set():
            return
        payload, enc_name, depth, orig_path = item
        ratelimit._rate_limiter.wait()
        try:
            url = inject_url(target_url, param, payload)
        except ValueError:
            counter.inc(error=True)
            return

        try:
            status, size, body = http_get(
                url, timeout=timeout, proxies=proxies, headers=hdrs)
        except Exception as exc:
            counter.inc(error=True)
            logger.debug("Request failed: %s — %s", url[:80], exc)
            return

        found      = False
        matched_kw = ""

        # Prefer keyword hits on plausible success statuses
        body_lower = body.lower()
        status_ok = min_status <= status <= max_status
        for kw in get_keywords(orig_path):
            if kw.lower() in body_lower:
                # Soft-reject obvious error pages that echo the keyword
                if status >= 400 and ("not found" in body_lower or "error" in body_lower[:400]):
                    continue
                found = True
                matched_kw = kw
                break

        # Diff mode: significant size change → possible blind LFI
        if diff_mode and not found and status_ok and abs(size - baseline_size) > 500:
            found      = True
            matched_kw = f"size_diff({size - baseline_size:+d}B)"

        counter.inc(found=found)

        if found:
            finding = Finding(
                url=url, payload=payload, encoding=enc_name,
                depth=depth, path=orig_path, keyword=matched_kw,
                status=status, size=size,
            )
            with lock:
                findings.append(finding)
                if stop_on_n and len(findings) >= stop_on_n:
                    halt_flg.set()
            logger.info("VULN: path=%s enc=%s depth=%d kw=%s url=%s",
                        orig_path, enc_name, depth, matched_kw, url[:100])

    t0 = time.monotonic()
    try:
        with ThreadPoolExecutor(max_workers=threads) as ex:
            futs = {ex.submit(test_one, item): item for item in all_payloads}
            for fut in as_completed(futs):
                if halt_flg.is_set():
                    for f in futs:
                        f.cancel()
                    break
                try:
                    fut.result()
                except Exception:
                    pass
    except KeyboardInterrupt:
        print(color("\n  [!] Scan interrupted by user.", C.YELLOW))
        stop_flg.set()
    finally:
        stop_flg.set()
        prog_t.join(timeout=2)

    duration = time.monotonic() - t0

    # ─── RESULTS DISPLAY ──────────────────────────────────────
    print()
    print(color("─" * 62, C.CYAN))
    section("Scan Results")
    print(f"    {color('Target   :', C.CYAN)} {color(target_url, C.WHITE)}")
    print(f"    {color('Payloads :', C.CYAN)} {color(f'{total:,}', C.WHITE)}")
    print(f"    {color('Duration :', C.CYAN)} {color(f'{duration:.2f}s', C.DIM)}")
    print(f"    {color('Errors   :', C.CYAN)} {color(str(counter.errors), C.ORANGE if counter.errors else C.DIM)}")
    print(f"    {color('Findings :', C.CYAN)} "
          f"{color(str(len(findings)), C.RED + C.BOLD if findings else C.DIM)}")

    if findings:
        section(f"Vulnerabilities Found — {len(findings)}")
        seen_paths: set = set()
        for f in sorted(findings, key=lambda x: (x.path, x.depth)):
            marker = ""
            if f.path not in seen_paths:
                seen_paths.add(f.path)
                marker = color("  ◄ NEW", C.ORANGE)
            print(f"  {color('[VULN]', C.RED + C.BOLD)} "
                  f"{color(f.path, C.WHITE + C.BOLD)}{marker}")
            print(f"    {color('Payload  :', C.DIM)} {color(f.payload[:72], C.YELLOW)}")
            print(f"    {color('Encoding :', C.DIM)} {color(f.encoding, C.CYAN)}")
            print(f"    {color('Depth    :', C.DIM)} {color(str(f.depth), C.WHITE)}")
            print(f"    {color('Matched  :', C.DIM)} {color(f.keyword, C.GREEN)}")
            print(f"    {color('Status   :', C.DIM)} "
                  f"{color(str(f.status), C.WHITE)}  "
                  f"Size: {color(f'{f.size:,}B', C.DIM)}")
            print(f"    {color('URL      :', C.DIM)} {color(f.url[:82], C.DIM)}")
            print()
    else:
        info("No LFI vulnerabilities detected with current settings.")
        info("Suggestions: ↑ traversal depth  |  enable all encodings  |  try PHP wrappers")

    log_session(target_url, param, total, len(findings), duration)
    return findings, total, duration

