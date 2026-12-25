#!/usr/bin/env bash
# Reproduzierbares Gesamtskript für das Rechenpaket Helium (W / (S) / (St)).
# Außerhalb der Stufen, ungeprüft, kein Status.
#
# Abhängigkeiten:
#   - gcc (mit pthread, -O3 -march=native)
#   - python3 (>= 3.10) mit python-sat (CaDiCaL 1.9.5, with_proof=True) und numpy
#   - gzip, sha256sum
#
# Umgebungsvariablen (optional):
#   HELIUM_729=1 - führt zusätzlich die 5 kommutativen Halbkörper der Ordnung q = 729 aus (~20–30 min auf 4 Kernen)
#   Q27_FULL=1   - erzeugt und prüft zusätzlich alle 16 DRAT-Zertifikate für (S) bei q = 27 (~15–20 min)
#   INDEP_Q25=1  - führt zusätzlich die unabhängige q = 25 SAT-Gegenkodierung aus (~10 min)
#   WORKDIR=/tmp/helium_work - Arbeitsverzeichnis für Binaries, Tabellen und DRAT-Dateien
#
# Laufzeiten (Standardlauf ohne HELIUM_729/Q27_FULL/INDEP_Q25, 4 vCPU Intel Xeon @ 2.00 GHz):
#   Kompilieren:              ~2 s
#   Teil 1 (schnelle Tafeln): ~25 s   (mit HELIUM_729=1: +~23 min Wandzeit für 5 x q=729)
#   Teil 2 (q <= 13 + q = 25): ~90 s  (mit Q27_FULL=1: +~20 min inkl. drat_check)
#   Teil 3 (q=4, c=2, M>=7):  ~200 s  (inkl. DRAT-Export, drat_check, indep xor_even)

set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
WORK="${WORKDIR:-/tmp/helium_work}"
mkdir -p "$WORK" "$WORK/tables" "$WORK/drat_q5_q13" "$WORK/drat_q25" "$WORK/drat_q27" "$WORK/drat_part3"

echo "=== [0] Kompilieren ==="
gcc -O3 -march=native -o "$WORK/wsuche" "$ROOT/scripts/fernziel/staerke5_s/wsuche.c" -lpthread
gcc -O3 -march=native -Wall -o "$WORK/wsuche_fast" "$HERE/wsuche_fast.c" -lpthread
gcc -O3 -march=native -Wall -o "$WORK/gen_tables" "$HERE/gen_tables.c"
gcc -O3 -march=native -Wall -o "$WORK/drat_check" "$HERE/drat_check.c"

echo "=== [1] Teil 1: Planaritäts-/Nuklei-Prüfung ==="
python3 "$HERE/check_semifields.py"

echo "=== [1b] Teil 1: Tabellen & Satz W (schnelle Tafeln <= 6859) ==="
run_w() {
  local slug="$1" p="$2" n="$3"
  shift 3
  "$WORK/gen_tables" "$@" "$WORK/tables/${slug}.txt"
  "$WORK/wsuche" tafel "$p" "$n" "$WORK/tables/${slug}.txt" 4
}

for p in 3 5 7 11 13 17 19; do
  run_w "zkw_${p}_1_2" "$p" 3 zkw "$p" 1 2
done
run_w bb_5_1_2   5 4 bb   5 1 2
run_w bhb_3_2_1  3 4 bhb  3 2 1 1
run_w bhb_5_2_1  5 4 bhb  5 2 1 1
run_w bhb_7_2_1  7 4 bhb  7 2 1 1
run_w cmdy_3_3_p 3 3 cmdy 3 1
run_w cmdy_3_5_p 3 5 cmdy 5 1
run_w cmdy_3_5_m 3 5 cmdy 5 -1
run_w acw_3_5    3 5 acw
run_w wz14_3_5   3 5 wz14

if [[ "${HELIUM_729:-0}" == "1" ]]; then
  echo "=== [1c] Teil 1 (HELIUM_729=1): 5 x q = 729 mit wsuche_fast (KFILTER=24) ==="
  "$WORK/gen_tables" bhb   3 3 2 1 "$WORK/tables/bhb_3_3_2.txt"
  "$WORK/gen_tables" lmptb 3 1 3   "$WORK/tables/lmptb_3_1_3.txt"
  "$WORK/gen_tables" zkw   3 2 4   "$WORK/tables/zkw_3_2_4.txt"
  "$WORK/gen_tables" zp    3 3 1 0 "$WORK/tables/zp_3_6_s0.txt"
  "$WORK/gen_tables" zp    3 3 1 1 "$WORK/tables/zp_3_6_s1.txt"
  for slug in bhb_3_3_2 lmptb_3_1_3 zkw_3_2_4 zp_3_6_s0 zp_3_6_s1; do
    echo "--- wsuche_fast $slug ---"
    KFILTER=24 "$WORK/wsuche_fast" 3 6 "$WORK/tables/${slug}.txt" 4
  done
fi

