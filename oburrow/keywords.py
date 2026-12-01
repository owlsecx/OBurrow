from __future__ import annotations

from typing import Dict, List

# ─── SUCCESS KEYWORDS ─────────────────────────────────────────
SUCCESS_KEYWORDS: Dict[str, List[str]] = {
    "/etc/passwd":        ["root:x:", "nobody:x:", "daemon:x:", "nologin"],
    "/etc/shadow":        ["root:$", "$6$", "$y$", "$2b$"],
    "/etc/hosts":         ["127.0.0.1", "localhost", "::1"],
    "/etc/issue":         ["Ubuntu", "Debian", "CentOS", "Linux", "Kali"],
    "/etc/os-release":    ["NAME=", "VERSION_ID=", "ID="],
    "/etc/crontab":       ["root", "SHELL=", "PATH=", "* * * *"],
    "/etc/sudoers":       ["ALL=(ALL)", "NOPASSWD", "root"],
    "/proc/self/environ": ["HTTP_", "REMOTE_ADDR", "SERVER_", "DOCUMENT_ROOT"],
    "/proc/version":      ["Linux version", "gcc"],
    "/proc/self/cmdline": ["php", "apache", "nginx", "python"],
    "/proc/self/status":  ["Name:", "Pid:", "Uid:"],
    "/var/log/auth.log":  ["Accepted", "Failed", "session opened"],
    "/var/log/syslog":    ["kernel:", "systemd", "CRON"],
    "wp-config.php":      ["DB_NAME", "DB_USER", "DB_PASSWORD", "table_prefix"],
    ".env":               ["APP_KEY=", "DB_", "SECRET", "API_KEY"],
    "win.ini":            ["for 16-bit", "[fonts]", "[extensions]", "[mci ext]"],
    "boot.ini":           ["[boot loader]", "multi(0)", "rdisk"],
    "web.config":         ["<configuration>", "<system.web>", "connectionStrings"],
    "httpd.conf":         ["DocumentRoot", "ServerName", "Listen", "LoadModule"],
    "nginx.conf":         ["server {", "location /", "listen", "root /"],
    "php://filter":       ["PD9waHAg", "<?php", "base64"],
    "default": [
        "root:x:", "for 16-bit", "[fonts]", "HTTP_", "<configuration>",
        "etc/passwd", "/bin/bash", "/bin/sh", "localhost", "127.0.0.1",
        "DB_PASSWORD", "APP_KEY", "SERVER_SOFTWARE",
    ],
}

