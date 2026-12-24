#!/usr/bin/env python3
"""Adds a line to downloads.txt when more was downloaded since the last one.

  gh api repos/OWNER/REPO/releases/tags/modules | count.py <date>

GitHub counts the downloads of every file of a release. All versions of a module count together.
"""
import json, sys
from pathlib import Path

book = Path(__file__).resolve().parent.parent / "downloads.txt"
counts = {}
for a in json.load(sys.stdin)["assets"]:
    ident = a["name"].rpartition("--")[0]
    if ident:
        counts[ident] = counts.get(ident, 0) + a["download_count"]
line = f"{sum(counts.values())} in all: " + ", ".join(f"{k} {n}" for k, n in sorted(counts.items(), key=lambda x: (-x[1], x[0])))
old = book.read_text("utf-8").splitlines() if book.exists() else ["Downloads of the modules, as counted by GitHub. A new line comes on days on which something changed.", ""]
if old[-1].partition("  ")[2] != line:
    book.write_text("\n".join([*old, f"{sys.argv[1]}  {line}"]) + "\n", "utf-8")
