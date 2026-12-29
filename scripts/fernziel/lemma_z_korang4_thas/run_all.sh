#!/usr/bin/env bash
# Reproduktion zu docs/fernziel/LEMMA_Z_KORANG4_THAS_OPUS.md.
# Nur Python-Standardbibliothek, deterministisch, etwa 5 min auf einem Kern.
#   A1  (p-1)- und p-Boegen in PG(2,p) ausserhalb von Kegelschnitten, p = 7, 11, 13
#   A2  Hebung zu p-Boegen in PG(3,p) (=> jeder p-Bogen liegt auf einer Normkurve), p = 7, 11, 13
#   A3  projektive Invarianz des Korang-4-Modells
#   A4  Bausteine von Satz H fuer entartete Spaltenmengen, p = 13, 17, 19, 23, 29
# Ausgabe wird mit referenz.txt verglichen (ohne Zeiten).
# Mit --p17 zusaetzlich A1 fuer p = 17 (etwa 30-60 min; Ergebnis in referenz_p17.txt).
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
out=$(mktemp)
{
  echo "== A1 ebene Boegen ausserhalb von Kegelschnitten"
  for p in 7 11 13; do python3 a1_ebene.py $p; python3 a1_ebene.py $p $p; done
  echo "== A2 Hebungen zu p-Boegen in PG(3,p)"
  for p in 7 11 13; do python3 a2_hebung.py $p; done
  echo "== A3 projektive Invarianz"
  python3 a3_invarianz.py
  echo "== A4 Bausteine von Satz H fuer allgemeine Spaltenmengen"
  for p in 13 17 19 23 29; do python3 a4_bausteine.py $p; done
} > "$out"
if diff -u referenz.txt "$out"; then echo "OK: Ausgabe gleich referenz.txt"; else echo "ABWEICHUNG"; exit 1; fi
rm -f "$out"
if [[ "${1:-}" == "--p17" ]]; then
  out=$(mktemp)
  python3 a1_ebene.py 17 > "$out"
  if diff -u referenz_p17.txt "$out"; then echo "OK: A1 p = 17 gleich referenz_p17.txt"; else echo "ABWEICHUNG p = 17"; exit 1; fi
  rm -f "$out"
fi
