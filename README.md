<h1 align="center">🦉 OBurrow</h1>

<p align="center"><b>Local File Inclusion (LFI) Hunter</b><br/>
Path traversal · Encodings · PHP wrappers · Threaded scanning · TXT/JSON/HTML reports</p>

<p align="center">
  <img src="https://img.shields.io/badge/Platform-Linux-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Category-OWeb-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/License-GPL--3.0-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Python-3.8%2B-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/OwlSec-Toolkit-0a0a0a?style=flat-square&labelColor=b30000"/>
  <img src="https://img.shields.io/badge/Version-1.1.0-0a0a0a?style=flat-square&labelColor=b30000"/>
</p>

<p align="center">
  <a href="https://github.com/owlsecx/OBurrow/releases/tag/v1.1.0"><b>⬇️ Download v1.1.0</b></a> ·
  <a href="https://owlsec.org"><b>owlsec.org</b></a>
</p>

---

> ⚠️ **AUTHORISED TESTING ONLY** — Use OBurrow only against systems you own or
> have explicit written permission to test. Unauthorised use is illegal.

---

## 📌 Overview

> 🔓 **OBurrow is fully open source.** The complete source code is published in
> this repository under the GNU GPL-3.0. Nothing is hidden: read it, build it, audit it.

OBurrow is an interactive terminal tool for finding Local File Inclusion (LFI)
and path-traversal flaws in web applications. It builds traversal payloads for a
target parameter across a library of common Linux and Windows paths, applies a
range of evasion encodings and optional PHP wrappers, and runs the requests
concurrently with a live progress view. Matches are confirmed against
file-signature keywords, with an optional diff mode for blind LFI, and the whole
session can be exported as a TXT, JSON or HTML report.

---

## 💭 Why I built this

Testing for LFI by hand means pasting the same `../../../etc/passwd` variations,
trying a dozen encodings and null-byte tricks, and eyeballing responses for a
leak. I wanted one tool that holds the path library, generates every traversal
and encoding variant for me, runs them concurrently and tells me which ones
actually returned a file — then writes the report. That is OBurrow.

— Khaled.s.Haddad

---

## ✨ Features

- **Interactive TUI** with a scan / generate / browse workflow
- **Built-in path library** — 52 Linux/Unix paths, 19 Windows paths, 13 PHP wrappers
- **10 evasion encodings** — url, double-url, unicode, null-byte, backslash, overlong UTF-8 and more
- **Traversal depth** generation up to 20 levels, deduplicated
- **Threaded scanning** (1–100 workers) with a live progress bar
- **Diff mode** — detect blind LFI via response-size changes against a baseline
- **Keyword confirmation** — matches responses against known file signatures
- **Rate limiting**, custom timeout, proxy and extra headers/cookies
- **Single Path Test** — deep-test one file with every encoding
- **Payload Generator** — build and export a payload wordlist
- **Path Viewer** — browse the built-in path library
- **History** of past sessions
- **Reports** — export a session as TXT, JSON or HTML
- Uses `requests` when available, with an automatic `urllib` fallback

---

## ⚙️ Requirements

- **Linux**
- Optional: [requests](https://pypi.org/project/requests/) — `pip install requests`
  (OBurrow uses it for connection pooling; it falls back to the standard-library
  `urllib` when requests is not installed)
- From source: Python 3.8+ (standard library otherwise)

---

## 📥 Install / Download

**Prebuilt Linux x86-64 binary** — download `OBurrow` from the
[v1.1.0 release](https://github.com/owlsecx/OBurrow/releases/tag/v1.1.0):

```bash
chmod +x OBurrow
./OBurrow
```

**From source:**

```bash
git clone https://github.com/owlsecx/OBurrow.git
cd OBurrow
pip install .          # installs the `OBurrow` command
# or run it without installing:
python3 -m oburrow
```

---

## 🚀 Usage

OBurrow is menu-driven — launch it and work from the menu:

```
[1]  Standard Scan     Full LFI scan, Linux/Windows/custom paths
[2]  Single Path Test  Deep-test one file with all encodings
[3]  Payload Generator Build & export payload wordlist
[4]  Path Viewer       Browse built-in path library
[5]  History           View & manage past sessions
[H]  Help              Usage guide & encoding reference
[X]  Exit
```

A scan asks for the target URL (with the vulnerable parameter), the path source,
an authorisation confirmation, then the scan options (depth, encodings, threads,
timeout, proxy, rate limit, headers). Findings can be exported to TXT, JSON or
HTML at the end.

---

## 🗂️ Project layout

```
oburrow/
  cli.py          entry point
  menu.py         main menu
  module1.py      standard scan
  module2.py      single path test
  module3.py      payload generator
  module4.py      path viewer
  scan.py         threaded scan engine
  session.py      HTTP session (requests / urllib backend)
  paygen.py       payload generator
  encodings.py    evasion encodings
  urlmanip.py     URL injection & validation
  payloads.py     built-in path library
  keywords.py     success keywords
  ratelimit.py    rate limiter
  progress.py     progress tracker
  report.py       report builder (TXT/JSON/HTML)
  configprompt.py shared scan-config prompt
  history.py      session history
  helptext.py     help system
  banner.py       banner
  uihelpers.py    terminal UI primitives
  palette.py      terminal colours & helpers
  logging_.py     logging setup
  constants.py    tool constants
  deps_compat.py  optional-dependency shim (requests)
```

---

## 🔍 Transparency

OBurrow is fully open source: the complete code is in this repository, so you
can read exactly what it does. **No telemetry, no analytics, no licence
check-in.** It only sends the requests you ask it to, against the target you
provide. Verify it yourself — read `scan.py` and `session.py`.

Release signing, GPL compliance and vulnerability reporting:
[**TRUST.md**](https://github.com/owlsecx/owl-os/blob/main/TRUST.md)

---

## 🤝 Feedback

Found a bug or have an idea? Open an
[issue](https://github.com/owlsecx/OBurrow/issues). Pull requests are welcome.

---

## 📦 Part of OwlSec Toolkit

OBurrow is part of the **OwlSec Toolkit**: 275+ original security and privacy
tools, shipped in [Owl OS](https://github.com/owlsecx/owl-os).

🔗 [owlsec.org](https://owlsec.org)

---

## ©️ License

© 2026 Khaled.s.Haddad / Owlsec LLC

Released under the [GNU General Public License v3.0](LICENSE).
