#!/usr/bin/env python3
"""Kegelklasse in beliebigem Quotientenrang c: kleinste Menge B in PG(c-1, q).

Kegelsatz (R3_TQ_GLOBAL_FABLE §2): C = {o} + Kegel ueber B trifft jede affine
Gerade mit Richtung d in D(P), sobald jede projektive Gerade durch d einen Punkt
von B ausser d enthaelt.  |C| = 1 + (q-1)|B|,  m = (q-1)(|B| - theta),
theta = (q^(c-1)-1)/(q-1),  sigma = m q^(3-c).
CP-SAT minimiert |B|.  Pruefung: affine Geraden gegen den Kegel (unabhaengig).

Aufruf: kegel_opt.py q c P [zeit] [threads] [--start=ROHDATEI] [--sym=kurz|voll]
  P = kubik | einheit (v_i = e_i, v_{q+1} = 0; braucht c = q) | zufall:S
  --start  Startloesung (Zeile "B [...]" einer frueheren Rohausgabe) als Hinweis
  --sym    nur P = einheit: B invariant unter der zyklischen Vertauschung der
           ersten q Koordinaten (kurz, Ordnung q) bzw. aller q+1 Koordinaten
           von L (voll, Ordnung q+1)
"""
import sys, random, itertools, time
sys.path.insert(0, __file__.rsplit('/', 3)[0] + '/fernziel/packung')
from koerper import Koerper
from ortools.sat.python import cp_model


def main():
    opt = dict(a[2:].split('=', 1) for a in sys.argv if a.startswith('--'))
    arg = [a for a in sys.argv if not a.startswith('--')]
    q, c, art = int(arg[1]), int(arg[2]), arg[3]
    zeit = float(arg[4]) if len(arg) > 4 else 60
    threads = int(arg[5]) if len(arg) > 5 else 4
    K = Koerper(q)
    add, mul, neg, inv = K.add, K.mul, K.neg, K.inv
    vsub = lambda a, b: tuple(add[x][neg[y]] for x, y in zip(a, b))
    vadd = lambda a, b: tuple(add[x][y] for x, y in zip(a, b))
    vmul = lambda l, a: tuple(mul[l][x] for x in a)

    def norm(d):
        for x in d:
            if x:
                return vmul(inv[x], d)
        raise ValueError

    def hoch(t, e):
        r = 1
        for _ in range(e):
            r = mul[r][t]
        return r
    if art == 'kubik':
        P = [tuple(hoch(t, e) for e in range(1, c + 1)) for t in range(q)]
        P.append(tuple([0] * (c - 1) + [1]))
    elif art == 'einheit':
        assert c == q
        P = [tuple(int(i == j) for j in range(c)) for i in range(c)] + [tuple([0] * c)]
    else:
        rnd = random.Random(int(art.split(':')[1]))
        P = rnd.sample(list(itertools.product(range(q), repeat=c)), q + 1)
    assert len(set(P)) == q + 1
    D = sorted({norm(vsub(a, b)) for a, b in itertools.combinations(P, 2)})
    pts = [p for p in itertools.product(range(q), repeat=c) if any(p) and norm(p) == p]
    theta = (q ** (c - 1) - 1) // (q - 1)
    M = cp_model.CpModel()
    x = {p: M.NewBoolVar('') for p in pts}
    nb = 0
    for d in D:
        gesehen = {d}
        for p in pts:
            if p in gesehen:
                continue
            linie = {p} | {norm(vadd(p, vmul(t, d))) for t in range(1, q)}
            gesehen |= linie
            M.AddBoolOr([x[r] for r in linie])
            nb += 1
    if 'sym' in opt:
        assert art == 'einheit'
        if opt['sym'] == 'kurz':                 # zyklisch auf den ersten q Koordinaten
            g = lambda p: (p[-1],) + p[:-1]
        else:                                    # zyklisch auf allen q+1 Koordinaten von L
            def g(p):
                letzte = 0
                for v in p:
                    letzte = add[letzte][v]
                return (neg[letzte],) + p[:-1]
        assert {norm(g(d)) for d in D} == set(D)
        for p in pts:
            M.Add(x[p] == x[norm(g(p))])
    if 'start' in opt:
        import ast
        for zeile in open(opt['start']):
            if zeile.startswith('B '):
                B0 = set(ast.literal_eval(zeile[2:]))
        for p in pts:
            M.AddHint(x[p], int(p in B0))
    M.Minimize(sum(x.values()))
    S = cp_model.CpSolver()
    S.parameters.max_time_in_seconds = zeit
    S.parameters.num_search_workers = threads
    S.parameters.random_seed = 1
    t0 = time.time()
    st = S.Solve(M)
    print(f'q={q} c={c} P={art} optionen={opt} |D|={len(D)} Punkte={len(pts)} Bedingungen={nb} '
          f'status={S.StatusName(st)} zeit={time.time() - t0:.1f}s')
    print('P', P)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return
    B = [p for p in pts if S.Value(x[p])]
    C = {tuple([0] * c)} | {vmul(t, p) for p in B for t in range(1, q)}
    for d in D:                       # unabhaengige Pruefung im Affinen
        for p in itertools.product(range(q), repeat=c):
            assert any(vadd(p, vmul(t, d)) in C for t in range(q)), (d, p)
    e = len(B) - theta
    m = len(C) - q ** (c - 1)
    assert m == (q - 1) * e
    print(f'|B|={len(B)} theta={theta} e={e} untere_schranke_|B|={S.BestObjectiveBound():.0f} '
          f'|C|={len(C)} m={m} sigma={m * q ** (3 - c):.3f} D_in_B={len(set(D) & set(B))} geprueft=ja')
    print('B', B)


if __name__ == '__main__':
    main()
