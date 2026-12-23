#!/usr/bin/env bash
# Cube-and-conquer for one rim case (only for cases over the time limit).
#   ./cnc.sh MODEL Q IDX DEPTH SECONDS
# march_cu (pinned, built by ./run_all.sh tools) splits the case CNF into
# cubes; every cube CNF (case + cube literals as units) is solved with
# ../t4_sat/solve_cert.sh (LRAT, cake_lsr).  Completeness of the split is a
# separate certified run: taut.cnf = case + one clause (negated cube) per
# cube must be UNSAT, i.e. every model of the case lies in some cube.
set -euo pipefail
cd "$(dirname "$0")"
export TOOLS=${TOOLS:-$PWD/../t4_sat/tools}
OUT=${OUT:-$PWD/out}; RIMS=${RIMS:-$OUT}; PAR=${PAR:-3}
m=$1; q=$2; i=$3; d=$4; t=$5
n=$(printf "%s%d_rim%03d_cnc" "$m" "$q" "$i"); D="$OUT/$n"; mkdir -p "$D"
python3 rimcases.py "$m" "$q" "$RIMS/rims$((q - 1)).txt" "$i" "$D/base.cnf" --n4 min
echo "cnf $n/base sha256=$(sha256sum < "$D/base.cnf" | cut -c1-64)" > "$D/base.cnfsha"
"$TOOLS/cnc/march_cu/march_cu" "$D/base.cnf" -d "$d" -o "$D/cubes.icnf" > "$D/march.log" 2>&1 || true
grep -c '^a ' "$D/cubes.icnf" > "$D/ncubes.txt"
sha256sum "$D/cubes.icnf" > "$D/cubes.sha256"
python3 - "$D" <<'PY'
import sys, os
D = sys.argv[1]
head = [l for l in open(os.path.join(D, "base.cnf")) if l.startswith("p ")][0].split()
nv, nc = int(head[2]), int(head[3])
body = [l for l in open(os.path.join(D, "base.cnf")) if l[0] not in "cp"]
cubes = [list(map(int, l.split()[1:-1])) for l in open(os.path.join(D, "cubes.icnf")) if l.startswith("a ")]
with open(os.path.join(D, "taut.cnf"), "w") as g:
    g.write("c negated cubes\np cnf %d %d\n" % (nv, nc + len(cubes)))
    g.writelines(body)
    for c in cubes:
        g.write(" ".join(str(-x) for x in c) + " 0\n")
for k, c in enumerate(cubes):
    with open(os.path.join(D, "cube%04d.cnf" % k), "w") as g:
        g.write("c cube %d\np cnf %d %d\n" % (k, nv, nc + len(c)))
        g.writelines(body)
        for x in c:
            g.write("%d 0\n" % x)
PY
rm -f "$D/base.cnf"
for f in "$D"/taut.cnf "$D"/cube*.cnf; do
  b=$(basename "$f" .cnf)
  echo "cnf $n/$b sha256=$(sha256sum < "$f" | cut -c1-64)" > "$D/$b.cnfsha"
  echo "$f"
done | xargs -P "$PAR" -I{} bash -c 'f={}; ../t4_sat/solve_cert.sh "$f" "${f%.cnf}" '"$t"' && rm -f "$f"'
grep -H . "$D"/*.status | sed 's/lrat_sha256=.*//'
