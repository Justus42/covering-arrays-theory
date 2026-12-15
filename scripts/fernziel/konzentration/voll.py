#!/usr/bin/env python3
"""Volles Problem der obersten Stufe (lineare Huelle, n = q+1) als Quotient mit
c = n - 1 und P = Einheit (v_i = e_i fuer i < n, v_n = 0): psi ist auf L die
Projektion auf die ersten n-1 Koordinaten, also bijektiv.  Minimiert |C| = |T|
mit CP-SAT, optional mit Startloesung (Hinweis) aus einer Rohausgabe von quot.py.

Aufruf: voll.py q zeit threads [hinweisdatei]
Ausgabe im Format von quot.py (q=.., P .., |C|=.., C ..), damit hebe.py und
tabelle.py sie lesen.
"""
import sys, itertools
from quot import Koerper, richtungen, geraden, punkte
from ortools.sat.python import cp_model
sys.path.insert(0, __file__.rsplit("/", 3)[0] + "/fernziel/packung")
from hebe import lies


def huelle_aus_hinweis(K, datei):
    q, P, C = lies(datei)
    n = q + 1
    c = len(P[0])
    Cs = set(map(tuple, C))
    T = []
    for kopf in itertools.product(range(q), repeat=n - 1):
        s = 0
        for v in kopf:
            s = K.add[s][v]
        y = kopf + (K.neg[s],)
        bild = [0] * c
        for yi, vi in zip(y, P):
            for k in range(c):
                bild[k] = K.add[bild[k]][K.mul[yi][vi[k]]]
        if tuple(bild) in Cs:
            T.append(kopf)
    return set(T)


def main():
    q, zeit, threads = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    K = Koerper(q)
    n = q + 1
    c = n - 1
    P = [tuple(1 if k == i else 0 for k in range(c)) for i in range(c)] + [tuple([0] * c)]
    R = richtungen(K, P)
    pts = punkte(K, c)
    idx = {p: k for k, p in enumerate(pts)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f'x{k}') for k in range(len(pts))]
    for d in R:
        for g in geraden(K, c, d):
            m.AddBoolOr([x[idx[p]] for p in g])
    m.Minimize(sum(x))
    if len(sys.argv) > 4:
        H = huelle_aus_hinweis(K, sys.argv[4])
        for p in pts:
            m.AddHint(x[idx[p]], 1 if p in H else 0)
        print(f'# Hinweis: {len(H)} Punkte aus {sys.argv[4]}')
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = zeit
    s.parameters.num_workers = threads
    s.parameters.random_seed = 1
    st = s.Solve(m)
    print(f'q={q} c={c} P=einheit Richtungen={len(R)} von {(q**c-1)//(q-1)} status={s.StatusName(st)}')
    print('P', P)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return
    C = [p for p in pts if s.Value(x[idx[p]])]
    mm = len(C) - q ** (c - 1)
    print(f'|C|={len(C)} m={mm} untere_schranke_cpsat={s.BestObjectiveBound():.0f} '
          f'sigma={mm * q * q / q ** (n - 2):.3f}')
    print('C', C)


if __name__ == '__main__':
    main()
