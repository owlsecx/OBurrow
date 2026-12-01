from __future__ import annotations

from pathlib import Path

from .palette import C, color
from .session import http_get
from .uihelpers import err, info, ok, print_header, prompt, section, warn
from .payloads import LINUX_PATHS, WINDOWS_PATHS
from .urlmanip import inject_url, validate_url
from .scan import run_lfi_scan
from .report import offer_report
from .configprompt import ask_config

# ══════════════════════════════════════════════════════════════
# MODULE 1 — STANDARD SCAN
# ══════════════════════════════════════════════════════════════
def module_standard_scan() -> None:
    print_header("Standard LFI Scan")
    print()
    warn("Use only on targets you own or have explicit written authorization to test.")
    print()

    target = prompt("Target URL (include vulnerable param e.g. http://site.com/page?file=home)")
    if not target:
        err("No URL provided.")
        return
    if not validate_url(target):
        err("Invalid URL. Must start with http:// or https://")
        return

    param_r = prompt("Vulnerable parameter name", "file")
    param   = param_r if param_r else "file"

    section("Path Source")
    print(color("  [1]", C.GREEN) + color("  Built-in Linux paths    ", C.WHITE) + color(f"({len(LINUX_PATHS)} paths)", C.DIM))
    print(color("  [2]", C.GREEN) + color("  Built-in Windows paths  ", C.WHITE) + color(f"({len(WINDOWS_PATHS)} paths)", C.DIM))
    print(color("  [3]", C.GREEN) + color("  Both Linux + Windows    ", C.WHITE))
    print(color("  [4]", C.GREEN) + color("  Load from file          ", C.WHITE))
    print()
    src = prompt("Choose path source", "1")

    if src == "1":
        paths = LINUX_PATHS[:]
    elif src == "2":
        paths = WINDOWS_PATHS[:]
    elif src == "3":
        paths = LINUX_PATHS + WINDOWS_PATHS
    elif src == "4":
        fpath = prompt("Path list file")
        try:
            p = Path(fpath)
            if not p.exists():
                err(f"File not found: {fpath}")
                return
            paths = [
                ln.strip() for ln in p.read_text(encoding="utf-8").splitlines()
                if ln.strip() and not ln.startswith("#")
            ]
            if not paths:
                err("File is empty or all lines are comments.")
                return
            ok(f"Loaded {len(paths):,} paths from {p.name}")
        except Exception as exc:
            err(f"Load error: {exc}")
            return
    else:
        paths = LINUX_PATHS[:]

    # Authorisation gate
    auth = prompt("I confirm written authorisation (yes/no)", "no")
    if auth.lower() not in ("yes", "y"):
        warn("Aborted — authorisation not confirmed.")
        return

    max_trav, encodings, php_wrappers, threads, timeout, proxies, rps, stop_on_n, headers = ask_config()

    # Diff mode
    diff_mode = False
    baseline_size = 0
    diff_r = prompt("Enable diff mode? (detects blind LFI via size changes)", "y/N")
    if diff_r.lower() == "y":
        info("Fetching baseline response...")
        try:
            burl = inject_url(target, param, "__oburrow_nonexistent__")
            _, baseline_size, _ = http_get(burl, timeout=timeout, proxies=proxies)
            diff_mode = True
            info(f"Baseline size: {baseline_size:,} bytes")
        except Exception as exc:
            warn(f"Baseline fetch failed: {exc}")

    print()
    findings, total, duration = run_lfi_scan(
        target, param, paths, max_trav, timeout,
        threads, encodings, php_wrappers, diff_mode, baseline_size,
        verbose=True, proxies=proxies, rps=rps,
        stop_on_n=stop_on_n, extra_headers=headers,
    )
    print()
    offer_report(target, param, findings, total, duration)

