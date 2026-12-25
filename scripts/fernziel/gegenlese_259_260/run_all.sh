#!/usr/bin/env bash
# Gegenlese 259/260 (docs/fernziel/GEGENLESE_259_260_OPUS.md): Reproduktion.
# Schnellteil (Standard, etwa 10 s): A (Satz 1, Korollar 1b), B (Satz 1a/1b, Profil I), C1/C2 (q = 25), Zeuge q = 4.
#   ./run_all.sh          -> prueft SHA256SUMS, vergleicht mit output.txt (bytegleich)
#   ./run_all.sh --neu    -> schreibt output.txt neu
# SAT-Gegenlaeufe (lang, bis etwa 2,5 h; Zeitlimit 1800 s je Instanz, CaDiCaL 1.9.5):
#   GEGENLESE_SAT=1 ./run_all.sh   -> zusaetzlich C3 (q = 25 ohne 3-Geraden-Satz), C4 (q = 4, c = 2, geradeneinfach,
#                                     nur (0,0,0,0) in S) und C5 (q = 4, c = 2, nur I0 und Faser (0,0)),
#                                     Vergleich mit output_sat.txt. Wird eine Instanz dort (andere Hardware)
#                                     entschieden, weicht der Vergleich an dieser Zeile ab.
#                                     output_sat.txt stammt aus parallelen Einzellaeufen derselben Funktionen
#                                     (4 vCPU, 25.12.2026): alle UNSAT-Instanzen nicht entschieden.
# Zeiten gehen nach stderr, output*.txt enthalten nur deterministischen Text.
# Abhaengigkeiten: python3, networkx, python-sat (CaDiCaL 1.9.5): pip install python-sat networkx
set -euo pipefail
cd "$(dirname "$0")"
run() {
  python3 a_satz1_korollar1b.py
  python3 b_lv_profile.py
  python3 c_helium_checks.py schnell
}
if [[ "${1:-}" == "--neu" ]]; then
  run > output.txt
  echo "output.txt neu geschrieben"
  if [[ "${GEGENLESE_SAT:-0}" == "1" ]]; then
    python3 c_helium_checks.py sat > output_sat.txt
    echo "output_sat.txt neu geschrieben"
  fi
else
  sha256sum -c --quiet SHA256SUMS
  run | diff -u output.txt -
  echo "OK: output.txt bytegleich reproduziert"
  if [[ "${GEGENLESE_SAT:-0}" == "1" ]]; then
    python3 c_helium_checks.py sat | diff -u output_sat.txt -
    echo "OK: output_sat.txt bytegleich reproduziert"
  fi
fi
