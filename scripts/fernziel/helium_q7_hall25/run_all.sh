#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$DIR/../../.." && pwd)"
TMPDIR_WORK="$(mktemp -d)"
trap 'rm -rf "$TMPDIR_WORK"' EXIT

echo "=== Helium q=7 & Hall(25) Reproduktion ==="
echo "Datum: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "Commit: $(git -C "$REPO_ROOT" rev-parse --short HEAD)"
echo "Verifiers-Check:"
(cd "$REPO_ROOT" && sha256sum -c verifiers/SHA256SUMS)

echo ""
echo "=== Kompilieren ==="
gcc -O3 -Wall -Wextra "$DIR/check_q7.c" -o "$TMPDIR_WORK/check_q7"
gcc -O3 -Wall -Wextra "$DIR/search_q7.c" -lm -o "$TMPDIR_WORK/search_q7"
gcc -O3 -Wall -Wextra "$DIR/search_q7_fixed.c" -lm -o "$TMPDIR_WORK/search_q7_fixed"
gcc -O3 -Wall -Wextra "$DIR/search_q7_minc.c" -lm -o "$TMPDIR_WORK/search_q7_minc"
gcc -O3 -Wall -Wextra "$DIR/construct_shball_q7.c" -lm -o "$TMPDIR_WORK/construct_shball_q7"
gcc -O3 -Wall -Wextra "$DIR/search_hall25.c" -o "$TMPDIR_WORK/search_hall25"
gcc -O3 -Wall -Wextra "$DIR/search_hall25_ib.c" -o "$TMPDIR_WORK/search_hall25_ib"
gcc -O3 -Wall -Wextra "$DIR/sa_hall25_ib.c" -lm -o "$TMPDIR_WORK/sa_hall25_ib"
echo "Alle 8 C-Programme ohne Warnungen kompiliert."

echo ""
echo "=== Teil 1: Verifikation aller 30 q=7-Zeugen (C check_q7 + unabhaengiges Python Blossom) ==="
python3 "$DIR/verify_all_q7.py" "$DIR/witnesses" "$TMPDIR_WORK/check_q7"

if [[ "${RUN_SEARCH:-0}" == "1" ]]; then
  echo ""
  echo "=== Teil 1 (optional): Neu-Ausfuehrung der q=7-Konstruktionen und SA-Laeufe ==="
  mkdir -p "$TMPDIR_WORK/q7_cf" "$TMPDIR_WORK/q7_sh" "$TMPDIR_WORK/q7_sw"
  python3 "$DIR/construct_q7.py" "$TMPDIR_WORK/q7_cf"
  "$TMPDIR_WORK/construct_shball_q7" "$TMPDIR_WORK/q7_sh" 400
  "$TMPDIR_WORK/search_q7_minc" plane  4 16 60 20261 "$TMPDIR_WORK/q7_sw" &
  "$TMPDIR_WORK/search_q7_minc" box2   4 18 60 20262 "$TMPDIR_WORK/q7_sw" &
  "$TMPDIR_WORK/search_q7_minc" 2slice 4 18 60 20263 "$TMPDIR_WORK/q7_sw" &
  "$TMPDIR_WORK/search_q7_minc" free   4 20 60 20264 "$TMPDIR_WORK/q7_sw" &
  wait
fi

echo ""
echo "=== Teil 2: Hall(25) Symmetriereduktion, Verifikation & Positivkontrollen ==="
python3 "$DIR/prep_hall25.py" "$TMPDIR_WORK/hall25_data.txt"
python3 "$DIR/verify_hall25_symmetry.py" "$TMPDIR_WORK/hall25_data.txt"

python3 - "$DIR" "$TMPDIR_WORK" << 'PY'
import os, subprocess, sys
script_dir, work = sys.argv[1], sys.argv[2]
sys.path.insert(0, script_dir)
from prep_hall25 import build_hall25

