"""Kalibrierung (Gate 0) der Kugel-CNF an den bekannten Arrays aus Nachtrag 174.

1. Kodierungstest: Der Totalisator liefert bei festen Eingaben durch Einheiten-
   propagation genau r_j = [Summe >= j], alle Klauseln erfuellt (vollstaendig fuer
   bis zu 7 Eingaben, K = 1..4).
2. Positivkontrollen: Fuer jede Zeile s eines Arrays (nach Wertverschiebung s = 0)
   wird die Kugel vom Radius 3 als Belegung fest eingesetzt.
   (a) Grundbedingungen (D), (E), (T) mit T = tatsaechliches max t_w der Kugel,
       (M) falls max m_F <= (q+1)/2: muss erfuellbar sein.
   (b) Jeder Wuerfel durch s, in dem s Streuner eines Grenzprofil-Wuerfels ist,
       nach Spaltenpermutation als Wuerfel {0,1,2}: muss erfuellbar sein.
4. Abschluss (Radius 4, --closure): Fuer jede Zeile der q = 3-Arrays wird die
   Kugel vom Radius 4 fest eingesetzt (T = tatsaechliches max t_w). Erwartung:
   erfuellbar genau dann, wenn jeder Wuerfel der Kugel lateinisch oder Grenzprofil
   ist (direkt gezaehlt); beim 33er fuer alle 33 Zeilen.
3. Negativkontrollen: ein Wuerfel durch s, in dem s nicht Streuner ist, muss mit
   derselben festen Belegung unerfuellbar sein (je Zeile der erste solche Wuerfel).
Loeser: CaDiCaL (TOOLS). Ausgabe deterministisch.
"""
import os
import random
import subprocess
import sys
import tempfile
from itertools import combinations, product

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import ball_cnf  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "../../.."))
TOOLS = os.environ.get("TOOLS", os.path.join(HERE, "tools"))
CADICAL = os.path.join(TOOLS, "cadical/build/cadical")
F = os.path.join(ROOT, "scripts/fernziel")
ARRAYS = [
    (3, "CA33", os.path.join(F, "kriterium_b_naben/modelle/CA_33_3_5_3_s1.txt")),
    (3, "CA35", os.path.join(F, "streifen_reparatur_dot/CA35.txt")),
    (3, "CA45+", os.path.join(F, "streifen_reparatur_dot/CA45-plus.txt")),
    (3, "CA45-", os.path.join(F, "streifen_reparatur_dot/CA45-minus.txt")),
    (5, "CA4250", os.path.join(ROOT, "results/phase7/CA_4250_5_7_5.txt")),
]


def up(clauses, fixed):
    """Einheitenpropagation; gibt Belegung oder None (Konflikt)."""
    val = dict(fixed)
    changed = True
    while changed:
        changed = False
        for c in clauses:
            unk = []
            sat = False
            for l in c:
                v = val.get(abs(l))
                if v is None:
                    unk.append(l)
                elif v == (l > 0):
                    sat = True
                    break
            if sat:
                continue
            if not unk:
                return None
            if len(unk) == 1:
                val[abs(unk[0])] = unk[0] > 0
                changed = True
    return val


def test_totalizer():
    n = 0
    for m in range(1, 8):
        for K in range(1, 5):
            f = ball_cnf.CNF()
            xs = [f.new() for _ in range(m)]
            r = f.totalizer(xs, K)
            assert len(r) == min(m, K)
            for bits in product((0, 1), repeat=m):
                val = up(f.cl, {x: bool(b) for x, b in zip(xs, bits)})
                assert val is not None
                assert all(any(val.get(abs(l)) == (l > 0) for l in c) for c in f.cl)
                for j, rv in enumerate(r, 1):
                    assert val[rv] == (sum(bits) >= j), (m, K, bits, j)
                n += 1
    return n


def solve_fixed(f, fixed_lits):
    with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as fh:
        fh.write(f"p cnf {f.nv} {len(f.cl) + len(fixed_lits)}\n")
        for c in f.cl:
            fh.write(" ".join(map(str, c)) + " 0\n")
        for l in fixed_lits:
            fh.write(f"{l} 0\n")
        name = fh.name
    r = subprocess.run([CADICAL, "-q", "-n", name], capture_output=True)
    os.remove(name)
    return {10: "SAT", 20: "UNSAT"}[r.returncode]


def load(path):
    return [tuple(int(x) for x in line.split()) for line in open(path) if line.strip()]


def kennzahlen(q, ball):
    n = q + 2
    S = set(ball)
    wt = lambda p: n - p.count(0)
    maxt = 0
    for w in ball_cnf.ball_points(q, n, 3):
        if w in S:
            continue
        t = 0
        for i in range(n):
            if wt(w) == 3 and w[i] == 0:
                continue
            if any(w[:i] + (v,) + w[i + 1:] in S for v in range(q) if v != w[i]):
                t += 1
        maxt = max(maxt, t)
    maxm = 0
    for i, j in combinations(range(n), 2):
        cnt = {}
        for p in S:
            key = tuple(p[c] for c in range(n) if c not in (i, j))
            if n - 2 - key.count(0) <= 1:
                cnt[key] = cnt.get(key, 0) + 1
        maxm = max(maxm, max(cnt.values()))
    return maxt, maxm


