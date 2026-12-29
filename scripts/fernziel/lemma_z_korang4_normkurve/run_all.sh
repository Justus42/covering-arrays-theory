#!/usr/bin/env bash
# Reproduktion zu docs/fernziel/LEMMA_Z_KORANG4_NORMKURVE_OPUS.md.
# Standard (nur Python-Standardbibliothek, deterministisch, ca. 20 s): F1, F2, F3; Ausgabe wird mit
#   referenz.txt verglichen.
# Mit --sat zusaetzlich die CP-SAT-Laeufe S1, X1, S2 (OR-Tools 9.15, 4 Worker, Seed 7). Ihre
#   Statuszeilen stehen in referenz_sat.txt; UNKNOWN-Zeilen (Zeitlimit) koennen je nach Hardware
#   abweichen. Laufzeit etwa 1,3 h. Zeugen landen in einem Temp-Ordner.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
out=$(mktemp)
{
  echo "== F1 sichere Geraden (Satz A) und sichere Geraden je freier Ebene"
  python3 f1_sichere_geraden.py 7 11 13
  echo "== F2 Konstanten von Satz B"
  python3 f2_konstanten.py 3000
  echo "== F3 Ebenenbedingung (S2) fuer andere Spaltenmengen"
  python3 f3_allgemein.py 7
  python3 f3_allgemein.py 13
} > "$out"
if diff -u referenz.txt "$out"; then echo "OK: Ausgabe gleich referenz.txt"; else echo "ABWEICHUNG"; exit 1; fi
rm -f "$out"
if [[ "${1:-}" == "--sat" ]]; then
  here=$(pwd)
  tmp=$(mktemp -d)
  cd "$tmp"
  export PYTHONPATH="$here"
  {
    echo "== S1 A3-Schichten ohne sichere 2-Flaeche"
    python3 "$here/s1_a3_sat.py" 7 0 60 4
    python3 "$here/s1_a3_sat.py" 7 1 120 4
    python3 "$here/s1_a3_sat.py" 13 0 120 4
    echo "== X1 Projektion von einer Spalte"
    python3 "$here/s3_projektion_sat.py" 5 120 4
    python3 "$here/s3_projektion_sat.py" 7 200 4
    echo "== S2 4D: W-Schicht ohne sichere 2-Flaeche"
    for d in 0 2; do python3 "$here/s2_4d_sat.py" 7 $d 900 4; done
  } | grep -v "Zeuge:" | tee "$tmp/sat.txt"
  if diff -u "$here/referenz_sat.txt" "$tmp/sat.txt"; then echo "OK: SAT-Status gleich referenz_sat.txt"; else echo "ABWEICHUNG (SAT; bei UNKNOWN moeglich)"; fi
fi
