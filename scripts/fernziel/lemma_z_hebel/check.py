#!/usr/bin/env python3
"""Pruefrechnung zu docs/fernziel/claude/R3_TQ_LEMMA_Z_HEBEL_FABLE.md.

Teil 1  Satz A1 (Faltung) an echten Arrays: fuer jedes Spaltenpaar {i,j} und jede
        Bijektion phi wird |S ∩ tau(S)| gezaehlt und gegen |S ∩ Delta| + 2d und
        gegen B/q + 3d geprueft.
Teil 2  Korollar A2/A3: exaktes Minimum tauschinvarianter Arrays (CP-SAT) fuer
        (q,n) = (2,4) und (3,5); dazu zwei disjunkte Tausche bei (3,5) als Messwert.
Teil 3  Lemma B1/B2 (Bias) im Huellenmodell L = {sum x = 0} in Z_q^(q+1):
        q = 3 exakt ueber alle blockierenden Mengen mit hoechstens 13 Punkten,
        q = 5 an gierig erzeugten blockierenden Mengen.

Aufruf ab Repo-Wurzel:  python3 scripts/fernziel/lemma_z_hebel/check.py
Seeds fest; Ausgabe deterministisch bis auf die CP-SAT-Laufzeiten (nicht gedruckt).
"""
import itertools
import random
import sys
from collections import Counter

import numpy as np

ARRAYS = [
    (3, "scripts/fernziel/kriterium_b_naben/modelle/CA_33_3_5_3_s1.txt"),
    (4, "scripts/fernziel/nachopt464/out/CA_328_4_6_4_start_c0.txt"),
    (4, "scripts/fernziel/konstruktiv464/out/best_fam2_d2n0_B85_340.txt"),
    (5, "results/phase7/CA_4250_5_7_5.txt"),
]


def load(path):
    with open(path) as fh:
        return [tuple(int(t) for t in line.split()) for line in fh if line.strip()]


def flat_counts(rows, n, i, j):
    return Counter(tuple(v for k, v in enumerate(r) if k != i and k != j) for r in rows)


