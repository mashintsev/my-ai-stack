#!/usr/bin/env python3
"""Scaffold a new solution from templates/solution.

Usage: scripts/new_solution.py <category> <slug> "<Title>"
"""
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "solution"
CATEGORIES = ["tools", "frameworks", "agents", "orchestration", "asdlc", "practices"]


def main() -> int:
    if len(sys.argv) != 4:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    category, slug, title = sys.argv[1:]
    if category not in CATEGORIES:
        print(f"unknown category {category!r}; expected one of {CATEGORIES}", file=sys.stderr)
        return 2
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        print("slug must be kebab-case: lowercase letters, digits, hyphens", file=sys.stderr)
        return 2
    existing = list((ROOT / "solutions").glob(f"*/{slug}"))
    if existing:
        print(f"slug already exists: {existing[0].relative_to(ROOT)}", file=sys.stderr)
        return 1

    today = dt.date.today()
    subs = {
        "{{TITLE}}": title,
        "{{SLUG}}": slug,
        "{{CATEGORY}}": category,
        "{{DATE}}": today.isoformat(),
        "{{REVIEW_BY}}": (today + dt.timedelta(days=90)).isoformat(),
    }
    dest = ROOT / "solutions" / category / slug
    shutil.copytree(TEMPLATE, dest)
    (dest / "adr" / "0001-template.md").rename(dest / "adr" / f"0001-{slug}.md")
    for path in dest.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for key, value in subs.items():
            text = text.replace(key, value)
        path.write_text(text, encoding="utf-8")

    print(f"created {dest.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
