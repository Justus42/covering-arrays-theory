#!/usr/bin/env bash
# Lemma Z, Korang 5, Phantome (Opus). Kontrollen zu Satz 1-3 und Phantom-Test q = 5, delta = 1.
# Standard: nur Standardbibliothek, etwa 5 s.  Mit --sat zusaetzlich k3_sat_q5.py (python-sat, etwa 3 min).
# Vergleich mit referenz.txt (ohne Zeiten); --neu schreibt referenz.txt neu.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
sat=0; neu=0
for a in "$@"; do
  case "$a" in --sat) sat=1;; --neu) neu=1;; esac
done
out="$(mktemp)"
for s in matching.py k1_reduktion.py k2_naben.py; do
  python3 -B -E -s "$s"
done > "$out"
ref=referenz.txt
if [ "$sat" = 1 ]; then
  python3 -B k3_sat_q5.py >> "$out"
  ref=referenz_sat.txt
fi
if [ "$neu" = 1 ]; then cp "$out" "$ref"; echo "$ref neu geschrieben"; exit 0; fi
if diff -u "$ref" "$out"; then echo "OK: Ausgabe gleich $ref"; else echo "ABWEICHUNG"; exit 1; fi
