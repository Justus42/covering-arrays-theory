#!/bin/sh
# Reproduces all Teil A sanity checks and Teil B computations of GEGENLESE_OV5_HELIUM.md.
# Dependencies: gcc (C stdlib), Python 3 (stdlib); optional: drat-trim (for p=3 Hall(9) DRAT check).
# Deterministic. Approx. 4-5 minutes on 4 CPU cores.
set -eu
cd "$(dirname "$0")"

T0=$(date +%s)
echo "=== Compile ==="
gcc -O3 -march=native -o q5_ovoids q5_ovoids.c
gcc -O3 -march=native -o pv5_direct pv5_direct.c
gcc -O3 -march=native -o pv5_check2 pv5_check2.c
gcc -O3 -march=native -o pv5_drat pv5_drat.c
gcc -O3 -march=native -o cmp_fable cmp_fable.c

{
  echo "=== [1] Teil A duality & pseudo-conic sanity check ==="
  python3 check_teil_a.py

  echo "=== [2] Klein-quadric Q+(5,3) spread classification (p=3) ==="
  t1=$(date +%s)
  ./q5_ovoids 3 cls3.txt 2>&1
  echo "elapsed_s=$(( $(date +%s) - t1 ))"

  echo "=== [3] Direct PG(5,3) pseudo-oval classification (p=3 positive control) ==="
  ./pv5_direct cls3.txt all
  ./pv5_check2 cls3.txt all

  echo "=== [4] Klein-quadric Q+(5,5) spread classification (p=5) ==="
  t1=$(date +%s)
  ./q5_ovoids 5 cls5.txt 2>&1
  echo "elapsed_s=$(( $(date +%s) - t1 ))"

  echo "=== [5] Independent GL(4,5) bijection vs Fable c25.txt & line-orbit check ==="
  t1=$(date +%s)
  ./cmp_fable cls5.txt ../staerke5_additiv/c25.txt
  echo "elapsed_s=$(( $(date +%s) - t1 ))"

  echo "=== [6] Direct PG(5,5) pseudo-oval classification (pv5_direct, all 21 classes / 49 orbits) ==="
  t1=$(date +%s)
  seq 0 20 | xargs -P 4 -I{} sh -c './pv5_direct cls5.txt all 0 {}' | sort -V > pv5_direct_out5.txt
  cat pv5_direct_out5.txt
  echo "elapsed_s=$(( $(date +%s) - t1 ))"

  echo "=== [7] Independent additive-MDS-code solver (pv5_check2, all 21 classes / 49 orbits) ==="
  t1=$(date +%s)
  seq 0 20 | xargs -P 4 -I{} sh -c './pv5_check2 cls5.txt all 0 {}' | sort -V > pv5_check2_out5.txt
  cat pv5_check2_out5.txt
  echo "elapsed_s=$(( $(date +%s) - t1 ))"

  echo "=== [8] Full 6x6-determinant conic check & solver cross-check (verify_all.py) ==="
  python3 verify_all.py --no-fable
  python3 -c '
import re
def parse(path, pat):
    d = {}
    with open(path) as f:
        for l in f:
            m = re.match(pat, l.strip())
            if m:
                cid, reg, oi, line, osz, sols, md, nodes = map(int, m.groups()[:8])
                d[(cid, oi)] = (reg, line, osz, sols, md, nodes)
    return d
d1 = parse("pv5_direct_out5.txt", r"CASE cls=\s*(\d+) reg=(\d+) orb=\s*(\d+) line=\s*(\d+) orbesz=\s*(\d+) sols=(\d+) max_depth=(\d+) nodes=(\d+)")
d2 = parse("pv5_check2_out5.txt", r"CHK2 cls=\s*(\d+) reg=(\d+) orb=\s*(\d+) line=\s*(\d+) orbesz=\s*(\d+) sols=(\d+) max_depth=(\d+) nodes=(\d+)")
assert set(d1.keys()) == set(d2.keys()) and len(d1) == 49
for k in sorted(d1):
    assert d1[k][:4] == d2[k][:4], (k, d1[k], d2[k])
print(f"CROSS_CHECK OK: 49/49 orbits match | pv5_direct_nodes={sum(v[5] for v in d1.values())} | pv5_check2_nodes={sum(v[5] for v in d2.values())} | nonreg_sols={sum(v[3] for v in d1.values() if v[0]==0)} | reg_sols={sum(v[3] for v in d1.values() if v[0]==1)} | sum_orbs={sum(v[2] for v in d1.values())}")
'

  echo "=== [9] DRAT proof test for Hall(9) (p=3) ==="
  TMPD=$(mktemp -d)
  ./pv5_drat cls3.txt 0 0 "$TMPD/h9.cnf" "$TMPD/h9.drat" 2>&1
  if command -v drat-trim >/dev/null 2>&1; then
    drat-trim "$TMPD/h9.cnf" "$TMPD/h9.drat" -f 2>&1 | tr '\r' '\n' | grep -E 's VERIFIED|s NOT VERIFIED|verification time|lemmas in core'
  else
    echo "drat-trim not on PATH (skip verification; CNF/DRAT generated OK)"
  fi
  rm -rf "$TMPD"
} > output.txt 2>&1

T1=$(date +%s)
echo "total_wall_seconds=$((T1 - T0))" > laufzeit.txt
echo "cpu_cores=4" >> laufzeit.txt
echo "date_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> laufzeit.txt
echo "compiler=$(gcc --version | head -n 1)" >> laufzeit.txt
echo "python=$(python3 --version)" >> laufzeit.txt
echo "done in $((T1 - T0))s"
