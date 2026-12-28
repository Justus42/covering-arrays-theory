#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
{
  python3 -u verify_helium.py
  python3 -u verify_second_step.py | sed 's/ ([0-9.]*s)\.$//'
} > "$tmp/output.txt"
diff -u output.txt "$tmp/output.txt"
echo "Helium verification reproduced verbatim."
