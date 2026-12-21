#!/usr/bin/env bash
# K7.1, LP-Relaxation der exakten Überdeckung (6,9^2,5) -> (7,9^3,5) je Spezies von 4-MOLS(9).
# Aufruf aus diesem Verzeichnis: ./run_all.sh > output.txt 2>&1
# Voraussetzungen: gcc, dreadnaut (nauty 2.8), python3 mit numpy, scipy, highspy, python-flint.
set -euo pipefail
cd "$(dirname "$0")"
t0=$(date +%s)
echo "# k71_farkas $(date -u +%Y-%m-%dT%H:%M:%SZ), Commit $(git rev-parse --short HEAD)"
echo "# Hardware: $(lscpu | grep 'Model name' | sed 's/ \+/ /g'), $(nproc) Threads"
echo "# $(python3 -c 'import highspy, flint, scipy, numpy; print("HiGHS", highspy.Highs().version(), "| python-flint", flint.__version__, "| scipy", scipy.__version__, "| numpy", numpy.__version__)')"
step() { echo >&2; echo "===== $* =====" >&2; local s=$(date +%s.%N); "$@"; echo "[Dauer $(echo "$(date +%s.%N) - $s" | bc) s]" >&2; }
# 0. Eingabe aus der bestehenden Kette (unverändert): cand2 und species4.json
( cd ../mds_q9_t7 && gcc -O2 -o cand2 cand2.c && python3 species4.py )
echo "species4.json: $(sha256sum ../mds_q9_t7/species4.json | cut -c1-64) (erwartet f234b1d5b0970bd3723c35d438cd4e675afb97ed19950c29629f0108798eebba)"
mkdir -p work
# 1. Matrizen und Bahnen unter Aut(X)
step python3 build.py | tee work/build.txt
step python3 orbit.py $(seq 0 95) | tee work/orbit.txt
# 2. Bahnen-LP (Simplex), kleinste zuerst; exakte Bestätigung; Zertifikate; unabhängige Prüfung auf der vollen Matrix
IDX=$(sort -k3 -n work/orbit.txt | awk '{print $1}')
step python3 olp.py simplex $IDX | tee work/olp_simplex.txt
step python3 exact.py $IDX | tee work/exact.txt
step python3 cert.py $(seq 0 95) | tee work/cert.txt
step python3 verify.py $(seq 0 95)
step python3 table.py
step python3 neg.py
# 3. Verschärfung (kurz): Cliquen-Schnitte; Tiefe 1 (branch1.py) nur einzeln, siehe branch1_output.txt
step python3 cuts.py 30 95
echo; echo "# Gesamtdauer $(( $(date +%s) - t0 )) s"
