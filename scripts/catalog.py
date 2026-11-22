#!/usr/bin/env python3
"""Build CATALOG.md from solutions/*/*/README.md frontmatter.

Usage: scripts/catalog.py           # write CATALOG.md
       scripts/catalog.py --check   # exit 1 if CATALOG.md is stale or cards are invalid
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "CATALOG.md"
CATEGORIES = ["tools", "frameworks", "agents", "orchestration", "asdlc", "practices"]
STATUSES = ["adopted", "evaluating", "candidate", "hold", "rejected", "retired"]
REQUIRED = ["title", "slug", "category", "status", "summary", "review_by"]


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    data = {}
    for line in m.group(1).splitlines():
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        key, _, value = line.partition(":")
        value = value.split(" #", 1)[0].strip()
        if value.startswith("[") and value.endswith("]"):
            value = [v.strip() for v in value[1:-1].split(",") if v.strip()]
        data[key.strip()] = value
    return data


def count_results(card_dir: Path) -> int:
    results = card_dir / "results.md"
    if not results.exists():
        return 0
    text = re.sub(r"<!--.*?-->", "", results.read_text(encoding="utf-8"), flags=re.S)
    return len(re.findall(r"^## R-\d+", text, re.M))


def collect() -> tuple[list[dict], list[str]]:
    items, errors = [], []
    for readme in sorted((ROOT / "solutions").glob("*/*/README.md")):
        rel = readme.relative_to(ROOT)
        fm = frontmatter(readme)
        missing = [k for k in REQUIRED if not fm.get(k)]
        if missing:
            errors.append(f"{rel}: missing {', '.join(missing)}")
            continue
        if fm["category"] != readme.parent.parent.name:
            errors.append(f"{rel}: category {fm['category']!r} != folder {readme.parent.parent.name!r}")
        if fm["status"] not in STATUSES:
            errors.append(f"{rel}: unknown status {fm['status']!r}")
        if fm["status"] == "adopted" and count_results(readme.parent) == 0:
            errors.append(f"{rel}: status adopted requires at least one R-NNN entry in results.md")
        fm["path"] = readme.parent.relative_to(ROOT).as_posix()
        fm["results"] = count_results(readme.parent)
        fm["adrs"] = len(list((readme.parent / "adr").glob("*.md")))
        items.append(fm)
    return items, errors


def render(items: list[dict]) -> str:
    lines = [
        "# Каталог решений",
        "",
        "<!-- Сгенерировано scripts/catalog.py — не редактировать вручную. -->",
        "",
    ]
    counts = {s: sum(1 for i in items if i["status"] == s) for s in STATUSES}
    lines.append("Всего: **%d** · " % len(items) + " · ".join(f"{s}: {n}" for s, n in counts.items() if n))
    lines.append("")
    for cat in CATEGORIES:
        rows = [i for i in items if i["category"] == cat]
        lines += [f"## {cat}", ""]
        if not rows:
            lines += ["_пусто_", ""]
            continue
        lines += [
            "| Решение | Статус | Описание | Теги | ADR | Применений | Пересмотр |",
            "|---------|--------|----------|------|-----|------------|-----------|",
        ]
        rows.sort(key=lambda i: (STATUSES.index(i["status"]) if i["status"] in STATUSES else 99, i["title"].lower()))
        for i in rows:
            tags = ", ".join(i.get("tags") or []) if isinstance(i.get("tags"), list) else i.get("tags", "")
            lines.append(
                f"| [{i['title']}]({i['path']}/) | `{i['status']}` | {i['summary']} | {tags} "
                f"| {i['adrs']} | {i['results']} | {i['review_by']} |"
            )
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    items, errors = collect()
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    content = render(items)
    if "--check" in sys.argv:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != content:
            print("error: CATALOG.md is stale — run `make catalog`", file=sys.stderr)
            return 1
        return 1 if errors else 0
    OUT.write_text(content, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(items)} solutions)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
