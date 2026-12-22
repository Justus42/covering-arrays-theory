#!/usr/bin/env bash
# solve_kissat.sh CNF PREFIX SECONDS   (fallback for cases CaDiCaL leaves open)
# kissat writes a binary DRAT proof; drat-trim checks it backwards and emits
# the core as binary LRAT (-L -C); the verified checker cake_lsr checks that
# LRAT.  Writes PREFIX.log (kissat), PREFIX.drattrim, PREFIX.check (cake_lsr)
# and PREFIX.status (same fields as ../t4_sat/solve_cert.sh, plus
# solver=kissat, drat_sha256, drat_trim).  Proof files are deleted after
# hashing; kissat is deterministic, the same command reproduces them.
set -uo pipefail
cnf=$1; p=$2; secs=$3
TOOLS=${TOOLS:-$(dirname "$0")/../t4_sat/tools}
KIS=$TOOLS/kissat/build/kissat; DT=$TOOLS/drat-trim/drat-trim; LSR=$TOOLS/cake_lpr/cake_lsr
start=$(date +%s)
timeout "$secs" "$KIS" "$cnf" "$p.drat" > "$p.log" 2>&1; rc=$?
res=$(grep -m1 '^s ' "$p.log" | cut -c3-); res=${res:-UNKNOWN}
dsha=$(sha256sum < "$p.drat" | cut -c1-64)
dt=none; ver=none; lsha=none
if [[ $rc == 20 ]]; then
  timeout "$secs" "$DT" "$cnf" "$p.drat" -L "$p.lrat" -C -w -t "$secs" > "$p.drattrim" 2>&1
  dt=$(tr -d '\r' < "$p.drattrim" | grep -m1 '^s ' | cut -c3-); dt=${dt:-none}
  lsha=$(sha256sum < "$p.lrat" | cut -c1-64)
  "$LSR" --CML_HEAP_SIZE="${HEAP:-3072}" --CML_STACK_SIZE="${STACK:-1024}" "$cnf" "$p.lrat" > "$p.check" 2>&1
  ver=$(grep -m1 '^s ' "$p.check" | cut -c3-); ver=${ver:-none}
fi
rm -f "$p.drat" "$p.lrat"
wall=$(( $(date +%s) - start ))
conf=$(grep -m1 '^c conflicts:' "$p.log" | awk '{print $3}')
cpu=$(grep -m1 '^c process-time:' "$p.log" | awk '{print $(NF-1)}')
echo "$(basename "$cnf") rc=$rc result=$res check=$ver conflicts=${conf:-?} cpu=${cpu:-?} wall=$wall lrat_sha256=$lsha xz_bytes=dropped solver=kissat drat_sha256=$dsha drat_trim=$dt" | tee "$p.status"
