#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
CXX=${CXX:-c++}
"$CXX" -O3 -std=c++17 helium_dd.cpp -o "$tmp/helium_dd"
{
  python3 helium_checks.py
  "$tmp/helium_dd" s3
  "$tmp/helium_dd" p5
  "$tmp/helium_dd" p7_check_wit11
  "$tmp/helium_dd" p7_raw_audit
  "$tmp/helium_dd" p7_3class_dd12
  echo "all helium checks OK"
} > "$tmp/out.txt"
cmp ref.txt "$tmp/out.txt"
cat "$tmp/out.txt"
