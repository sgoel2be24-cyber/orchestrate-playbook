#!/usr/bin/env bash
# Scan a folder or zip for likely secrets before sharing it. Prints matching file names, never the values.
# Usage: scan_secrets.sh <folder-or-zip> [personal-email]
set -uo pipefail
target="$1"; email="${2:-}"
pattern='fw_[A-Za-z0-9]{12,}|sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|Bearer [A-Za-z0-9_-]{16,}|-----BEGIN [A-Z ]*PRIVATE KEY'
[ -n "$email" ] && pattern="$pattern|$(printf '%s' "$email" | sed 's/[.]/\\./g')"
dir="$target"
if [ -f "$target" ]; then dir="$(mktemp -d)"; unzip -q "$target" -d "$dir"; fi
hits=$(grep -rlIE "$pattern" "$dir" || true)
creds=$(find "$dir" \( -name '.env' -o -name 'auth.json' -o -name 'credentials*' \) -print)
if [ -z "$hits$creds" ]; then echo "clean"; else printf 'REVIEW:\n%s\n%s\n' "$hits" "$creds"; exit 1; fi
