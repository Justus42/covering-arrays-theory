#!/usr/bin/env bash
# Gegenlese kappa_r (Opus): alle Kontrollen, etwa 2,5 CPU-Minuten, Python 3.10+ und NumPy.
# Teil A bits.py (exakte F_2-Algebra zu §2), Teil B wuerfel.py (volle Konstruktion r = 4),
# Teil C trend.py (Fehlerterme aus §§3-4 fuer p = 5 ... 23).
set -euo pipefail
cd "$(dirname "$0")"
{
  echo "== A bits.py";   python3 -I bits.py
  echo "== B wuerfel.py"; python3 -I wuerfel.py
  echo "== C trend.py";  python3 -I trend.py
} | tee /dev/stderr | diff -u reference.txt -
echo "OK: Ausgabe gleich reference.txt"
