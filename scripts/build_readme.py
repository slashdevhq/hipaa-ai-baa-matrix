#!/usr/bin/env python3
"""Rebuild the vendor tables in README.md from data/vendors.json.

Usage:
  python3 scripts/build_readme.py           write the tables
  python3 scripts/build_readme.py --check   fail if README.md is out of date
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATUS = {
    "yes": "🟢 Yes",
    "some-plans": "🟡 Some plans",
    "no": "🔴 No",
    "unclear": "⚪ Unclear",
}
REQUIRED = ("category", "vendor", "product", "baa", "how_to_get_it",
            "watch_out_for", "sources", "last_checked")


def cell(text):
    return text.replace("|", "\\|")


def table(rows):
    lines = ["| Tool and plan | BAA? | How you get it | Watch out for | Source |",
             "|---|---|---|---|---|"]
    for row in rows:
        label = "Forum post" if row["source_type"] == "forum" else "Source"
        links = f"[{label}]({row['sources'][0]})"
        # Put the exclusion readers most need first in the data. Link its page
        # too when it isn't the main source.
        limits = [item["source"] for item in row.get("exclusions", [])]
        if limits and limits[0] != row["sources"][0]:
            links += f" · [Limits]({limits[0]})"
        lines.append(
            f"| **{cell(row['product'])}** | {STATUS[row['baa']].replace(' ', '&nbsp;')} "
            f"| {cell(row['how_to_get_it'])} | {cell(row['watch_out_for'])} "
            f"| {links} |")
    return "\n".join(lines)


def main():
    rows = json.loads((ROOT / "data/vendors.json").read_text())
    for row in rows:
        missing = [key for key in REQUIRED if not row.get(key)]
        if missing or row["baa"] not in STATUS:
            sys.exit(f"Bad entry {row.get('product')}: {missing or row['baa']}")
        for item in row.get("exclusions", []):
            if not item.get("quote") or item.get("source") not in row["sources"]:
                sys.exit(f"Bad exclusion in {row['product']}: {item}")

    path = ROOT / "README.md"
    old = new = path.read_text()
    for category in dict.fromkeys(row["category"] for row in rows):
        start, end = f"<!-- table:{category} -->", f"<!-- /table:{category} -->"
        if start not in new or end not in new:
            sys.exit(f"README.md has no markers for {category}")
        body = table([row for row in rows if row["category"] == category])
        new = re.sub(re.escape(start) + r".*?" + re.escape(end),
                     lambda _: f"{start}\n{body}\n{end}", new, flags=re.S)

    if "--check" in sys.argv:
        sys.exit("README.md is out of date" if new != old else 0)
    path.write_text(new)
    print(f"{len(rows)} entries written")


if __name__ == "__main__":
    main()
