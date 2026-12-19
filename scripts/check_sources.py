#!/usr/bin/env python3
"""Open the source pages and check that the quoted sentences are still there.

Each entry has a main quote and may have quotes for its exclusions. All of them
are checked. A failed check means the page changed or could not be read. It does
not mean the vendor changed its policy, so read the page before editing the data.

A pass only means the old words are still there. It can't notice a NEW exclusion
added to the page. A person has to reread the pages for that.

Quotes marked "check": "manual" (PDFs and pages that need a browser) are listed
at the end for a person to open.

Usage: python3 scripts/check_sources.py
"""
import functools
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


@functools.lru_cache(maxsize=None)
def page_text(url):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        raw = response.read().decode("utf-8", "ignore")
    return squash(html.unescape(re.sub(r"<[^>]+>", " ", raw)))


def quotes(row):
    """The main quote, then one item per exclusion."""
    link = row["quote_source"] or row["sources"][0]
    yield row["product"], row["quote"], link, row.get("check")
    for item in row.get("exclusions", []):
        yield row["product"], item["quote"], item["source"], item.get("check")


def check(item):
    _, quote, link, mode = item
    if not quote or mode == "manual":
        return "manual", item, ""
    try:
        found = squash(quote) in page_text(link)
    except OSError as error:
        return "failed", item, str(error)
    return ("ok", item, "") if found else ("failed", item, "quote not found")


def main():
    rows = json.loads((ROOT / "data/vendors.json").read_text())
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(check, [item for row in rows for item in quotes(row)]))
    for state in ("failed", "manual"):
        for result, (product, quote, link, _), why in results:
            if result == state:
                print(f"{state.upper():7} {product}: {why} {link}\n"
                      f"        {quote or 'no quote'}")
    counts = {s: sum(r[0] == s for r in results) for s in ("ok", "failed", "manual")}
    print(f"{len(rows)} entries, {len(results)} quotes: {counts}")
    sys.exit(1 if counts["failed"] else 0)


if __name__ == "__main__":
    main()
