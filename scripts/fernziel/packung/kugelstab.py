#!/usr/bin/env python3
"""Pruefung von Satz 6 (Bericht §6) an Zufallsueberdeckungen.

  kugelstab.py q r anzahl seed

  Satz 6: fuer jede Familie FF von 2-Flaechen ist
     N_{>=2} <= sum_{F in FF} u_F (u_F - 1) + r (q-1) vc(G ohne die Kanten in FF).
  Geprueft fuer FF = {u_F <= U} und FF = {u_F > U}, U = 0 .. q (vc exakt mit
  CP-SAT); U = 0 bzw. U = q sind die Randfaelle "Satz 5 mit r(q-1)" und die
  Paarschranke N_{>=2} <= 2|E|.  Ausserdem 2|E| <= q C(r,2) e und
  sum_{u_F <= U} u_F (u_F - 1) <= U C(r,2) e.
"""
import random
import sys
from collections import Counter
from itertools import combinations, product

from koerper import Koerper
import huelle


def punkte(K, r):
    q = K.q
    return [y + (K.neg[K.summe(y)],) for y in product(range(q), repeat=r - 1)]


def vc_kanten(kanten, zeit=60.0):
    from ortools.sat.python import cp_model
    if not kanten:
        return 0, "OPTIMAL"
    M = cp_model.CpModel()
    v = {}
    for a, b in kanten:
        for n in (a, b):
            if n not in v:
                v[n] = M.NewBoolVar("")
        M.AddBoolOr([v[a], v[b]])
    M.Minimize(sum(v.values()))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = zeit
    s.parameters.num_search_workers = 4
    s.parameters.random_seed = 1
    st = s.StatusName(s.Solve(M))
    return round(s.ObjectiveValue()), st


def satz6_pruefe(K, r, S, name=""):
    q = K.q
    S, kanten = huelle.konflikte(K, r, S)
    kanten = sorted(set(kanten))
    e = len(S) - q ** (r - 2)
    N, n2, sig, k = huelle.kugel(K, r, S)
    # u_F der Flaeche jeder Kante
    u = Counter()
    for x in S:
        for i, j in combinations(range(r), 2):
            u[(i, j) + tuple(c for t, c in enumerate(x) if t not in (i, j))] += 1
    assert sum(v - 1 for v in u.values()) == r * (r - 1) // 2 * e
    uk = []
    for a, b in kanten:
        i, j = [t for t in range(r) if S[a][t] != S[b][t]]
        uk.append(u[(i, j) + tuple(c for t, c in enumerate(S[a]) if t not in (i, j))])
    assert sum(v * (v - 1) // 2 for v in u.values()) == len(kanten)
    # Paarschranke (jede Kante hat genau zwei gemeinsame Aussennachbarn)
    assert sum(v * (v - 1) // 2 for v in k.values()) == 2 * len(kanten)
    assert n2 <= 2 * len(kanten) <= q * r * (r - 1) // 2 * e
    zeilen = []
    for U in range(0, q + 1):
        leicht = sum(v * (v - 1) for v in u.values() if v <= U)
        schwer = sum(v * (v - 1) for v in u.values() if v > U)
        assert leicht <= U * r * (r - 1) // 2 * e
        vs, st1 = vc_kanten([kt for kt, w in zip(kanten, uk) if w > U])
        vl, st2 = vc_kanten([kt for kt, w in zip(kanten, uk) if w <= U])
        assert st1 == st2 == "OPTIMAL"
        ra = leicht + r * (q - 1) * vs
        rb = schwer + r * (q - 1) * vl
        assert n2 <= ra and n2 <= rb, (name, U, n2, ra, rb)
        zeilen.append((U, ra, rb))
    return e, n2, len(kanten), zeilen


def zufall(K, r, rng, dichte):
    q = K.q
    L = punkte(K, r)
    S = set(p for p in L if rng.random() < dichte)
    for i, j in combinations(range(r), 2):
        fl = {}
        for p in L:
            fl.setdefault(tuple(c for t, c in enumerate(p) if t not in (i, j)),
                          []).append(p)
        for ps in fl.values():
            if not any(p in S for p in ps):
                S.add(rng.choice(ps))
    return sorted(S)


def main():
    q, r, anzahl, seed = map(int, sys.argv[1:5])
    K = Koerper(q)
    rng = random.Random(seed)
    for nr in range(anzahl):
        S = zufall(K, r, rng, rng.choice([0.02, 0.1, 0.2, 0.3]))
        e, n2, kz, zeilen = satz6_pruefe(K, r, S, f"zufall{nr}")
        best = min(min(z[1], z[2]) for z in zeilen)
        print(f"q={q} r={r} Nr.{nr}: |S|={len(S)} e={e} N_>=2={n2} 2|E|={2 * kz} "
              f"kleinste rechte Seite ueber U={best}  (U, leicht+vc_schwer, "
              f"schwer+vc_leicht): {zeilen}", flush=True)
    print("alle Zusicherungen bestanden (Satz 6 fuer U = 0..q, Paarschranke)")


if __name__ == "__main__":
    main()
