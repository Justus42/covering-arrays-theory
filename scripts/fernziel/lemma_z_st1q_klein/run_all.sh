#!/usr/bin/env bash
# Lemma Z, (St_{1/q}) bei kleinem Ueberschuss: Reproduktion der Kontrollen
# (Bericht docs/fernziel/LEMMA_Z_ST1Q_KLEIN_OPUS.md).
# Abhaengigkeiten: Python 3 (getestet 3.13), ortools (CP-SAT, getestet 9.15),
#   python-sat (getestet 1.9.dev27 mit CaDiCaL 1.9.5 "cadical195" und Glucose 4 "glucose4"),
#   networkx (getestet 3.7). Installation: pip install ortools python-sat networkx
#   Die Datei gf.py (endliche Koerper) wird aus ../lemma_z_st4/ geladen.
# Laufzeit: etwa 4 min auf einem Kern (gemessen 25.12.2026, 4 vCPU, ohne Nebenlast).
# Suchlaeufe (suche.sh, lange phantom_sat.py- und min_rho-Aufrufe) gehoeren nicht zur Reproduktion;
# Aufrufe und Ergebnisse in suchlog.txt, Rohausgaben in logs/ (nicht im Repo).
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
strip() { sed -E 's/ \[[0-9]+s\]//'; }
{
  echo "== 1. Schranken (Satz S', Kontrollen K1-K3)"
  python3 schranken.py
  echo "== 2. Bezugs-OAs (linear, C* bei q = 9) und Phantom Nr. 288 (d)"
  python3 geo.py
  echo "== 3. Zaehlungen von Satz S' an gierigen Schichten"
  python3 satz_s_check.py pruefe 4 4 lin 30 1
  python3 satz_s_check.py pruefe 5 5 lin 30 1
  python3 satz_s_check.py pruefe 9 5 cstern 10 1
  echo "== 4. Achsenstern (Schaerfe der Schwelle c <= n - 3)"
  python3 satz_s_check.py achsenstern 5 5 lin
  python3 satz_s_check.py achsenstern 7 5 lin
  python3 satz_s_check.py achsenstern 9 5 cstern
  echo "== 5. Kleinstes rho, kleine Faelle (SAT, aufsteigend bis jmax)"
  python3 satz_s_check.py min_rho 4 4 1 lin 120 5
  echo "== 6. Reine 1-Phantome in 4 Spalten (SAT, alle vier Typen)"
  for q in 4 5; do for t in 1 2 3 4; do python3 phantom_sat.py frei $q 4 1 $t | strip; done; done
  echo "== 6b. Zeugen ohne Loeser (reine Phantome in 4 Spalten bei q = 7, 8)"
  for t in 1 2 3 4; do python3 phantom_sat.py zeuge 7 4 1 witness/phantom_q7_n4_m1_typ$t.txt; done
  python3 phantom_sat.py zeuge 7 4 2 witness/phantom_q7_n4_m2_typ0.txt
  python3 phantom_sat.py zeuge 8 4 1 witness/phantom_q8_n4_m1_typ1.txt
  python3 phantom_sat.py zeuge 8 4 2 witness/phantom_q8_n4_m2_typ0.txt
  echo "== 7. Fenster: ferne Schicht als Stoerung eines Bezugs-OA auf zwei Scheiben (SAT)"
  python3 phantom_sat.py fenster 7 5 lin 0 1 | strip
  python3 phantom_sat.py fenster 8 5 lin 0 1 | strip
  python3 phantom_sat.py fenster 9 5 lin 0 1 | strip
  python3 phantom_sat.py fenster 9 5 cstern 0 1 | strip
} > output.neu.txt
diff -u output.txt output.neu.txt && rm output.neu.txt && echo "OK: output.txt reproduziert"
