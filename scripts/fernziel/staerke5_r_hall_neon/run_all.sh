#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
OUT="$DIR/output.txt"

t0=$(date +%s.%N)
{
  echo "=== [1] Hall(9): Fortsetzungsfehler, Bahnenstruktur & PG(2,9)-Zerlegung ==="
  python3 "$DIR/verify_hall9_obstruction.py"
  echo ""
  echo "=== [2] Allgemeine Derivations-Lemmas (q=3,5,7) & Hall(25) ==="
  python3 "$DIR/verify_hall25_and_lemmas.py"
} | tee "$OUT"
t1=$(date +%s.%N)
elapsed=$(python3 -c "print(f'{$t1 - $t0:.2f} s')")
echo "" | tee -a "$OUT"
echo "=== FERTIG (Laufzeit: $elapsed) ===" | tee -a "$OUT"
