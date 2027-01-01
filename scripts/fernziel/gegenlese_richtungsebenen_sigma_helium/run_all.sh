#!/bin/sh
# Fremdgegenlese (Helium/Google): Dot MAX2-Richtungsebenen (445) & Fable Teil 2 (444).
# Deterministische Reproduktion ohne Zeiten; nur Python-Standardbibliothek.
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
( cd ../katalog_spreizungen_49_dot && sha256sum -c SHA256SUMS >/dev/null )
tmp=$(mktemp)
trap 'rm -f "$tmp"' 0 1 2 3 15
{
  echo "== check_sharedclass_indep.py =="
  PYTHONDONTWRITEBYTECODE=1 python3 check_sharedclass_indep.py
  echo "== check_katalog_zk_sigma.py =="
  PYTHONDONTWRITEBYTECODE=1 python3 check_katalog_zk_sigma.py
  echo "== check_theoreme_stichproben.py =="
  PYTHONDONTWRITEBYTECODE=1 python3 check_theoreme_stichproben.py
} > "$tmp"
if cmp -s "$tmp" referenz.txt; then
  echo "Referenz identisch"
else
  echo "ABWEICHUNG:"
  diff -u referenz.txt "$tmp" || true
  exit 1
fi
