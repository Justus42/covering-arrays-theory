#!/bin/sh
# Independent verification suite for GEGENLESE_ANDRE_RA_HELIUM.md
# Bundled review of Opus #413 (A), #414 (B), #415 (C).
# POSIX sh, g++ (C++17), python3 (stdlib only). No timings in ref.txt.
set -eu
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' 0 HUP INT TERM
export PYTHONSAFEPATH=1 LC_ALL=C
unset PYTHONPATH

(cd "$HERE" && sha256sum -c --quiet SHA256SUMS)

g++ -O3 -std=c++17 "$HERE/helium_dz_mix.cpp" -o "$TMP/helium_dz_mix"
g++ -O3 -std=c++17 "$HERE/helium_dl125_sample.cpp" -o "$TMP/helium_dl125_sample"

{
  python3 -I -B "$HERE/helium_checks.py"
  "$TMP/helium_dz_mix" 2 2 3
  "$TMP/helium_dl125_sample" 50 0 1000
} > "$TMP/out.txt"

if ! diff -u "$HERE/ref.txt" "$TMP/out.txt"; then
  echo "MISMATCH against ref.txt" >&2
  exit 1
fi
echo "ALL HELIUM CHECKS IDENTICAL TO ref.txt"
