#!/usr/bin/env python3
"""Export public catalog documents without changing their source files."""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from catalog import ROOT, frontmatter

OUT = ROOT / 'website' / 'docs'


def main():
    # Only export versioned public content, never local notes or raw data.
    paths = [Path(p) for p in subprocess.check_output(
        ['git', 'ls-files'], cwd=ROOT, text=True).splitlines()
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


if __name__ == '__main__':
    main()
