#!/usr/bin/env python3
"""H4-Moonshot, Rechnung 2: Ganzzahligkeit je Codewortpaar.

Fuer ein festes Paar x, y in C im Abstand i zaehlt lambda_c die z in C mit Konfiguration c (i(c) = i).
Die Design-Gleichungen (M) gelten je Paar (z ist durch k Koordinaten bestimmt):
   sum_c prod_r C(c_r, s_r) lambda_c = (n-i)!/(s0! s2! (n-i-s0-s2)!) * i!/(s1! s3! s4! (i-s1-s3-s4)!)
                                        * (q-1)^s2 * (q-2)^s4          fuer alle s mit |s| = k,
dazu lambda_c = 0 bei Abstand in 1..d-1, lambda = 1 fuer z = x und z = y, lambda_c >= 0 ganzzahlig.
Ausgabe je i: Zahl der Unbekannten, Rang, Dimension, fest bestimmte Werte (exakt ueber Q) und ob es eine
ganzzahlige nichtnegative Loesung gibt (HiGHS-MILP; ein gefundener Punkt wird exakt nachgerechnet).
Kontrolle: fuer k = 3, n = q + 2, q ungerade liefert i = n den halbzahligen Wert (Bushs Paritaetsargument).

Aufruf: paar.py q n k
"""
import sys
from fractions import Fraction as Fr
from math import comb, factorial

from tripel import configs, dists, mds_weights


def per_pair(n, q, k, i):
    A = mds_weights(n, q, k)
    var, fixed = [], {}
    for c in configs(n):
        ii, j, l = dists(c)
        if ii != i:
            continue
        if j == 0 or l == 0:
            fixed[c] = 1
        elif A[j] == 0 or A[l] == 0:
            fixed[c] = 0
        else:
            var.append(c)
    idx = {c: t for t, c in enumerate(var)}
    rows = []
    for s in configs(k):
        if s[0] + s[2] > n - i or s[1] + s[3] + s[4] > i:
            continue
        R = (factorial(n - i) // (factorial(s[0]) * factorial(s[2]) * factorial(n - i - s[0] - s[2]))
             * factorial(i) // (factorial(s[1]) * factorial(s[3]) * factorial(s[4]) * factorial(i - s[1] - s[3] - s[4]))
             * (q - 1) ** s[2] * (q - 2) ** s[4])
        row = [0] * len(var)
        for c in list(var) + list(fixed):
            h = 1
            for r in range(5):
                h *= comb(c[r], s[r])
                if not h:
                    break
            if not h:
                continue
            if c in fixed:
                R -= h * fixed[c]
            else:
                row[idx[c]] += h
        rows.append(row + [R])
    return var, rows


def solve_exact(var, rows):
    from flint import fmpq, fmpq_mat
    nv = len(var)
    M = fmpq_mat([[fmpq(x) for x in r] for r in rows])
    R, rk = M.rref()
    piv = []
    for r in range(rk):
        lead = next(j for j in range(nv + 1) if R[r, j] != 0)
        if lead == nv:
            return None
        piv.append(lead)
    fr = lambda z: Fr(int(z.p), int(z.q))
    free = [j for j in range(nv) if j not in set(piv)]
    part = {p: fr(R[r, nv]) for r, p in enumerate(piv)}
    dep = {p: [fr(R[r, f]) for f in free] for r, p in enumerate(piv)}   # v_p = part_p - sum dep_p[f] v_f
    return piv, free, part, dep


def integer_solution(var, rows):
    """Sucht eine ganzzahlige nichtnegative Loesung (HiGHS-MILP) und prueft sie exakt in ganzen Zahlen.
    Rueckgabe: 'ja' (exakt geprueft), 'nein (MILP, nicht exakt belegt)' oder 'unklar'."""
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    A = np.array([r[:-1] for r in rows], dtype=float)
    b = np.array([r[-1] for r in rows], dtype=float)
    sc = np.maximum(np.abs(A).max(axis=1), 1.0)
    res = milp(c=np.zeros(len(var)), constraints=LinearConstraint(A / sc[:, None], b / sc, b / sc),
               integrality=np.ones(len(var)), bounds=Bounds(0, np.inf), options=dict(time_limit=120))
    if res.status == 2:
        return 'nein (MILP, nicht exakt belegt)', None
    if res.x is None:
        return 'unklar', None
    x = [int(round(v)) for v in res.x]
    ok = all(v >= 0 for v in x) and all(sum(a * v for a, v in zip(r[:-1], x)) == r[-1] for r in rows)
    return ('ja' if ok else 'unklar (Rundung)'), (x if ok else None)


if __name__ == '__main__':
    q, n, k = map(int, sys.argv[1:4])
    d = n - k + 1
    A = mds_weights(n, q, k)
    for i in range(d, n + 1):
        if A[i] == 0:
            continue
        var, rows = per_pair(n, q, k, i)
        sol = solve_exact(var, rows)
        if sol is None:
            print(f"i={i}: {len(var)} Unbekannte, Gleichungen unloesbar")
            continue
        piv, free, part, dep = sol
        fixed_int = all(part[p].denominator == 1 for p in piv if not any(dep[p]))
        bad = [(var[p], part[p]) for p in piv if not any(dep[p]) and (part[p] < 0 or part[p].denominator != 1)]
        erg = 'nein (fest bestimmter Wert negativ oder gebrochen)' if bad else integer_solution(var, rows)[0]
        print(f"i={i:2d}: {len(var):3d} Unbekannte, Rang {len(piv):3d}, frei {len(free):2d}; fest bestimmt "
              f"{sum(1 for p in piv if not any(dep[p])):2d}" + (f", davon unzulaessig {bad[:2]}" if bad else '')
              + f"; ganzzahlige Loesung: {erg}", flush=True)
