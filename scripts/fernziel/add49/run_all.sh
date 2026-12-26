#!/usr/bin/env bash
# Reproducible runner for HELIUM-ADD49 (order 49 Lemma-DD additive search benchmark).
# Writes deterministic output.txt (no wall-clock timings) and separate laufzeit.txt.
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$DIR"

OUT="$DIR/output.txt"
TIME_LOG="$DIR/laufzeit.txt"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

CC="${CC:-gcc}"
CFLAGS=(-O3 -march=native -Wall -Wextra)

t0=$(date +%s.%N)
echo "# HELIUM-ADD49 timings" > "$TIME_LOG"
echo "start_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$TIME_LOG"

$CC "${CFLAGS[@]}" -o "$TMP/add49" "$DIR/add49.c"
$CC "${CFLAGS[@]}" -o "$TMP/coupled_test" "$DIR/coupled_test.c"

# Prepare inputs deterministically
C9="$DIR/../staerke5_additiv/c9.txt"
C25="$DIR/../staerke5_additiv/c25.txt"
S49="$DIR/../z49/spreads49.txt"

for cid in 83 7 11 41; do
  python3 "$DIR/mkpair49.py" 5 "$C25" "$cid" 25 0 > "$TMP/q25_${cid}.in"
done
for cid in 1 0; do
  python3 "$DIR/mkpair49.py" 3 "$C9" "$cid" 0 1 > "$TMP/q9_${cid}.in"
done

PLANES=("PG(2,49)" "Hall(49)" "N(2,7)" "Zassenhaus(49)")
TAGS=("pg49" "hall49" "n27" "zass49")
for i in 0 1 2 3; do
  python3 "$DIR/mkpair49.py" 7 "$S49" "${PLANES[$i]}" 0 49 > "$TMP/${TAGS[$i]}_0_49.in"
  python3 "$DIR/mkpair49.py" 7 "$S49" "${PLANES[$i]}" 0 1  > "$TMP/${TAGS[$i]}_0_1.in"
done

strip_timing() {
  sed -E 's/ elapsed=[0-9.]+( rate=[0-9.]+)?//g; /^elapsed=/d'
}

{
  echo "== A1: Order 25 validation against z2add.c (pair {25,0}, complete, instrumented) =="
  for cid in 83 7 11 41; do
    echo "-- q=25 class $cid --"
    ts=$(date +%s.%N)
    "$TMP/add49" < "$TMP/q25_${cid}.in" > "$TMP/a1_${cid}.raw"
    te=$(date +%s.%N)
    strip_timing < "$TMP/a1_${cid}.raw"
    awk -v k="A1_q25_${cid}" -v s="$ts" -v e="$te" 'BEGIN{printf "%s=%.3fs\n", k, e-s}' >> "$TIME_LOG"
  done

  echo "== A2: Order 25 per-C3 branch split (PG(2,25) vs Hall(25)) =="
  ts=$(date +%s.%N)
  python3 "$DIR/q25_branch_split.py" "$TMP/add49"
  te=$(date +%s.%N)
  awk -v k="A2_q25_branch_split" -v s="$ts" -v e="$te" 'BEGIN{printf "%s=%.3fs\n", k, e-s}' >> "$TIME_LOG"

  echo "== B: Order 49 PG(2,49) analytic and seeded positive control =="
  ts=$(date +%s.%N)
  python3 "$DIR/check_pg49_control.py" "$TMP/add49" | strip_timing
  te=$(date +%s.%N)
  awk -v k="B_pg49_positive_control" -v s="$ts" -v e="$te" 'BEGIN{printf "%s=%.3fs\n", k, e-s}' >> "$TIME_LOG"

  echo "== C: Order 49 Knuth tree-size diagnostics (10000 samples, seed=1; DIAGNOSTIC ONLY) =="
  ts=$(date +%s.%N)
  for i in 0 1 2 3; do
    for pair in 0_49 0_1; do
      echo "-- ${PLANES[$i]} pair $pair --"
      "$TMP/add49" --knuth 10000 1 < "$TMP/${TAGS[$i]}_${pair}.in" | strip_timing
    done
  done
  te=$(date +%s.%N)
  awk -v k="C_q49_knuth" -v s="$ts" -v e="$te" 'BEGIN{printf "%s=%.3fs\n", k, e-s}' >> "$TIME_LOG"
} > "$OUT"

# Section D1: Order 49 unseeded pair {0,49}, 10M nodes each, 4 planes in parallel
echo "== D1: Order 49 unseeded Lemma-DD search, pair {0,49}, node_limit=10000000 ==" >> "$OUT"
ts=$(date +%s.%N)
for i in 0 1 2 3; do
  tag="${TAGS[$i]}"
  (
    "$TMP/add49" --node-limit 10000000 < "$TMP/${tag}_0_49.in" > "$TMP/d1_${tag}.raw"
  ) &
