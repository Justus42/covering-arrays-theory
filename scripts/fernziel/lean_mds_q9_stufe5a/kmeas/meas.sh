#!/bin/bash
# usage: meas.sh file.lean  -> prints wall seconds and peak RSS (VmHWM) of the lean process
export PATH=$HOME/.elan/bin:$PATH
cd "$(dirname "$0")"
start=$(date +%s.%N)
lake env lean "$1" > "$1.log" 2>&1 &
pid=$!
peak=0
while kill -0 $pid 2>/dev/null; do
  for c in $(pgrep -P $pid) $pid; do
    h=$(grep VmHWM /proc/$c/status 2>/dev/null | awk '{print $2}')
    [ -n "$h" ] && [ "$h" -gt "$peak" ] && peak=$h
  done
  sleep 0.5
done
wait $pid; rc=$?
end=$(date +%s.%N)
printf "%s rc=%d wall=%.1f s peakRSS=%.2f GiB\n" "$1" $rc $(echo "$end - $start" | bc) $(echo "$peak/1048576" | bc -l)
