#!/usr/bin/env python3
"""Open every source page and check that the quoted sentence is still there.

A failed check means the page changed or could not be read. It does not mean
the vendor changed its policy, so read the page before editing the data.
Entries marked "check": "manual" (PDFs and pages that need a browser) are listed
at the end for a person to open.

Usage: python3 scripts/check_sources.py
"""
import html
import json
import pathlib
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
AGENT = "Mozilla/5.0 (compatible; hipaa-ai-baa-matrix source check)"


def squash(text):
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def page_text(url):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        raw = response.read().decode("utf-8", "ignore")
    return squash(html.unescape(re.sub(r"<[^>]+>", " ", raw)))


def check(row):
    if not row["quote"] or row.get("check") == "manual":
        return "manual", row, ""
    try:
        found = squash(row["quote"]) in page_text(row["quote_source"])
    except OSError as error:
        return "failed", row, str(error)
    return ("ok", row, "") if found else ("failed", row, "quote not found")


def main():
    rows = json.loads((ROOT / "data/vendors.json").read_text())
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(check, rows))
    for state in ("failed", "manual"):
        for result, row, why in results:
            if result == state:
                link = row["quote_source"] or row["sources"][0]
                print(f"{state.upper():7} {row['product']}: {why} {link}")
    counts = {s: sum(r[0] == s for r in results) for s in ("ok", "failed", "manual")}
    print(counts)
    sys.exit(1 if counts["failed"] else 0)


if __name__ == "__main__":
    main()