echo "=== [2a] Teil 2: (S) für q = 5, 7, 9, 11, 13 (mit DRAT + drat_check) ==="
python3 "$HERE/sat_s_sym.py" 5  1 lam=2        "$WORK/drat_q5_q13/q5_lam2.drat"
python3 "$HERE/sat_s_sym.py" 7  1 lam=2        "$WORK/drat_q5_q13/q7_lam2.drat"
python3 "$HERE/sat_s_sym.py" 7  1 lam=3        "$WORK/drat_q5_q13/q7_lam3.drat"
python3 "$HERE/sat_s_sym.py" 3  2 unabh:indep  "$WORK/drat_q5_q13/q9_unabh_indep.drat"
for l in 2 3 5 7; do
  python3 "$HERE/sat_s_sym.py" 11 1 "lam=$l" "$WORK/drat_q5_q13/q11_lam${l}.drat"
done
for l in 2 3 4 5 6; do
  python3 "$HERE/sat_s_sym.py" 13 1 "lam=$l" "$WORK/drat_q5_q13/q13_lam${l}.drat"
done
for f in "$WORK/drat_q5_q13"/*.drat; do
  "$WORK/drat_check" "${f%.drat}.cnf" "$f"
done

echo "=== [2b] Teil 2: (S) für q = 25 (3-Geraden-Theorem, 6 Fälle, DRAT + drat_check) ==="
python3 "$HERE/sat_s_q25_3line.py" kontrolle
python3 "$HERE/sat_s_q25_3line.py" all "$WORK/drat_q25"
for f in "$WORK/drat_q25"/*.drat; do
  "$WORK/drat_check" "${f%.drat}.cnf" "$f"
done

if [[ "${INDEP_Q25:-0}" == "1" ]]; then
  echo "=== [2b-indep] Unabhängige q = 25 SAT-Gegenkodierung ==="
  python3 - "$HERE" <<'PYEOF'
import sys, time
sys.path.insert(0, sys.argv[1])
from sat_s_q25_3line import line_nz, num, ADD, SUB, REPS, q
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
for case, t, v12 in [
    ('indep:1', 1, 5), ('indep:2', 2, 5), ('indep:3', 3, 5), ('indep:4', 4, 5),
    ('dep:3', 1, 3), ('dep:4', 1, 4),
]:
    Ilist = sorted(line_nz(1) | line_nz(5) | line_nz(num([1, t])))
    pool = IDPool()
    F = lambda x, v: pool.id(('F', x, v))
    P = lambda d, x, w: pool.id(('P', d, x, w))
    cls = [[F(0, 0)], [F(1, 1)], [F(5, 1)], [F(6, v12)]]
    for x in range(1, q):
        cls.extend(CardEnc.equals([F(x, v) for v in Ilist], 1, vpool=pool, encoding=EncType.seqcounter).clauses)
    for v in Ilist:
        cls.extend(CardEnc.atmost([F(x, v) for x in range(1, q)], 2, vpool=pool, encoding=EncType.seqcounter).clauses)
    for d in REPS:
        for x in range(q):
            xd = ADD[x][d]
            va = [0] if x == 0 else Ilist
            vb = [0] if xd == 0 else Ilist
            for a in va:
                for b in vb:
                    cls.append([-F(x, a), -F(xd, b), P(d, x, SUB[b][a])])
        for w in range(q):
            cls.extend(CardEnc.atmost([P(d, x, w) for x in range(q)], 1, vpool=pool, encoding=EncType.seqcounter).clauses)
    t0 = time.time()
    with Solver(name='cadical195', bootstrap_with=cls) as s:
        r = s.solve()
        print(f"[INDEP q=25] {case}: {r} [{time.time()-t0:.2f}s]", flush=True)
        assert r is False
PYEOF
fi

if [[ "${Q27_FULL:-0}" == "1" ]]; then
  echo "=== [2c] Teil 2 (Q27_FULL=1): (S) für q = 27 (4 Orbits x 4 Unterfälle, DRAT + drat_check) ==="
  for o in 0 1 2 3; do
    for sub in y3 yin=2,0 yin=1,2 yin=2,2; do
      python3 "$HERE/sat_s_q27_img.py" "$o" "$sub" "$WORK/drat_q27"
    done
  done
  for f in "$WORK/drat_q27"/*.drat; do
    "$WORK/drat_check" "${f%.drat}.cnf" "$f"
  done
fi

echo "=== [3] Teil 3: Lemma Z (St), q = 4, c = 2, M >= 7? ==="
python3 "$HERE/schicht_q4_c2_m7.py" check_m6
python3 "$HERE/schicht_q4_c2_m7.py" --no-extra-sym all 7 "$WORK/drat_part3"
for f in "$WORK/drat_part3"/*.drat; do
  "$WORK/drat_check" "${f%.drat}.cnf" "$f"
done
python3 "$HERE/schicht_q4_c2_m7_indep.py" A1 A2 B1 B2

echo "=== FERTIG ==="
