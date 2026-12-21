#!/usr/bin/env bash
# Dreiteilnetze: 3- und 4-Teilnetze aller Zweierschnitte (Teil A, q = 9 mit Kontrollen q = 7, 8) und
# Evans/Pott-Netze (Teil B, p = 7, 11, 13). Aufruf: ./run_all.sh > output.txt 2>&1
# Voraussetzungen: gcc, nauty/Traces (dreadnaut), Python 3 mit numpy, scipy, sympy. Dauer etwa 25 min auf 4 Kernen.
# Nutzt die Programme aus ../mds_q9_t7 und ../q9_tabelle_ca unverändert (Verweise in work/, siehe setup_work.sh).
set -euo pipefail
cd "$(dirname "$0")"
t0=$(date +%s)
echo "# dreiteilnetze $(date -u +%Y-%m-%dT%H:%M:%SZ), Commit $(git rev-parse --short HEAD)"
echo "# Hardware: $(lscpu | grep 'Model name' | sed 's/ \+/ /g'), $(nproc) Threads; $(dreadnaut --version 2>&1 | head -1 || true)"
echo "# EW-Daten: $(cd ../mds_q9_t7/data && sha256sum maxMOLS9.4.txt maxMOLS9.5.txt | tr '\n' ' ')"
rm -rf work && ./setup_work.sh
cd work
export PYTHONPATH=$PWD
step() { echo; echo "===== $* ====="; local s=$(date +%s.%N); "$@"; echo "[Dauer $(echo "$(date +%s.%N) - $s" | bc) s]"; }
# Klassenvertreter: q = 9 (wie q9_tabelle_ca), Kontrollen q = 7, 8
step python3 gen_classes.py
step python3 gen_kontrollen.py
# Positiv-/Negativkontrollen der beiden Prüfwege
step python3 kontrollen.py
# Teil A: Prüfweg A (kanonische Formen) und Prüfweg B (direkte Auszählung, C), Abgleich je Klasse
for q in 7 8; do step python3 pfad_a.py $q pa$q.json classes_q$q.json; step python3 pfad_b_run.py $q pa$q.json classes_q$q.json; done
step python3 pfad_a.py 9 pa9.json classes.json
step python3 pfad_b_run.py 9 pa9.json classes.json
step python3 bericht.py
# Teil B
step python3 evans.py
sha256sum pa7.json pa8.json pa9.json evans.json classes.json classes_q7.json classes_q8.json
echo; echo "# Gesamtdauer $(( $(date +%s) - t0 )) s"
