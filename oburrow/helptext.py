from __future__ import annotations

from .constants import TOOL_NAME, __version__
from .palette import C, color

# ══════════════════════════════════════════════════════════════
# HELP
# ══════════════════════════════════════════════════════════════
_HELP_SECTIONS = [
    ("DESCRIPTION", [
        "LFI (Local File Inclusion) vulnerability scanner.",
        "For authorized penetration testing and CTF challenges.",
        "Never use against systems without explicit permission.",
    ]),
    ("MODULES", [
        "[1] Standard Scan  — Full LFI scan with profiles",
        "[2] Single Test    — Test one path, all encodings",
        "[3] Payload Gen    — Generate & export payloads",
        "[4] Path Viewer    — Browse built-in path library",
        "[5] History        — Past scan sessions",
    ]),
    ("ENCODINGS", [
        "none         — Raw payload (baseline)",
        "url          — URL encoded (%2F etc.)",
        "double_url   — Double URL encoded",
        "null_byte    — Append %00 (old PHP bypass)",
        "unicode      — Unicode slash bypass (%c0%af)",
        "unicode_alt  — Alternate unicode bypass (%c1%9c)",
        "backslash    — Windows path separator",
        "dot_dot_slash— %2F dot bypass",
        "mixed_case   — Lowercase hex %2f variant",
        "overlong_utf8— Overlong UTF-8 slash (%c0%af)",
    ]),
    ("DIFF MODE", [
        "Fetches a baseline (non-existing file) response size,",
        "then flags payloads with >500B size difference.",
        "Useful for detecting blind/error-based LFI.",
    ]),
    ("RATE LIMIT", [
        "Set max requests/second to avoid IDS/WAF detection.",
        "0 = unlimited (default for CTFs / lab environments).",
    ]),
    ("PHP WRAPPERS", [
        "php://filter — Read source code as base64",
        "data://      — Inject raw PHP code (if allowed)",
        "expect://    — OS command execution (rare configs)",
        "phar://      — PHAR deserialization via LFI",
    ]),
    ("OUTPUT", [
        "Text report (.txt) + JSON + HTML export after each scan",
        "Session log : ~/.oburrow_history.json",
        "Debug log   : ~/.oburrow.log",
    ]),
    ("EXTRA", [
        "Cookie / custom header injection per scan",
        "Stop after N findings (early abort)",
        "Thread-local HTTP sessions + urllib proxy fallback",
        "PHP wrappers added once (no per-path duplicates)",
    ]),
]

def show_help() -> None:
    print()
    W = 62
    border_top  = color("╔" + "═" * W + "╗", C.CYAN)
    border_mid  = color("╠" + "═" * W + "╣", C.CYAN)
    border_bot  = color("╚" + "═" * W + "╝", C.CYAN)
    side        = color("║", C.CYAN)

    title_txt = f"  {TOOL_NAME} v{__version__} — Help & Usage  "
    title_line = title_txt.center(W)

    print(border_top)
    print(side + color(title_line, C.BOLD + C.WHITE) + side)
    print(border_mid)

    for title, lines in _HELP_SECTIONS:
        header = f"  ┌─ {title}"
        print(side + color(f"{header:<{W}}", C.YELLOW) + side)
        for line in lines:
            body = f"  │  {line}"
            print(side + color(f"{body:<{W}}", C.WHITE) + side)
        print(side + " " * W + side)

    print(border_bot)
    print()

