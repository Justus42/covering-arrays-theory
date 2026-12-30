#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
"${CXX:-g++}" -std=c++17 -O3 -ffp-contract=off -Wall -Wextra exact_q3_helium.cpp -o "$work/exact_q3_helium"
{
    "$work/exact_q3_helium"
    python3 -I -u verify_kappa4.py
} > "$work/output"
cat "$work/output"
if [[ "${1:-}" == "--update" ]]; then
    cp "$work/output" referenz.txt
    echo "UPDATED referenz.txt"
else
    diff -u referenz.txt "$work/output"
    echo "OK: Ausgabe gleich referenz.txt"
fi
