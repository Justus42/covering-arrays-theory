#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -f SHA256SUMS ] && [ "${SKIP_SHA:-0}" != "1" ]; then
    sha256sum -c SHA256SUMS
fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
PYTHONSAFEPATH=1 python3 verify_part1.py > "$tmp/out"
"${CXX:-g++}" -std=c++17 -O3 verify_opus1.cpp -o "$tmp/verify_opus1"
"$tmp/verify_opus1" >> "$tmp/out"
"${CXX:-g++}" -std=c++17 -O3 rang7_min_research.cpp -o "$tmp/rang7_min_research"
"$tmp/rang7_min_research" >> "$tmp/out"
if [ "${GENERATE_REF:-0}" = "1" ]; then
    cp "$tmp/out" referenz.txt
    echo "referenz.txt neu geschrieben."
else
    diff -u referenz.txt "$tmp/out"
    echo "Alle Referenzausgaben identisch."
fi
