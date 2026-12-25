#!/usr/bin/env bash
# Lemma Z, (St4)/(PH4): Reproduktion der Kontrollen (Bericht docs/fernziel/LEMMA_Z_ST4_OPUS.md).
# Abhaengigkeiten: Python 3 (getestet 3.13), ortools (CP-SAT, getestet 9.15),
#   python-sat (getestet 1.9 mit CaDiCaL 1.9.5, Solver "cadical195"), networkx (getestet 3.7).
#   requirements: ortools>=9.15 python-sat>=1.9.dev0 networkx>=3.0
# Laufzeit: etwa 2 min auf einem Kern (gemessen 25.12.2026).
# Suchlaeufe (phantom.py ab q = 7, w_cpsat.py, fern.py, partiell.py, transversalen.py ab q = 8)
# gehoeren nicht zur Reproduktion; Aufrufe und Ergebnisse in suchlog.txt, Rohausgaben in logs/, Zeugen in witness/.
set -euo pipefail
cd "$(dirname "$0")"; HERE=$(pwd)
sha256sum -c --quiet SHA256SUMS
strip() { sed -E 's/ \[[0-9]+s\]//'; }
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
{
  echo "== 1. Schranken (Satz S, Satz V)"
  python3 schranken.py
  echo "== 2. Lineare Transversalen (Ebenen durch 0)"
  for q in 4 5 7 8 9 11; do python3 ebenen.py $q; done
  echo "== 3. Alle Transversalen durch 0 (SAT mit Sperrklauseln, vollstaendig)"
  for q in 4 5 7; do python3 transversalen.py $q | strip; done
  echo "== 4. Reine W-Phantome q = 4, 5 (SAT)"
  python3 phantom.py 4 0 | strip
  for u in 0 1 4 16 20 22 64 65 66 68 69 70; do (cd "$TMP" && python3 "$HERE/phantom.py" 4 0,$u) | strip | sed -E 's/ -> .*//'; done
  python3 phantom.py 5 0 | strip
  for u in 0 26 125 130 137; do python3 phantom.py 5 0,$u | strip; done
  for i in 0 1 2 3 4 5 6 7 8; do python3 phantom.py 5 bahn:$i | strip; done
  echo "== 5. Zeugen ohne Loeser"
  python3 zeugen_check.py fern 4 witness/W_q4_d2_fern.txt witness/transversalen_q4.txt
  for u in 1 4 16 22 65 66 68 70; do
    python3 zeugen_check.py phantom 4 witness/phantom_q4_r4_P0-$u.txt 0,$u
    python3 zeugen_check.py fern 4 witness/phantom_q4_r4_P0-$u.txt witness/transversalen_q4.txt
  done
  python3 zeugen_check.py transversale 4 witness/transversale_nichtlinear_q4.txt
  python3 zeugen_check.py transversale 9 witness/transversale_nichtadditiv_q9.txt
  python3 zeugen_check.py partiell 5 witness/I_q5_fern21.txt
  python3 zeugen_check.py partiell 7 witness/I_q7_fern.txt
  for q in 5 7; do for a in $q $((q-1)); do
    python3 achsenstern.py $q $a "$TMP/a.txt"; python3 zeugen_check.py fern $q "$TMP/a.txt" witness/ebenen_q$q.txt | sed -E 's#^[^:]*:#Achsenstern:#'
  done; done
  echo "== 6. Korrekturmultiset der fernen Schicht q = 4 (CP-SAT)"
  python3 w_analyse.py 4 witness/W_q4_d2_fern.txt
  echo "== 7. Zeugen des Vorgaengers q = 5: Naehe, Lemma R, Lemma D, Satz S"
  python3 naehe.py 5 ../lemma_z_st/witness/W_q5_d2.txt ../lemma_z_st/witness/W_q5_d3.txt ../lemma_z_st/witness/W_q5_d4.txt
  echo "== 8. Satz V, Stichprobe"
  python3 satzv_test.py 5 200 1
} > output.neu.txt
diff -u output.txt output.neu.txt && rm output.neu.txt && echo "OK: output.txt reproduziert"
