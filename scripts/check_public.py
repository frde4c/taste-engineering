#!/usr/bin/env python3
"""Refuse tracked files that look like they leak secrets or private addresses.

Private names (people, companies) are never written into the repo. They come
from a deny list outside it: the file named by $DENY_WORDS_FILE, else
.git/info/deny-words (one word per line). With DENY_REQUIRED=1 (CI on push) a missing or empty
deny list is a failure, so the check cannot pass silently.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERNS = {
    "AWS access key": r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "GitHub token": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{60,})",
    "API key": r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}",
    "Slack token": r"\bxox[abprs]-[A-Za-z0-9-]{10,}",
    "Google API key": r"\bAIza[0-9A-Za-z_-]{35}\b",
}
# The local part needs a letter or digit: a diff line "+@pytest.fixture" is a decorator, not an address.
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]*[A-Za-z0-9][A-Za-z0-9._%+-]*@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")
# example.test: ".test" is reserved for testing (RFC 2606), agents write it in fixtures.
ALLOWED_EMAIL_DOMAINS = {"example.com", "example.org", "example.net", "example.test",
                         "anthropic.com", "users.noreply.github.com"}
SKIP_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".webp"}


def tracked_files():
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True)
    return [ROOT / p.decode("utf-8") for p in out.stdout.split(b"\0") if p]


def deny_words():
    path = Path(os.environ.get("DENY_WORDS_FILE") or ROOT / ".git" / "info" / "deny-words")
    if not path.is_file():
        return []
    return [w.strip() for w in path.read_text(encoding="utf-8").splitlines()
            if w.strip() and not w.startswith("#")]


def scan(text, deny):
    # Escaped whitespace in JSON ("\\n@pytest.fixture") must not glue onto an address.
    text = re.sub(r"\\[ntr]", " ", text)
    found = []
    for name, pat in PATTERNS.items():
        found += [name for _ in re.finditer(pat, text)]
    for m in EMAIL_RE.finditer(text):
        if m.group(1).lower() not in ALLOWED_EMAIL_DOMAINS:
            found.append("email address")
    for word in deny:
        if re.search(r"(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])", text, re.I):
            found.append("deny-listed word")
    return found


def main():
    deny = deny_words()
    if not deny:
        msg = "no deny list (set DENY_WORDS_FILE or write .git/info/deny-words)"
        if os.environ.get("DENY_REQUIRED") == "1":
            print(f"error: {msg}")
            return 1
        print(f"warning: {msg}; private names are not checked")
    hits = 0
    for path in tracked_files():
        if path.suffix.lower() in SKIP_SUFFIXES or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for name in scan(text, deny):
            print(f"{path.relative_to(ROOT)}: {name}")
            hits += 1
    print(f"{hits} finding(s), {len(deny)} deny word(s)")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
