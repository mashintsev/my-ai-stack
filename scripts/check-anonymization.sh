#!/usr/bin/env bash
# Scan files for leaks of project-identifying data.
#
# Usage: scripts/check-anonymization.sh [--staged] [files...]
#   no args   — all tracked text files
#   --staged  — files staged for commit
#
# Denylist (one case-insensitive term per line, '#' comments allowed):
#   - local file .anonymize-denylist (gitignored), or
#   - env var ANONYMIZE_DENYLIST (CI secret).
# Lines containing "anon-ok" are ignored.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

if [[ "${1:-}" == "--staged" ]]; then
  files=$(git diff --cached --name-only --diff-filter=ACMR)
elif [[ $# -gt 0 ]]; then
  files=$(printf '%s\n' "$@")
else
  files=$(git ls-files)
fi

# Skip files that define the rules themselves, and binaries.
files=$(printf '%s\n' "$files" | grep -vE '^(scripts/check-anonymization\.sh|\.anonymize-denylist\.example|docs/anonymization\.md)$' | grep -E '\.(md|txt|ya?ml|json|toml|sh|py|js|ts)$' || true)
[[ -z "$files" ]] && exit 0

# name|regex
patterns=(
  'email|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
  'internal domain|(?i)[A-Za-z0-9-]+\.(corp|internal|intra|lan|local)\b'
  'private IP|\b(10\.[0-9]{1,3}|192\.168|172\.(1[6-9]|2[0-9]|3[01]))\.[0-9]{1,3}\.[0-9]{1,3}\b'
  'ticket key|\b(?!(?:ADR|R|SHA|ISO|UTF|RFC|CVE|GPT|HTTP|TLS|PEP)-)[A-Z][A-Z0-9]{1,9}-[0-9]{2,6}\b'
  'secret|(?i)(api[_-]?key|secret|token|password)["'"'"' ]*[:=] *["'"'"']?[A-Za-z0-9_\-]{12,}'
  'aws key|AKIA[0-9A-Z]{16}'
  'private git host|(?i)(gitlab|bitbucket|git)\.[a-z0-9-]+\.(ru|com|net|io)/'
)
allow_email='noreply@|example\.(com|org)|@users\.noreply\.github\.com'

denylist_file=$(mktemp)
trap 'rm -f "$denylist_file"' EXIT
{ [[ -f .anonymize-denylist ]] && cat .anonymize-denylist; printf '%s\n' "${ANONYMIZE_DENYLIST:-}"; } \
  | sed -e 's/#.*//' -e 's/[[:space:]]*$//' | grep -v '^$' > "$denylist_file" || true

fail=0
report() { echo "✗ $1: $2"; fail=1; }

while IFS= read -r f; do
  [[ -f "$f" ]] || continue
  for entry in "${patterns[@]}"; do
    name=${entry%%|*}; re=${entry#*|}
    while IFS= read -r hit; do
      [[ -z "$hit" ]] && continue
      [[ "$hit" == *anon-ok* ]] && continue
      [[ "$name" == email ]] && echo "$hit" | grep -qE "$allow_email" && continue
      report "$name" "$f:$hit"
    done < <(PAT="$re" perl -ne 'print "$.:$_" if /$ENV{PAT}/' "$f" 2>/dev/null || true)
  done
  if [[ -s "$denylist_file" ]]; then
    while IFS= read -r hit; do
      [[ -z "$hit" || "$hit" == *anon-ok* ]] && continue
      report "denylist" "$f:$hit"
    done < <(grep -niF -f "$denylist_file" "$f" || true)
  fi
done <<< "$files"

if [[ $fail -ne 0 ]]; then
  echo
  echo "Anonymization check failed. Generalize the text (docs/anonymization.md) or mark a false positive with 'anon-ok'."
  exit 1
fi
echo "✓ anonymization check passed"
