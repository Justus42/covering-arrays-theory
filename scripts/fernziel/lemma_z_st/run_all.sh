#!/usr/bin/env bash
# Lemma Z, Schichtaussage (St): Reproduktion der Kontrollen (Bericht docs/fernziel/LEMMA_Z_ST_OPUS.md).
# Voraussetzungen: Python 3, ortools (CP-SAT, getestet 9.15), python-sat (CaDiCaL 1.5.3), networkx.
# Dauer: etwa 6 min auf einem Kern (davon schicht_sat.py q = 4, c = 1 rund 5 min).
# Suchlaeufe (w_cpsat.py, schicht_cpsat.py, phantom_sat.py bei q = 7, schicht_sat.py mit SAT-Ergebnis)
# gehoeren nicht zur Reproduktion; Protokoll in suchlog.txt, Zeugen in witness/.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
strip() { sed -E 's/ \[[0-9]+s\]//'; }
{
  echo "== 1. T(u) auf der Normkurve (Satz H, Lemma T)"
  python3 trisekanten.py 5 7 8 9 11 13
  echo "== 2. Satz F: gebrochenes Matching der Mischung zweier Transversalen"
  python3 fraktional.py 5 7
  echo "== 3. Reine W-Phantome bei q = 5 (SAT)"
  for d in 2 3; do for s in 1 2 3; do python3 phantom_sat.py 5 $d $s | strip; done; done
  echo "== 4. Zeugen (ohne Loeser geprueft: Schichteigenschaft, M mit networkx; tau, P mit CP-SAT)"
  python3 schicht_check.py 4 witness/S_q4_c2_M6.txt
  for d in 2 3 4; do
    echo " W_q5_d$d:"; python3 w_analyse.py 5 witness/W_q5_d$d.txt; python3 lift_check.py 5 witness/W_q5_d$d.txt
  done
  echo "== 5. Schicht [4]^4, c = 1: gibt es M >= 2? (SAT)"
  python3 schicht_sat.py 4 1 2 | strip
} > output.neu.txt
diff -u output.txt output.neu.txt && rm output.neu.txt && echo "OK: output.txt reproduziert"
