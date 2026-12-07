#!/usr/bin/env bash
# R1-OBEN-EMPIRIE: build fusion arrays, dual-verify (positive + negative control), log.
# Usage: scripts/r1_oben_empirie/build_verify.sh <workdir>   (run from repo root)
set -u
W=${1:?workdir}; mkdir -p "$W"
OUT=results/r1_oben_empirie; mkdir -p "$OUT"
LOG=$OUT/VERIFIKATION.log
{
echo "# R1-OBEN-EMPIRIE verification log"
echo "repo_commit $(git rev-parse HEAD)"
echo "fusion.py sha256 $(sha256sum scripts/r1_oben_empirie/fusion.py | cut -d' ' -f1)"
sha256sum -c verifiers/SHA256SUMS
echo "host $(nproc) threads, $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2)"
for p in "7 8" "15 16" "27 29" "29 31" "31 32"; do
  set -- $p; q=$1; Q=$2; k=$((q+2)); f=$W/q$q.txt
  python3 scripts/r1_oben_empirie/fusion.py $q $Q --out $f 2>&1
  N=$(wc -l < $f); name=CA_${N}_3_${k}_${q}.txt
  echo "== $name  sha256 $(sha256sum $f | cut -d' ' -f1)"
  t0=$(date +%s.%N); echo "start $(date -u +%FT%TZ) ./verifiers/ca_verify $name 3 $q"
  ./verifiers/ca_verify $f 3 $q 2>&1 | tail -1; echo "exit ${PIPESTATUS[0]} $(echo "$(date +%s.%N)-$t0" | bc) s"
  t0=$(date +%s.%N); echo "start $(date -u +%FT%TZ) python3 verifiers/verify_independent.py $name 3 $q -n $N -k $k"
  python3 verifiers/verify_independent.py $f 3 $q -n $N -k $k 2>&1 | tail -1; echo "exit ${PIPESTATUS[0]} $(echo "$(date +%s.%N)-$t0" | bc) s"
  if [ $q -ge 27 ]; then
    head -n -1 $f > $W/neg_q$q.txt; Nn=$((N-1))
    echo "-- negative control: last row removed (N=$Nn)"
    ./verifiers/ca_verify $W/neg_q$q.txt 3 $q > $W/neg1.log 2>&1; echo "ca_verify exit $?"
    python3 verifiers/verify_independent.py $W/neg_q$q.txt 3 $q -n $Nn -k $k > $W/neg2.log 2>&1; echo "verify_independent exit $?"
    gzip -9 -n -c $f > $OUT/$name.gz
  fi
done
} > $LOG 2>&1
cat $LOG
