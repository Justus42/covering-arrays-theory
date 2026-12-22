#!/usr/bin/env bash
# solve_cert.sh CNF PREFIX SECONDS
# CaDiCaL with binary LRAT proof; the proof is streamed into cake_lsr
# (verified checker) and, at the same time, hashed and xz-compressed.
# Writes PREFIX.log (solver), PREFIX.check (cake_lsr), PREFIX.lrat.sha256
# (SHA-256 of the uncompressed binary LRAT stream), PREFIX.lrat.xz (only if
# below 50 MiB) and PREFIX.status.
set -uo pipefail
cnf=$1; p=$2; secs=$3
TOOLS=${TOOLS:-$(dirname "$0")/tools}
CAD=$TOOLS/cadical/build/cadical; LSR=$TOOLS/cake_lpr/cake_lsr
rm -f "$p.fifo"; mkfifo "$p.fifo"
# cake_lsr touches its whole heap: limit it (MiB) when several runs share RAM.
# NOCHECK=1: no live check (proof only hashed); re-run deterministically to check.
if [[ ${NOCHECK:-0} == 1 ]]; then
  cat "$p.fifo" > /dev/null &
  echo "no live check (NOCHECK=1)" > "$p.check"
else
  "$LSR" --CML_HEAP_SIZE="${HEAP:-3072}" --CML_STACK_SIZE="${STACK:-1024}" \
    "$cnf" "$p.fifo" > "$p.check" 2>&1 &
fi
chk=$!
start=$(date +%s)
LIMIT=${LIMIT:-52428800}   # keep the compressed proof only below 50 MiB
{ timeout "$secs" "$CAD" --lrat=1 "$cnf" /dev/fd/3 3>&1 1>"$p.log" 2>&1; echo $? > "$p.rc"; } \
  | tee -p "$p.fifo" >(sha256sum | cut -d' ' -f1 > "$p.lrat.sha256") \
      >(xz -T1 -3 2>/dev/null | head -c "$((LIMIT + 1))" > "$p.lrat.xz") > /dev/null
wall=$(( $(date +%s) - start ))
rc=$(cat "$p.rc")
sleep 2
if (( $(stat -c %s "$p.lrat.xz") > LIMIT )); then
  rm -f "$p.lrat.xz"; echo "proof > 50 MiB compressed: not kept" > "$p.lrat.note"
fi
if [[ $rc == 20 ]]; then wait $chk; else kill $chk 2>/dev/null; wait $chk 2>/dev/null; fi
sleep 1
res=$(grep -m1 '^s ' "$p.log" | cut -c3-); res=${res:-UNKNOWN}
ver=$(grep -m1 '^s ' "$p.check" | cut -c3-); ver=${ver:-none}
conf=$(grep -m1 "^c conflicts:" "$p.log" | awk "{print \$3}")
cpu=$(grep -m1 'total process time since' "$p.log" | awk '{print $(NF-1)}')
echo "$(basename "$cnf") rc=$rc result=$res check=$ver conflicts=${conf:-?} cpu=${cpu:-?} wall=$wall lrat_sha256=$(cat "$p.lrat.sha256") xz_bytes=$(stat -c %s "$p.lrat.xz" 2>/dev/null || echo dropped)" | tee "$p.status"
rm -f "$p.fifo" "$p.rc"