def teil1():
    print("== Teil 1: Satz A1 an echten Arrays ==")
    ok_all = True
    for q, path in ARRAYS:
        rows = load(path)
        S = set(rows)
        n = len(rows[0])
        B = q ** (n - 2)
        d = len(S) - B
        assert len(S) == len(rows), "doppelte Zeilen"
        worst = (-1, None)
        worst_slack = None
        for i, j in itertools.combinations(range(n), 2):
            cnt = flat_counts(rows, n, i, j)
            assert len(cnt) == B, "kein Covering Array"
            heavy = sum(m for m in cnt.values() if m >= 2)  # Punkte in Flaechen mit m >= 2
            assert heavy <= 2 * d
            for phi in itertools.permutations(range(q)):
                inv = [0] * q
                for a, b in enumerate(phi):
                    inv[b] = a
                fix = 0
                both = 0
                for r in rows:
                    if r[j] == phi[r[i]]:
                        fix += 1
                        both += 1
                    else:
                        t = list(r)
                        t[i], t[j] = inv[r[j]], phi[r[i]]
                        if tuple(t) in S:
                            both += 1
                # Beweisschritte: |I \ Delta| <= heavy, |S ∩ Delta| <= B/q + d
                if not (both - fix <= heavy and fix <= B // q + d and both <= B // q + 3 * d):
                    ok_all = False
                if both > worst[0]:
                    worst = (both, (i, j, phi, fix))
                slack = fix + heavy - both
                if worst_slack is None or slack < worst_slack:
                    worst_slack = slack
        both, (i, j, phi, fix) = worst
        print(f"q={q} n={n} N={len(S)} d={d}  max|S∩tau S|={both} (davon auf Delta {fix};"
              f" Spalten {i},{j}; phi={phi})  Schranke B/q+3d={B // q + 3 * d}"
              f"  Anteil max/N={both / len(S):.4f}  min Schlupf zu |S∩Delta|+heavy: {worst_slack}")
    print("Teil 1:", "OK" if ok_all else "FEHLER")
    return ok_all


def min_invariant(q, n, swaps, limit=600.0):
    """Minimum einer Menge, die jede 2-Flaeche trifft und unter den Spaltentauschen
    (phi = id) invariant ist. swaps: Liste disjunkter Paare."""
    from ortools.sat.python import cp_model

    words = list(itertools.product(range(q), repeat=n))

    def g(w):
        t = list(w)
        for i, j in swaps:
            t[i], t[j] = w[j], w[i]
        return tuple(t)

    rep = {}
    for w in words:
        rep[w] = min(w, g(w))
    model = cp_model.CpModel()
    var = {w: model.NewBoolVar("x") for w in set(rep.values())}
    weight = Counter(rep.values())
    for i, j in itertools.combinations(range(n), 2):
        rest = [k for k in range(n) if k not in (i, j)]
        for z in itertools.product(range(q), repeat=n - 2):
            lits = set()
            for a in range(q):
                for b in range(q):
                    w = [0] * n
                    for k, v in zip(rest, z):
                        w[k] = v
                    w[i], w[j] = a, b
                    lits.add(var[rep[tuple(w)]])
            model.AddBoolOr(list(lits))
    model.Minimize(sum(weight[w] * var[w] for w in var))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = limit
    solver.parameters.num_workers = 8
    solver.parameters.random_seed = 1
    status = solver.Solve(model)
    name = solver.StatusName(status)
    return name, int(round(solver.ObjectiveValue())), int(round(solver.BestObjectiveBound()))


def teil2():
    print("== Teil 2: tauschinvariante Arrays, exaktes Minimum (CP-SAT) ==")
    ok = True
    for q, n, swaps in [(2, 4, [(0, 1)]), (3, 5, [(0, 1)]), (3, 5, [(0, 1), (2, 3)])]:
        B = q ** (n - 2)
        m = len(swaps)
        name, val, bound = min_invariant(q, n, swaps)
        if n >= 2 * m + 2:
            num = (q - 1) * B
            den = 2 * q ** m
            lemma = B + -(-num // den)  # aufgerundet
            txt = f"Schranke Korollar A3: N >= {lemma}"
            ok = ok and bound >= lemma - 0 and val >= lemma
        else:
            txt = "Korollar A3 nicht anwendbar (n < 2m+2), reiner Messwert"
        print(f"q={q} n={n} Tausche={swaps}: Status {name}, Minimum {val}, untere Schranke {bound};  {txt}")
    print("Teil 2:", "OK" if ok else "FEHLER")
    return ok


def hull(q):
    n = q + 1
    pts = [x + ((-sum(x)) % q,) for x in itertools.product(range(q), repeat=q)]
    idx = {p: k for k, p in enumerate(pts)}
    lines = []
    for i, j in itertools.combinations(range(n), 2):
        seen = set()
        for p in pts:
            if p in seen:
                continue
            ln = []
            for t in range(q):
                w = list(p)
                w[i] = (w[i] + t) % q
                w[j] = (w[j] - t) % q
                ln.append(tuple(w))
            seen.update(ln)
            lines.append([idx[w] for w in ln])
    return pts, idx, lines


def char_sums(q, pts, T):
    """|sum_{x in T} chi_a(x)| fuer alle a in Z_q^q (Koordinaten 1..q, letzte Koordinate
    von a gleich 0; das sind alle Charaktere von L)."""
    f = np.zeros((q,) * q)
    for k in T:
        f[pts[k][:q]] = 1.0
    F = np.abs(np.fft.fftn(f))
    return F


def check_bias(q, pts, lines, T, rng):
    Tset = set(T)
    b = q ** (q - 1)
    s = len(Tset) - b
    for ln in lines:
        assert any(k in Tset for k in ln), "nicht blockierend"
    F = char_sums(q, pts, Tset)
    F0 = F.copy()
    F0[(0,) * q] = 0.0
    mx = F0.max()
    ok = mx <= s + 1e-6
    # Korollar B2 fuer zufaellige Untergruppen vom Index q und q^2 (q prim)
    arr = np.array([pts[k] for k in Tset])
    worst = 0.0
    for _ in range(40):
        r = rng.choice([1, 2])
        A = np.array([[rng.randrange(q) for _ in range(q + 1)] for _ in range(r)])
        vals = (arr @ A.T) % q
        cnt = Counter(map(tuple, vals))
        ncos = len({tuple(v) for v in (np.array(pts) @ A.T) % q})
        mean = len(Tset) / ncos
        ssq = sum((cnt.get(c, 0) - mean) ** 2 for c in
                  {tuple(v) for v in (np.array(pts) @ A.T) % q})
        if ncos > 1 and s > 0:
            worst = max(worst, ssq / (s * s))
            ok = ok and ssq < s * s + 1e-6
        elif ncos > 1:
            ok = ok and ssq < 1e-6
    return ok, s, mx, worst


def teil3():
    print("== Teil 3: Bias-Lemma B1/B2 im Huellenmodell ==")
    rng = random.Random(20261220)
    ok_all = True
    # q = 3: alle blockierenden Mengen mit hoechstens 13 Punkten (b = 9)
    q = 3
    pts, idx, lines = hull(q)
    masks = [sum(1 << k for k in ln) for ln in lines]
    npts = len(pts)
    count = 0
    smin = None
    worst_ratio = 0.0
    for size in range(9, 14):
        for comb in itertools.combinations(range(npts), size):
            mk = 0
            for k in comb:
                mk |= 1 << k
            if all(mk & m for m in masks):
                count += 1
                ok, s, mx, w = check_bias(q, pts, lines, comb, rng) if count % 50 == 1 else (True, size - 9, 0.0, 0.0)
                # Bias fuer alle Mengen exakt pruefen (billig):
                F = char_sums(q, pts, comb)
                F[(0,) * q] = 0.0
                if F.max() > (size - 9) + 1e-6:
                    ok = False
                if size > 9:
                    worst_ratio = max(worst_ratio, F.max() / (size - 9))
                ok_all = ok_all and ok
                if smin is None:
                    smin = size - 9
    print(f"q=3: blockierende Mengen mit <= 13 Punkten: {count}, s_min = {smin},"
          f" max Bias/s = {worst_ratio:.4f}")
    # q = 5: gierige blockierende Mengen
    q = 5
    pts, idx, lines = hull(q)
    by_pt = [[] for _ in pts]
    for li, ln in enumerate(lines):
        for k in ln:
            by_pt[k].append(li)
    for trial in range(4):
        hit = [0] * len(lines)
        T = []
        order = list(range(len(lines)))
        rng.shuffle(order)
        for li in order:
            if hit[li]:
                continue
            # Punkt der Geraden, der die meisten noch freien Geraden trifft
            best = max(lines[li], key=lambda k: (sum(1 for l2 in by_pt[k] if not hit[l2]), rng.random()))
            T.append(best)
            for l2 in by_pt[best]:
                hit[l2] += 1
        ok, s, mx, w = check_bias(q, pts, lines, T, rng)
        ok_all = ok_all and ok
        print(f"q=5 Versuch {trial}: |T|={len(T)} b=625 s={s}  max Bias={mx:.2f}  Bias/s={mx / s:.4f}"
              f"  max Quadratsumme/s^2 (Index q, q^2) = {w:.4f}")
    print("Teil 3:", "OK" if ok_all else "FEHLER")
    return ok_all


if __name__ == "__main__":
    r1 = teil1()
    r2 = teil2()
    r3 = teil3()
    print("GESAMT:", "OK" if (r1 and r2 and r3) else "FEHLER")
    sys.exit(0 if (r1 and r2 and r3) else 1)
