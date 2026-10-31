#!/usr/bin/env bash
# Build code.zip with the official command (check it against this edition's rules), then verify it.
# Usage: run from the contest repo root: bash /path/to/package.sh [output-dir]
set -euo pipefail
out="${1:-submission}"
mkdir -p "$out"
zip -qr "$out/code.zip" README.md code -x "*/__pycache__/*" "*/.venv/*" "*/venv/*" "*/node_modules/*" "*/.git/*" "*/.DS_Store"
echo "files: $(unzip -Z1 "$out/code.zip" | grep -vc '/$')"
bad=$(unzip -Z1 "$out/code.zip" | grep -cE '^dataset/|__pycache__|\.(zip|tar|gz|tgz|7z|rar)$|(^|/)\.env' || true)
echo "forbidden entries: $bad"
for f in README.md code/evaluation/evaluation_report.md code/evaluation/usage_report.md; do
  unzip -Z1 "$out/code.zip" | grep -qx "$f" && echo "present: $f" || echo "MISSING: $f"
done
[ "$bad" = 0 ]
