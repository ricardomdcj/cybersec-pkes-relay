#!/usr/bin/env python3
"""Writes data/SHA256SUMS.txt: the SHA-256 of every file git tracks under data/.

.gitattributes marks data/** as -text, so git never converts line endings there: the working copy
holds the bytes stored in the repository on every platform, and the sums verify everywhere. (Before
that attribute, Windows checkouts had CRLF copies and half of the old sums only matched on Windows.)

Format: one line per file, "<sha256> *<path from the repo root>", sorted by path, LF line endings,
the format sha256sum -c reads. Verify from the repo root with:
    sha256sum -c data/SHA256SUMS.txt
Usage (from the repo root): python -I tools/make_sha256sums.py [--check]
  --check  compare with the current data/SHA256SUMS.txt and exit 1 on any difference, without writing
"""

import argparse
import hashlib
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
OUT = "data/SHA256SUMS.txt"


def git(*args, binary=False):
    r = subprocess.run(["git", *args], cwd=REPO, capture_output=True, check=True)
    return r.stdout if binary else r.stdout.decode("utf-8")


def sums():
    paths = sorted(p for p in git("ls-files", "-z", "data").split("\0") if p and p != OUT)
    lines = [f"{hashlib.sha256((REPO / p).read_bytes()).hexdigest()} *{p}" for p in paths]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="compare only, do not write")
    a = ap.parse_args(argv)
    text = sums()
    target = REPO / OUT
    if a.check:
        old = target.read_bytes().decode("utf-8").replace("\r\n", "\n") if target.exists() else ""
        if old == text:
            print(f"{OUT}: up to date ({text.count(chr(10))} files)")
            return 0
        print(f"{OUT}: differs from the repository content")
        return 1
    target.write_bytes(text.encode("utf-8"))
    print(f"written: {OUT} ({text.count(chr(10))} files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