def streuner(q, S0, D):
    """s = 0 Streuner eines Grenzprofil-Wuerfels mit freien Richtungen D?"""
    n, h = q + 2, (q + 1) // 2
    R = [p for p in S0 if all(p[c] == 0 for c in range(n) if c not in D)]
    for c in D:
        cnt = [0] * q
        for p in R:
            cnt[p[c]] += 1
        if cnt[0] != 1 or sorted(cnt[1:]) != [1] * (q - 2) + [h]:
            return False
    return True


def kennzahlen_r(q, ball, R):
    n = q + 2
    S = set(ball)
    wt = lambda p: n - p.count(0)
    maxt = 0
    for w in ball_cnf.ball_points(q, n, R):
        if w in S:
            continue
        t = sum(1 for i in range(n) if not (wt(w) == R and w[i] == 0)
                and any(w[:i] + (v,) + w[i + 1:] in S for v in range(q) if v != w[i]))
        maxt = max(maxt, t)
    return maxt


def abschluss_direkt(q, S0, R):
    n, h = q + 2, (q + 1) // 2
    for D in combinations(range(n), 3):
        oth = [c for c in range(n) if c not in D]
        for r in product(range(q), repeat=n - 3):
            if n - 3 - r.count(0) > R - 3:
                continue
            rows = [p for p in S0 if all(p[c] == v for c, v in zip(oth, r))]
            prof = []
            for c in D:
                cnt = [0] * q
                for p in rows:
                    cnt[p[c]] += 1
                prof.append(sorted(cnt))
            lat = all(pr == [1] * q for pr in prof)
            lp = all(pr == [1] * (q - 1) + [h] for pr in prof)
            if not (lat or lp):
                return False
    return True


def abschluss(q, name, path):
    n = q + 2
    rows = load(path)
    erw_ok = 0
    sat = 0
    fails = []
    for s in rows:
        S0 = [tuple((p[c] - s[c]) % q for c in range(n)) for p in rows]
        ball = [p for p in S0 if n - p.count(0) <= 4]
        T = kennzahlen_r(q, ball, 4)
        f, var = ball_cnf.build(q, [], T=T, radius=4, closure=True)
        Sb = set(ball)
        res = solve_fixed(f, [var[p] if p in Sb else -var[p] for p in var])
        erw = abschluss_direkt(q, ball, 4)
        erw_ok += erw
        sat += res == "SAT"
        if (res == "SAT") != erw:
            fails.append(s)
    print(f"{name} Abschluss Radius 4: Zeilen {len(rows)} | direkt lateinisch/Grenzprofil {erw_ok} | "
          f"CNF erfuellbar {sat} | Abweichungen {fails}")


def main():
    print(f"Totalisator: {test_totalizer()} Belegungen geprueft, alle korrekt")
    for q, name, path in ARRAYS:
        n, h = q + 2, (q + 1) // 2
        rows = load(path)
        zeilen = rows if q == 3 else rows[:: max(1, len(rows) // 25)][:25]
        pos_a = pos_b = neg = 0
        fails = []
        Tvals, Mvals = set(), set()
        for s in zeilen:
            S0 = [tuple((p[c] - s[c]) % q for c in range(n)) for p in rows]
            ball = [p for p in S0 if n - p.count(0) <= 3]
            T, M = kennzahlen(q, ball)
            Tvals.add(T)
            Mvals.add(M)
            mb = M <= h
            f, var = ball_cnf.build(q, [], T=T, mbound=mb)
            Sb = set(ball)
            fixed = [var[p] if p in Sb else -var[p] for p in var]
            if solve_fixed(f, fixed) == "SAT":
                pos_a += 1
            else:
                fails.append(("a", s))
            neg_done = False
            for D in combinations(range(n), 3):
                perm = list(D) + [c for c in range(n) if c not in D]  # neue Spalte i = alte perm[i]
                Sp = [tuple(p[perm[i]] for i in range(n)) for p in ball]
                Spset = set(Sp)
                ist = streuner(q, Sp, (0, 1, 2))
                if not ist and neg_done:
                    continue
                f, var = ball_cnf.build(q, [(0, 1, 2)], T=T, mbound=mb)
                fixed = [var[p] if p in Spset else -var[p] for p in var]
                res = solve_fixed(f, fixed)
                if ist:
                    if res == "SAT":
                        pos_b += 1
                    else:
                        fails.append(("b", s, D))
                else:
                    neg_done = True
                    if res == "UNSAT":
                        neg += 1
                    else:
                        fails.append(("neg", s, D))
        print(f"{name} (q={q}): Zeilen {len(zeilen)}, T der Kugeln {sorted(Tvals)}, max m_F {sorted(Mvals)} | "
              f"Grundbedingungen erfuellbar {pos_a}/{len(zeilen)} | Streuner-Wuerfel erfuellbar {pos_b} | "
              f"Negativkontrollen unerfuellbar {neg} | Fehler {fails}")
    for q, name, path in ARRAYS:
        if q == 3:
            abschluss(q, name, path)


if __name__ == "__main__":
    main()
