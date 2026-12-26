#!/bin/sh
# Reproduces all computations of docs/fernziel/HELIUM_Z49.md (order 49 test of conjecture (Z)/(Z_2)).
# Strictly deterministic output.txt (wall-clock timings written separately to laufzeit.txt).
# Takes about 3-4 minutes on 4 cores.
set -e
cd "$(dirname "$0")"

TSTART=$(python3 -c "import time; print(time.monotonic())")

gcc -O3 -w -o analyze_spreads analyze_spreads.c
gcc -O3 -w -o pair_sym pair_sym.c
gcc -O3 -pthread -Wall -Wextra -Werror -o arcs49_fast arcs49_fast.c
gcc -O3 -w -o sym_arcs49 sym_arcs49.c

rm -rf tmp_z49
mkdir -p tmp_z49

# 1. Construct and verify spreads (writes spreads49.txt deterministically)
python3 build_spreads.py > spreads49.txt 2> tmp_z49/build.err

# 2. Split into single-plane files in fixed order 0..9
for i in 0 1 2 3 4 5 6 7 8 9; do
    grep "^$i " spreads49.txt > "tmp_z49/plane_$i.txt"
done

{
echo "== 1. Spread construction note =="
cat tmp_z49/build.err

echo "== 2. Independent spread, Lemma WS, Andre equivalence, and PG(2,49) conic witness verification =="
python3 verify_spreads_and_pg_conics.py spreads49.txt

echo "== 3. Linear stabilizers in GL(4,7) and pair orbits (analyze_spreads) =="
./analyze_spreads < spreads49.txt

echo "== 4. Exact pair stabilizers and L3-orbit symmetry breaking (pair_sym) =="
./pair_sym < spreads49.txt > pair_sym49.txt
grep -E '^(PLANE|PLANE_TOTAL)' pair_sym49.txt

echo "== 5. Solver self-tests on q=9 and q=25 (deterministic, --threads 1) =="
grep '^1 ' ../staerke5_additiv/c9.txt | ./arcs49_fast 3 0 1 --threads 1 | sed 's/ elapsed=.*//'
grep '^0 ' ../staerke5_additiv/c9.txt | ./arcs49_fast 3 0 1 --threads 1 | sed 's/ elapsed=.*//'
grep '^83 ' ../staerke5_additiv/c25.txt | ./arcs49_fast 5 0 1 --threads 1 | sed 's/ elapsed=.*//'
grep '^7 ' ../staerke5_additiv/c25.txt | ./arcs49_fast 5 0 1 --threads 1 | sed 's/ elapsed=.*//'

echo "== 6. Knuth tree-size diagnostics on all 10 planes (50000 trials, seed=1) =="
for i in 0 1 2 3 4 5 6 7 8 9; do
    if [ "$i" -eq 0 ]; then
        ./arcs49_fast 7 0 49 --c1 7 --c2 1 --c3 2 --l3 7 --knuth 50000 --seed 1 < "tmp_z49/plane_$i.txt"
    else
        ./arcs49_fast 7 0 49 --knuth 50000 --seed 1 < "tmp_z49/plane_$i.txt"
    fi
done

echo "== 7. Deterministic bounded full-search prefix (50,000,000 nodes per plane, --threads 1, OPEN) =="
# Use first pair orbit representative from pair_sym49.txt with its optimal triple and first L3 rep.
python3 - <<'PYEOF'
import re
with open("pair_sym49.txt") as f:
    sym_lines = [l.strip() for l in f if l.startswith("PAIR_SYM ")]
seen = set()
cmds = []
for i in range(10):
    if i == 0:
        cmds.append((i, 0, 49, 7, 1, 2, 7))
        continue
    for l in sym_lines:
        m = re.match(rf"^PAIR_SYM {i} (\d+) (\d+) .*triple=\((\d+),(\d+),(\d+)\).*list=(\d+):", l)
        if m:
            cmds.append((i, *map(int, m.groups())))
            break
with open("tmp_z49/jobs.txt", "w") as out:
    for row in cmds:
        out.write(" ".join(map(str, row)) + "\n")
PYEOF
xargs -P 4 -L 1 sh -c '
    ./arcs49_fast 7 "$2" "$3" --c1 "$4" --c2 "$5" --c3 "$6" --l3 "$7" --threads 1 --node-limit 50000000 < "tmp_z49/plane_$1.txt" > "tmp_z49/dfs_$1.raw"
' _ < tmp_z49/jobs.txt
for i in 0 1 2 3 4 5 6 7 8 9; do
    sed 's/ elapsed=.*//' "tmp_z49/dfs_$i.raw"
done

echo "== 8. Exact symmetric-sector search (g-invariant arcs, d >= 3, limit 500,000 nodes per <g>) =="
printf "0\n1\n2\n3\n4\n5\n6\n7\n8\n9\n" | xargs -P 4 -I{} sh -c '
    ./sym_arcs49 3 500000 < "tmp_z49/plane_{}.txt" > "tmp_z49/sym_{}.raw"
'
for i in 0 1 2 3 4 5 6 7 8 9; do
    grep -E '^(SYM_PAIR|SYM_PLANE)' "tmp_z49/sym_$i.raw"
done
echo "== 8b. PG(2,49) symmetric hits summary by subgroup order =="
grep '^SYM_HIT ' tmp_z49/sym_0.raw | awk '{print $4}' | LC_ALL=C sort | uniq -c | awk '{print "  " $2 ": " $1 " hit_subgroups"}'
} > output.txt 2>&1

# Write non-deterministic timing info separately into laufzeit.txt
TEND=$(python3 -c "import time; print(time.monotonic())")
{
echo "run_all.sh wall-clock timings (non-deterministic; excluded from output.txt)"
for i in 0 1 2 3 4 5 6 7 8 9; do
    grep '^SUMMARY ' "tmp_z49/dfs_$i.raw"
done
python3 -c "print(f'total_wall_clock={float($TEND)-float($TSTART):.3f}s')"
} > laufzeit.txt

# Save exact orbits49.txt (deterministic)
./analyze_spreads < spreads49.txt > orbits49.txt

rm -rf tmp_z49 analyze_spreads pair_sym arcs49_fast sym_arcs49
echo "done"
