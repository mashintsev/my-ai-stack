#!/usr/bin/env python3
"""Export catalog metadata and the Markdown pages used by Docusaurus."""
import json
import re
import subprocess
import sys

from catalog import CATEGORIES, ROOT, STATUSES, collect, frontmatter

GUIDES = {
    "docs/process.md": "Жизненный цикл",
    "docs/anonymization.md": "Анонимизация",
    "docs/metrics.md": "Метрики",
}


def markdown(path):
    text = (ROOT / path).read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, count=1, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    return re.sub(r"\A\s*# [^\n]+\n", "", text, count=1).strip()


def main():
    items, errors = collect()
    if errors:
        sys.exit("\n".join(errors))

    documents = {}
    routes = {}
    fields = ("path", "title", "slug", "summary", "category", "status", "tags",
              "license", "version_tested", "review_by")
    items = [{field: item.get(field, "") for field in fields} for item in items]
    for item in items:
        if not isinstance(item["tags"], list):
            item["tags"] = []
        directory = item["path"]
        route = "/" + directory
        readme = f"{directory}/README.md"
        routes[readme] = route
        item["route"] = route

        related = sorted((ROOT / directory / "adr").glob("*.md"))
        results = ROOT / directory / "results.md"
        if results.is_file():
            related.append(results)
        item["documents"] = []
        for file in related:
            path = file.relative_to(ROOT).as_posix()
            title = "Результаты" if file == results else f"ADR {file.stem.split('-', 1)[0]}"
            suffix = "results" if file == results else f"adr/{file.stem}"
            routes[path] = f"{route}/{suffix}"
            item["documents"].append({"path": path, "title": title})
        documents[readme] = {"title": item["title"], "card": directory, "path": readme}
        for doc in item["documents"]:
            documents[doc["path"]] = {**doc, "card": directory}

    for path, title in GUIDES.items():
        routes[path] = "/" + path.removesuffix(".md")
        documents[path] = {"title": title, "path": path}

    # The default scan only covers tracked files. Include each source exported to the site.
    scan = subprocess.run(
        [str(ROOT / "scripts/check-anonymization.sh"), *documents],
        cwd=ROOT,
        stdout=sys.stderr,
    )
    if scan.returncode:
        sys.exit(scan.returncode)
    for path, doc in documents.items():
        doc["markdown"] = markdown(path)
        doc["route"] = routes[path]
        if "/adr/" in path:
            metadata = frontmatter(ROOT / path)
            doc["title"] = metadata.get("title", doc["title"])
            doc["status"] = metadata.get("status", "")
            doc["date"] = metadata.get("date", "")

    items.sort(key=lambda item: (STATUSES.index(item["status"]), item["title"].casefold()))
    print(json.dumps({
        "items": items,
        "documents": list(documents.values()),
        "routes": routes,
        "categories": CATEGORIES,
        "statuses": STATUSES,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