F, fr, Fq, non_Fq, theta, lines, J, pt_inh, pt_der = build_hall25()
Q = 25; m0 = non_Fq[0]; m0q = fr[m0]; U_pt = pt_inh[m0q]
nsqs = [c for c in range(1, Q) if c not in F.sq]
inv_diff = F.inv[F.sub[m0][m0q]]
la_set, lb_set = set(lines[0]), set(lines[1])

header = []
with open(os.path.join(work, "hall25_data.txt")) as f:
    for line in f:
        header.append(line)
        if line.startswith("24 ") and len(line.split()) == 25:
            break

# Positivkontrolle IIb: 10 vererbte Kegelschnitt-Boegen (5 Typ a, 5 Typ b)
triples_iib, exp_iib = [], []
for typ, t0 in (("a", 1), ("b", 0)):
    for idx in range(5):
        s0, c = idx * 3, nsqs[idx * 2]
        oval_aff = []
        for w in range(1, Q):
            rhs = F.sub[F.sub[F.mul[c][F.inv[w]]][w]][F.sub[t0][s0]]
            x = F.mul[rhs][inv_diff]; y = F.add[F.add[F.mul[m0][x]][t0]][w]
            oval_aff.append(x + Q * y)
        ext = [p for p in oval_aff if p in (la_set if typ == "a" else lb_set)][0]
        arc = sorted(p for p in oval_aff if p != ext)
        triples_iib.append((arc[0], arc[5], arc[11])); exp_iib.append(set(arc))
pc_iib = os.path.join(work, "pc_iib.txt")
sol_iib = os.path.join(work, "pc_iib_sol.txt")
with open(pc_iib, "w") as f:
    f.writelines(header)
    f.write(f"1\nIIb {U_pt} 1 pos10 1 {len(triples_iib)} {len(triples_iib)}\n")
    for p1, p2, p3 in triples_iib:
        f.write(f"{p1} {p2} {p3} 1\n")
out = subprocess.check_output([os.path.join(work, "search_hall25"), pc_iib, "0", sol_iib, "0", "1", "0", "0"], text=True)
print(out.strip())
found = [set(int(x) for x in l.split()[6:]) for l in open(sol_iib)]
assert len(found) == 10 and all(e in found for e in exp_iib)
print("POSCTRL IIb: 10/10 vererbte Kegelschnitt-Boegen wiedergefunden.")

# Positivkontrolle Ib: 5 vererbte Kegelschnitt-24-Boegen
triples_ib, exp_ib = [], []
for idx in range(5):
    s0, c = idx * 4, nsqs[idx * 2]
    oval_aff = []
    for w in range(1, Q):
        rhs = F.sub[F.sub[F.mul[c][F.inv[w]]][w]][F.sub[0][s0]]
        x = F.mul[rhs][inv_diff]; y = F.add[F.mul[m0][x]][w]
        oval_aff.append(x + Q * y)
    assert all(p not in la_set for p in oval_aff) and len(oval_aff) == 24
    triples_ib.append((oval_aff[0], oval_aff[6], oval_aff[12])); exp_ib.append(set(oval_aff))
pc_ib = os.path.join(work, "pc_ib.txt")
sol_ib = os.path.join(work, "pc_ib_sol.txt")
with open(pc_ib, "w") as f:
    f.writelines(header)
    f.write(f"1\nIb -1 1 pos5 1 {len(triples_ib)} {len(triples_ib)}\n")
    for p1, p2, p3 in triples_ib:
        f.write(f"{p1} {p2} {p3} 1\n")
out = subprocess.check_output([os.path.join(work, "search_hall25"), pc_ib, "0", sol_ib, "0", "1", "0", "0"], text=True)
print(out.strip())
found = [set(int(x) for x in l.split()[6:]) for l in open(sol_ib)]
assert len(found) == 5 and all(e in found for e in exp_ib)
print("POSCTRL Ib: 5/5 vererbte Kegelschnitt-24-Boegen wiedergefunden.")
PY

