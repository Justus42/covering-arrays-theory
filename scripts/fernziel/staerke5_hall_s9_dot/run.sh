#!/bin/sh
set -eu
unset PYTHONSAFEPATH PYTHONPATH
cd "$(dirname "$0")"
base=$(pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT HUP INT TERM
threads=${NPROC:-4}
CXX=${CXX:-g++}
CXXFLAGS=${CXXFLAGS:--O3 -mavx2}
export OPENBLAS_NUM_THREADS=1
for p in s9 stage2 stage3 audit independent; do
  "$CXX" -std=c++17 $CXXFLAGS -fopenmp "$p.cpp" -o "$work/$p"
done
mkdir -p "$work/run1" "$work/run2"
"$work/independent" > "$work/independent.txt"
cmp ref/independent.txt "$work/independent.txt"
"$work/audit" > "$work/audit_cpp.txt"
cmp ref/audit_cpp.txt "$work/audit_cpp.txt"
python3 -B audit.py "$work/audit_cpp.txt" > "$work/audit_py.txt"
cmp ref/audit_py.txt "$work/audit_py.txt"
# Optional smoke test only, never a complete verification in this mode.
if [ "${1:-}" = '--audit-only' ]; then
  echo 'Unabhängige Aufzählung und Ranggegenproben identisch (kein Volllauf).'
  exit 0
fi
i=0
end=192972
if [ "${1:-}" = '--block' ]; then
  i=${2:?numerischer Blockanfang fehlt}
  [ "$i" -ge 0 ] && [ "$i" -lt 192972 ] && [ $((i%10000)) -eq 0 ] || exit 2
  end=$((i+1))
fi
while [ "$i" -lt "$end" ]; do
  "$work/s9" 10000 "$threads" "$i" > "$work/run1/$i.txt" 2> "$work/one.log"
  cmp "ref/run1/$i.txt" "$work/run1/$i.txt"
  "$work/stage2" "$threads" < "$work/run1/$i.txt" > "$work/run2/$i.txt" 2> "$work/two.log"
  cmp "ref/run2/$i.txt" "$work/run2/$i.txt"
  printf 'Block %s: beide Stufen identisch\n' "$i"
  i=$((i+10000))
done
if [ "${1:-}" = '--block' ]; then
  echo 'Stichprobenblock identisch (kein Volllauf).'
  exit 0
fi
# glob order is deterministic under LC_ALL=C; the summary checks every chunk by numeric index.
export LC_ALL=C
cat "$work"/run2/*.txt > "$work/stage2all.txt"
"$work/stage3" < "$work/stage2all.txt" > "$work/stage3.txt"
cmp ref/stage3.txt "$work/stage3.txt"
python3 -B finalcheck.py "$work/stage3.txt" > "$work/finalcheck.txt"
cmp ref/finalcheck.txt "$work/finalcheck.txt"
python3 -B summary.py "$work" > "$work/summary.txt"
cmp ref/summary.txt "$work/summary.txt"
grep -h '^DH7 ' "$work"/run1/*.txt > "$work/dh7.txt"
"$work/stage2" "$threads" < "$work/dh7.txt" > "$work/dhcheck.txt" 2> "$work/dh.log"
cmp ref/dhcheck.txt "$work/dhcheck.txt"
cat "$work/summary.txt"
cat "$work/stage3.txt"
printf '%s\n' 'Alle Referenzvergleiche identisch.'