done
wait
te=$(date +%s.%N)
awk -v k="D1_q49_0_49_10M_wall4" -v s="$ts" -v e="$te" 'BEGIN{printf "%s=%.3fs\n", k, e-s}' >> "$TIME_LOG"
for i in 0 1 2 3; do
  tag="${TAGS[$i]}"
  echo "-- ${PLANES[$i]} pair {0,49} limit=10000000 --" >> "$OUT"
  strip_timing < "$TMP/d1_${tag}.raw" >> "$OUT"
  grep -oE 'elapsed=[0-9.]+ rate=[0-9.]+' "$TMP/d1_${tag}.raw" | sed "s/^/D1_${tag}_/" >> "$TIME_LOG" || true
done

# Section D2: Order 49 unseeded pair {0,1}, 2M nodes each, 4 planes in parallel
echo "== D2: Order 49 unseeded Lemma-DD search, pair {0,1}, node_limit=2000000 ==" >> "$OUT"
ts=$(date +%s.%N)
for i in 0 1 2 3; do
  tag="${TAGS[$i]}"
  (
    "$TMP/add49" --node-limit 2000000 < "$TMP/${tag}_0_1.in" > "$TMP/d2_${tag}.raw"
  ) &
done
wait
te=$(date +%s.%N)
awk -v k="D2_q49_0_1_2M_wall4" -v s="$ts" -v e="$te" 'BEGIN{printf "%s=%.3fs\n", k, e-s}' >> "$TIME_LOG"
for i in 0 1 2 3; do
  tag="${TAGS[$i]}"
  echo "-- ${PLANES[$i]} pair {0,1} limit=2000000 --" >> "$OUT"
  strip_timing < "$TMP/d2_${tag}.raw" >> "$OUT"
  grep -oE 'elapsed=[0-9.]+ rate=[0-9.]+' "$TMP/d2_${tag}.raw" | sed "s/^/D2_${tag}_/" >> "$TIME_LOG" || true
done

# Section E: Order 49 F_7-scalar seed diagnostic (pair {0,49}, k=3,4,5 fixed to PG(2,49) parabola values)
{
  echo "== E: Order 49 F_7-scalar seed comparison (pair {0,49}, fix 3=1032 4=1032 5=2064, limit=1000000) =="
  ts=$(date +%s.%N)
  for i in 0 1 2 3; do
    echo "-- ${PLANES[$i]} fix 3=1032 4=1032 5=2064 --"
    "$TMP/add49" --fix 3=1032 --fix 4=1032 --fix 5=2064 --node-limit 1000000 < "$TMP/${TAGS[$i]}_0_49.in" 2>&1 | strip_timing
  done
  te=$(date +%s.%N)
  awk -v k="E_q49_scalar_seed" -v s="$ts" -v e="$te" 'BEGIN{printf "%s=%.3fs\n", k, e-s}' >> "$TIME_LOG"

  echo "== F: Task 3 — Coupled two-quotient test (coupled_test.c, Fable Lemma 2) =="
  ts=$(date +%s.%N)
  echo "-- q=9 PG(2,9) single --"
  "$TMP/coupled_test" --mode single < "$TMP/q9_1.in" | strip_timing
  echo "-- q=9 PG(2,9) coupled --"
  "$TMP/coupled_test" --mode coupled < "$TMP/q9_1.in" | strip_timing
  echo "-- q=9 Hall(9) single --"
  "$TMP/coupled_test" --mode single < "$TMP/q9_0.in" | strip_timing
  echo "-- q=9 Hall(9) coupled --"
  "$TMP/coupled_test" --mode coupled < "$TMP/q9_0.in" | strip_timing
  echo "-- q=25 PG(2,25) coupled limit=1000000 --"
  "$TMP/coupled_test" --mode coupled --node-limit 1000000 < "$TMP/q25_83.in" | strip_timing
  echo "-- q=25 Hall(25) coupled limit=1000000 --"
  "$TMP/coupled_test" --mode coupled --node-limit 1000000 < "$TMP/q25_7.in" | strip_timing
  echo "-- q=49 PG(2,49) coupled limit=500000 --"
  "$TMP/coupled_test" --mode coupled --node-limit 500000 < "$TMP/pg49_0_49.in" | strip_timing
  echo "-- q=49 Hall(49) coupled limit=500000 --"
  "$TMP/coupled_test" --mode coupled --node-limit 500000 < "$TMP/hall49_0_49.in" | strip_timing
  te=$(date +%s.%N)
  awk -v k="F_coupled_test" -v s="$ts" -v e="$te" 'BEGIN{printf "%s=%.3fs\n", k, e-s}' >> "$TIME_LOG"
} >> "$OUT"

t1=$(date +%s.%N)
awk -v k="total_wall" -v s="$t0" -v e="$t1" 'BEGIN{printf "%s=%.3fs\n", k, e-s}' >> "$TIME_LOG"
echo "end_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$TIME_LOG"
echo "Done. output.txt SHA-256:"
sha256sum "$OUT"
