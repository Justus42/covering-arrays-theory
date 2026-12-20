#!/usr/bin/env bash
# Gesamtlauf: Stufe A, B, C mit allen Kontrollen. Aufruf aus diesem Verzeichnis: ./run_all.sh > output.txt 2>&1
set -euo pipefail
cd "$(dirname "$0")"
REPO=$(git rev-parse --show-toplevel)
TMP=${TMPDIR:-/tmp}/mds_4_11_9_$$; mkdir -p "$TMP"
t0=$(date +%s)
echo "# mds_4_11_9 Gesamtlauf $(date -u +%Y-%m-%dT%H:%M:%SZ), Commit $(git rev-parse --short HEAD)"
echo "# Hardware: $(lscpu | grep 'Model name' | sed 's/ \+/ /g'), $(nproc) Threads; nauty: $(dreadnaut --version 2>&1 | head -1 || true)"
gcc -O2 -o cand cand.c
gcc -O2 -o dlx dlx.c
step() { echo; echo "===== $* ====="; local s=$(date +%s.%N); "$@"; echo "[Dauer $(echo "$(date +%s.%N) - $s" | bc) s]"; }
step python3 planes.py
step python3 species.py 7 8 9
for q in 7 8 9; do step python3 stage_b.py $q; done
for q in 7 8 9; do step python3 orbit_check.py $q; done
for q in 7 8 9; do step python3 stage_c.py $q; done
for q in 7 8 9; do step python3 indep.py $q; done
for q in 7 8 9; do step python3 positive_c.py $q; done
echo; echo "===== Brückentest: Kontrollcode CA(6561; 4, 10, 9) gegen beide Verifier ====="
python3 export_control.py "$TMP/ctrl.txt" "$TMP/ctrl_neg.txt"
sha256sum "$TMP/ctrl.txt" | sed "s#$TMP/##"
set +e
"$REPO/verifiers/ca_verify" "$TMP/ctrl.txt" 4 9; echo "ca_verify Exit $?"
python3 "$REPO/verifiers/verify_independent.py" "$TMP/ctrl.txt" 4 9 -n 6561 -k 10; echo "verify_independent Exit $?"
"$REPO/verifiers/ca_verify" "$TMP/ctrl_neg.txt" 4 9 > /dev/null; echo "ca_verify Negativkontrolle Exit $? (erwartet 1)"
python3 "$REPO/verifiers/verify_independent.py" "$TMP/ctrl_neg.txt" 4 9 -n 6560 -k 10 > /dev/null; echo "verify_independent Negativkontrolle Exit $? (erwartet != 0)"
set -e
rm -rf "$TMP"
echo; echo "# Gesamtdauer $(( $(date +%s) - t0 )) s"
