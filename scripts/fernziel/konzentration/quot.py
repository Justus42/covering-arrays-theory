#!/usr/bin/env python3
"""Quotientenmodelle an der obersten Stufe n = q+1 (lineare Huelle).

T = {y in L : psi(y) in C},  psi(y) = sum_i y_i v_i,  v_i in F_q^c,  L = {sum y = 0}.
Nach Lemma Q (Fable, c = 2; Kugel §1 fuer c >= 2) ist T genau dann Ueberdeckung,
wenn C jede Gerade mit Richtung v_i - v_j trifft, und
  s = q^{n-1-c} (|C| - q^{c-1}),   sigma = s q^2 / b = q^{3-c} (|C| - q^{c-1}).
Das Skript minimiert |C| mit CP-SAT fuer eine Punktwahl P = (v_1..v_{q+1}) und
gibt die Flaechenverteilung (u-Profil je Richtung) aus.

Aufruf: quot.py q c P [zeit] [threads]
  P = kubik      v_t = (t, t^2, ..., t^c) fuer t in F_q, dazu v_inf = (0,..,0,1)
      zufall:S   q+1 zufaellige verschiedene Punkte (Saat S), affin aufspannend
"""
import sys, random, itertools
sys.path.insert(0, __file__.rsplit('/', 3)[0] + '/fernziel/packung')
from koerper import Koerper
from ortools.sat.python import cp_model


def punkte(K, c):
    return list(itertools.product(range(K.q), repeat=c))


def vadd(K, a, b):
    return tuple(K.add[x][y] for x, y in zip(a, b))


def vsub(K, a, b):
    return tuple(K.add[x][K.neg[y]] for x, y in zip(a, b))


def vmul(K, l, a):
    return tuple(K.mul[l][x] for x in a)


def normiere(K, d):
    for x in d:
        if x:
            return vmul(K, K.inv[x], d)
    raise ValueError('Nullrichtung')


def waehle_P(K, c, art):
    q = K.q
    if art == 'kubik':
        P = []
        for t in range(q):
            v, pot = [], 1
            for _ in range(c):
                pot = K.mul[pot][t]
                v.append(pot)
            P.append(tuple(v))
        P.append(tuple([0] * (c - 1) + [1]))
        if len(set(P)) != q + 1:
            raise ValueError('kubik nicht injektiv')
        return P
    if art.startswith('zufall:'):
        rnd = random.Random(int(art.split(':')[1]))
        alle = punkte(K, c)
        while True:
            P = rnd.sample(alle, q + 1)
            if rang(K, [vsub(K, v, P[0]) for v in P[1:]]) == c:
                return P
    raise ValueError(art)


def rang(K, vs):
    M = [list(v) for v in vs]
    r, spalten = 0, len(M[0]) if M else 0
    for sp in range(spalten):
        piv = next((i for i in range(r, len(M)) if M[i][sp]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = K.inv[M[r][sp]]
        M[r] = [K.mul[inv][x] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][sp]:
                f = M[i][sp]
                M[i] = [K.add[x][K.neg[K.mul[f][y]]] for x, y in zip(M[i], M[r])]
        r += 1
    return r


def richtungen(K, P):
    """normierte Richtung -> Liste der Paare (i, j)"""
    R = {}
    for i, j in itertools.combinations(range(len(P)), 2):
        R.setdefault(normiere(K, vsub(K, P[j], P[i])), []).append((i, j))
    return R


def geraden(K, c, d):
    pts = punkte(K, c)
    gesehen, G = set(), []
    for p in pts:
        if p in gesehen:
            continue
        g = [vadd(K, p, vmul(K, t, d)) for t in range(K.q)]
        gesehen.update(g)
        G.append(g)
    return G


def main():
    q, c, art = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    zeit = float(sys.argv[4]) if len(sys.argv) > 4 else 60
    threads = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    K = Koerper(q)
    P = waehle_P(K, c, art)
    R = richtungen(K, P)
    pts = punkte(K, c)
    idx = {p: k for k, p in enumerate(pts)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f'x{k}') for k in range(len(pts))]
    alle_g = {d: geraden(K, c, d) for d in R}
    for d, G in alle_g.items():
        for g in G:
            m.AddBoolOr([x[idx[p]] for p in g])
    m.Minimize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = zeit
    s.parameters.num_workers = threads
    s.parameters.random_seed = 1
    st = s.Solve(m)
    print(f'q={q} c={c} P={art} Richtungen={len(R)} von {(q**c-1)//(q-1)} status={s.StatusName(st)}')
    print('P', P)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return
    C = [p for p in pts if s.Value(x[idx[p]])]
    mm = len(C) - q ** (c - 1)
    print(f'|C|={len(C)} m={mm} untere_schranke_cpsat={s.BestObjectiveBound():.0f} '
          f'sigma=q^(3-c)*m={mm * q ** (3 - c) if c <= 3 else mm / q ** (c - 3):.3f}')
    Cs = set(C)
    # Profil: je Richtung die u-Verteilung, gewichtet mit der Zahl der Paare
    npaare = (q + 1) * q // 2
    for h in range(1, q):
        schwer = 0
        for d, G in alle_g.items():
            ex = sum(max(0, sum(p in Cs for p in g) - 1) for g in G if sum(p in Cs for p in g) > h)
            schwer += ex * len(R[d])
        print(f'phi_{h} = {schwer / (npaare * mm) if mm else 0:.4f}')
    prof = {}
    for d, G in alle_g.items():
        us = tuple(sorted((sum(p in Cs for p in g) for g in G if sum(p in Cs for p in g) > 1), reverse=True))
        prof.setdefault(us, 0)
        prof[us] += len(R[d])
    for us, k in sorted(prof.items(), key=lambda t: -t[1]):
        print(f'  Paare {k:4d}: u>1 = {list(us)}')
    print('C', C)


if __name__ == '__main__':
    main()
