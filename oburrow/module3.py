from __future__ import annotations

import re
from pathlib import Path

from .palette import C, color
from .uihelpers import err, info, ok, print_header, prompt, section
from .encodings import ENCODINGS
from .paygen import generate_payloads

# ══════════════════════════════════════════════════════════════
# MODULE 3 — PAYLOAD GENERATOR
# ══════════════════════════════════════════════════════════════
def module_payload_gen() -> None:
    print_header("Payload Generator")
    print()

    path = prompt("File path (e.g. /etc/passwd)")
    if not path:
        err("No path.")
        return

    trav_r   = prompt("Max traversal depth", "8")
    max_trav = int(trav_r) if trav_r.isdigit() else 8
    max_trav = max(0, min(max_trav, 20))

    print()
    print(color("  [*] Available encodings:", C.DIM))
    for k in ENCODINGS:
        print(f"    {color('»', C.DIM)} {color(k, C.CYAN)}")
    print()
    enc_r = prompt("Encodings (all / comma-separated)", "all")
    if enc_r.lower() == "all":
        encodings = list(ENCODINGS.keys())
    elif enc_r:
        encodings = [e.strip() for e in enc_r.split(",") if e.strip() in ENCODINGS]
    else:
        encodings = list(ENCODINGS.keys())

    wrap_r   = prompt("Include PHP wrappers?", "y/N")
    payloads = generate_payloads(path, max_trav, encodings, wrappers=(wrap_r.lower() == "y"))

    section(f"Generated {len(payloads):,} Payloads")
    print(color(f"    {'Depth':<6} {'Encoding':<20} Payload", C.DIM))
    print(color("  " + "─" * 54, C.DIM))
    for payload, enc_name, depth, _orig in payloads[:200]:
        d_clr = C.CYAN if depth == 0 else C.DIM
        print(
            f"    {color(str(depth), d_clr):<12}"
            f"{color(f'{enc_name:<20}', C.DIM)}"
            f"{color(payload[:60], C.WHITE)}"
        )
    if len(payloads) > 200:
        info(f"... {len(payloads) - 200:,} more not shown (saved to file)")

    print()
    save_r = prompt("Save all payloads to file?", "y/N")
    if save_r.lower() == "y":
        safe_name = re.sub(r"[^a-zA-Z0-9_.-]", "_", path.strip("/"))
        fname     = f"lfi_payloads_{safe_name}.txt"
        fname_r   = prompt("Filename", fname)
        fname     = fname_r if fname_r else fname
        try:
            Path(fname).write_text(
                "\n".join(p[0] for p in payloads), encoding="utf-8"
            )
            ok(f"Saved {len(payloads):,} payloads → {fname}")
        except Exception as exc:
            err(f"Failed: {exc}")

