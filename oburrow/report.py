from __future__ import annotations

import json
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import List

from .constants import DEV, SITE, TOOL_NAME, __version__
from .palette import stamp
from .uihelpers import err, ok, prompt
from .scan import Finding

# ─── REPORT BUILDER ───────────────────────────────────────────
def build_report(
    target: str,
    param: str,
    findings: List[Finding],
    total: int,
    duration: float,
) -> str:
    lines = [
        f"{TOOL_NAME} LFI Scan Report  (v{__version__})",
        "=" * 64,
        f"Generated  : {stamp()}",
        f"Target     : {target}",
        f"Parameter  : {param}",
        f"Payloads   : {total:,}",
        f"Duration   : {duration:.2f}s",
        f"Findings   : {len(findings)}",
        "=" * 64, "",
    ]
    if findings:
        for i, f in enumerate(findings, 1):
            lines += [
                f"[{i}] Path      : {f.path}",
                f"    Payload   : {f.payload[:80]}",
                f"    Encoding  : {f.encoding}",
                f"    Depth     : {f.depth}",
                f"    Matched   : {f.keyword}",
                f"    Status    : {f.status}  Size: {f.size:,}B",
                f"    URL       : {f.url[:100]}",
                f"    Checksum  : {f.checksum}",
                "",
            ]
    else:
        lines.append("No vulnerabilities found.")

    lines += [
        "─" * 64,
        "DISCLAIMER: For authorized testing only.",
        "Author: khaled.s.haddad | owlsec.org",
    ]
    return "\n".join(lines)

def offer_report(
    target: str,
    param: str,
    findings: List[Finding],
    total: int,
    duration: float,
) -> None:
    if not findings:
        return

    save_r = prompt("Save text report?", "y/N")
    if save_r.lower() == "y":
        report = build_report(target, param, findings, total, duration)
        default_name = f"oburrow_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        fname_r = prompt(f"Filename", default_name)
        fname = fname_r if fname_r else default_name
        try:
            Path(fname).write_text(report, encoding="utf-8")
            ok(f"Saved: {fname}")
        except Exception as exc:
            err(f"Write failed: {exc}")

    json_r = prompt("Export JSON report?", "y/N")
    if json_r.lower() == "y":
        data = {
            "meta": {
                "tool": TOOL_NAME, "version": __version__,
                "timestamp": stamp(), "target": target,
                "param": param, "total_payloads": total,
                "duration_sec": round(duration, 2),
            },
            "findings": [asdict(f) for f in findings],
        }
        jname = f"oburrow_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        try:
            Path(jname).write_text(json.dumps(data, indent=2), encoding="utf-8")
            ok(f"JSON saved: {jname}")
        except Exception as exc:
            err(f"JSON write failed: {exc}")

    html_r = prompt("Export HTML report?", "y/N")
    if html_r.lower() == "y":
        import html as html_mod
        rows = "".join(
            "<tr>"
            f"<td>{html_mod.escape(f.path)}</td>"
            f"<td>{html_mod.escape(f.encoding)}</td>"
            f"<td>{f.depth}</td>"
            f"<td>{html_mod.escape(f.keyword)}</td>"
            f"<td>{f.status}</td>"
            f"<td>{f.size}</td>"
            f"<td style='font-size:.85em'>{html_mod.escape(f.payload[:80])}</td>"
            "</tr>"
            for f in findings
        )
        hname = f"oburrow_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
        html = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<title>{TOOL_NAME} {__version__} Report</title>
<style>
body{{background:#0d1117;color:#c9d1d9;font-family:monospace;padding:24px}}
h1{{color:#58a6ff}} table{{border-collapse:collapse;width:100%}}
th{{background:#161b22;color:#58a6ff;padding:8px;text-align:left}}
td{{padding:6px 10px;border-bottom:1px solid #21262d}}
tr:hover{{background:#161b22}} .meta{{color:#8b949e;margin-bottom:16px}}
</style></head><body>
<h1>{TOOL_NAME} LFI Report</h1>
<div class="meta">Target: {html_mod.escape(target)} · Param: {html_mod.escape(param)} ·
Findings: {len(findings)} · Duration: {duration:.2f}s · {html_mod.escape(stamp())}</div>
<table><tr><th>Path</th><th>Encoding</th><th>Depth</th><th>Matched</th>
<th>HTTP</th><th>Size</th><th>Payload</th></tr>{rows}</table>
<p style="color:#8b949e">{TOOL_NAME} v{__version__} · {DEV} · {SITE}</p>
</body></html>"""
        try:
            Path(hname).write_text(html, encoding="utf-8")
            ok(f"HTML saved: {hname}")
        except Exception as exc:
            err(f"HTML write failed: {exc}")

