#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
# Reuse Nr. 429 up to (but excluding) the old driver.
sed '/^int main()/,$d' ../mds_obere_kante_p11_moonshot_astra/check.cpp > "$tmp/moonshot.h"
"${CXX:-g++}" -I"$tmp" -std=c++17 -O3 -march=native -Wall -Wextra -D_GLIBCXX_ASSERTIONS check.cpp -o "$tmp/check"
"$tmp/check" | tee "$tmp/out"
python3 count.py "$tmp/out" | tee "$tmp/count"
cat "$tmp/count" >> "$tmp/out"
diff -u ausgabe.txt "$tmp/out"
