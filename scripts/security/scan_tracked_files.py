#!/usr/bin/env python3
"""High-confidence secret hygiene check for tracked text files; no third-party deps."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKIP = {"scripts/security/scan_tracked_files.py"}
SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{30,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret)\s*[:=]\s*['\"][A-Za-z0-9_./+=-]{16,}['\"]"),
]
FORBIDDEN_SUFFIXES = {".pem", ".p12", ".pfx", ".key"}
FORBIDDEN_NAMES = {"id_rsa", "id_ed25519", "credentials.json", "secrets.json"}

def main() -> int:
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True
    )
    paths = [p.decode("utf-8", "surrogateescape") for p in result.stdout.split(b"\0") if p]
    findings: list[str] = []
    for rel in paths:
        if rel in SKIP:
            continue
        path = ROOT / rel
        if path.name in FORBIDDEN_NAMES or path.suffix.lower() in FORBIDDEN_SUFFIXES:
            findings.append(f"{rel}: credential-like file name/type is tracked")
            continue
        try:
            data = path.read_bytes()
            text = data.decode("utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                findings.append(f"{rel}: high-confidence secret pattern detected")
                break
    if findings:
        print("FAIL: possible secret material found; values are intentionally not printed.")
        for item in findings:
            print(f"- {item}")
        return 1
    print(f"PASS: scanned {len(paths)} tracked files; no configured high-confidence secret patterns found.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
