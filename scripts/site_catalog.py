#!/usr/bin/env python3
"""Export catalog metadata and the Markdown pages used by Docusaurus."""
import argparse
import json
import os
import shutil
from pathlib import Path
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


def export_catalog():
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


OUT = ROOT / 'website' / 'docs'


def export_docs():
    # Only export versioned public content, never local notes or raw data.
    paths = [Path(p) for p in subprocess.check_output(
        ['git', 'ls-files', '--deduplicate'], cwd=ROOT, text=True).splitlines()
        if p in ('README.md', 'CATALOG.md') or p.startswith(('docs/', 'solutions/'))]
    paths = [p for p in paths if not any(
        part.startswith('.') or part == 'raw' for part in p.parts)]
    subprocess.run(['bash', 'scripts/check-anonymization.sh',
                    *map(str, paths)], cwd=ROOT, check=True)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for path in paths:
        source = ROOT / path
        if not source.is_file():
            continue
        target = OUT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix.lower() != '.md':
            shutil.copyfile(source, target)
            continue
        text = source.read_text(encoding='utf-8')
        metadata = frontmatter(source)
        text = re.sub(r'^---\n.*?\n---\n', '', text, count=1, flags=re.S)
        def resolve_directory_link(match):
            link = match.group(1)
            if '://' in link or link.startswith(('#', '/')):
                return match.group(0)
            destination, sep, anchor = link.partition('#')
            directory = (source.parent / destination).resolve()
            if directory.is_dir() and (directory / 'README.md').is_file():
                destination = os.path.relpath(directory / 'README.md', source.parent)
                return '](' + destination + (sep + anchor if sep else '') + ')'
            return match.group(0)
        text = re.sub(r'\]\(([^\s)]+)\)', resolve_directory_link, text)
        title = metadata.get('title') or next(iter(re.findall(r'^# (.+)$', text, re.M)), path.stem)
        # Original card slugs are local names and collide across categories.
        header = {'title': title}
        if path == Path('README.md'):
            header.update(slug='/', sidebar_position=0)
        elif path == Path('CATALOG.md'):
            header['sidebar_position'] = 1
        target.write_text('---\n' + '\n'.join(
            f'{key}: {json.dumps(value, ensure_ascii=False)}'
            for key, value in header.items()) + '\n---\n\n' + text, encoding='utf-8')
    print(f'Exported public content to {OUT.relative_to(ROOT)}')


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--docs", action="store_true", help="Export the public documentation tree")
    if parser.parse_args().docs:
        export_docs()
    else:
        export_catalog()