if [[ "${FULL_HALL25:-0}" == "1" ]]; then
  echo ""
  echo "=== Teil 2 (vollstaendig): Alle 15 Tasks IIb (8530 Reps) + Task 15 Ib (41 Reps) ==="
  mkdir -p "$TMPDIR_WORK/h25"
  for s in 0 1 2 3; do
    "$TMPDIR_WORK/search_hall25" "$TMPDIR_WORK/hall25_data.txt" 10 "$TMPDIR_WORK/h25/sol_t10_s$s.txt" "$s" 4 0 0 > "$TMPDIR_WORK/h25/log_t10_s$s.txt" &
  done
  wait
  for s in 0 1 2 3; do
    "$TMPDIR_WORK/search_hall25" "$TMPDIR_WORK/hall25_data.txt" 15 "$TMPDIR_WORK/h25/sol_t15_s$s.txt" "$s" 4 0 0 > "$TMPDIR_WORK/h25/log_t15_s$s.txt" &
  done
  wait
  for t in 0 1 2 3; do "$TMPDIR_WORK/search_hall25" "$TMPDIR_WORK/hall25_data.txt" "$t" "$TMPDIR_WORK/h25/sol_t$t.txt" 0 1 0 0 > "$TMPDIR_WORK/h25/log_t$t.txt"; done &
  for t in 4 5 6 7; do "$TMPDIR_WORK/search_hall25" "$TMPDIR_WORK/hall25_data.txt" "$t" "$TMPDIR_WORK/h25/sol_t$t.txt" 0 1 0 0 > "$TMPDIR_WORK/h25/log_t$t.txt"; done &
  for t in 8 9 11; do "$TMPDIR_WORK/search_hall25" "$TMPDIR_WORK/hall25_data.txt" "$t" "$TMPDIR_WORK/h25/sol_t$t.txt" 0 1 0 0 > "$TMPDIR_WORK/h25/log_t$t.txt"; done &
  for t in 12 13 14; do "$TMPDIR_WORK/search_hall25" "$TMPDIR_WORK/hall25_data.txt" "$t" "$TMPDIR_WORK/h25/sol_t$t.txt" 0 1 0 0 > "$TMPDIR_WORK/h25/log_t$t.txt"; done &
  wait
  cat "$TMPDIR_WORK/h25"/log_*.txt
  python3 "$DIR/verify_hall25_symmetry.py" "$TMPDIR_WORK/hall25_data.txt" "$TMPDIR_WORK/h25"/sol_*.txt
else
  echo ""
  echo "=== Teil 2 (Schnellpruefung): IIb u=642 (alle 400 Reps) + Ib (alle 41 Reps) ==="
  mkdir -p "$TMPDIR_WORK/h25"
  for s in 0 1 2 3; do
    "$TMPDIR_WORK/search_hall25" "$TMPDIR_WORK/hall25_data.txt" 10 "$TMPDIR_WORK/h25/sol_t10_s$s.txt" "$s" 4 0 0 > "$TMPDIR_WORK/h25/log_t10_s$s.txt" &
  done
  wait
  for s in 0 1 2 3; do
    "$TMPDIR_WORK/search_hall25" "$TMPDIR_WORK/hall25_data.txt" 15 "$TMPDIR_WORK/h25/sol_t15_s$s.txt" "$s" 4 0 0 > "$TMPDIR_WORK/h25/log_t15_s$s.txt" &
  done
  wait
  cat "$TMPDIR_WORK/h25"/log_*.txt
  python3 "$DIR/verify_hall25_symmetry.py" "$TMPDIR_WORK/hall25_data.txt" "$TMPDIR_WORK/h25"/sol_*.txt
  echo "(Fuer alle 15 IIb-Tasks inkl. u != 642: FULL_HALL25=1 ./scripts/fernziel/helium_q7_hall25/run_all.sh)"
fi

echo ""
echo "=== FERTIG OK ==="
