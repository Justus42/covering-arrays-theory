#!/usr/bin/env python3
"""Ansatz "Hauptebene minus punktierte Geraden" fuer Quotientenmodelle c = 3.

Modell (Konzentration §3, Lemma Q): P = (v_1..v_{q+1}) in F_q^3, D(P) = Richtungen
v_i - v_j.  Gesucht C in F_q^3, das jede Gerade mit Richtung in D(P) trifft.
|C| = q^2 + m, s = q^{q-3} m, sigma = m.

Ansatz: die Koordinatenform x hat auf P genau eine Kollision (Richtung d0 in der
Ebene x = 0).  C = (E0 \\ R) + G mit
  E0 = {x = 0},  R = Vereinigung von k Geraden durch o = 0 in E0, ohne o,
  G  = je Ebene x = c != 0 genau ein Punkt auf jeder d0-Geraden (q Punkte).
Dann |C| = q^2 - k(q-1) + q(q-1), also m = (q-1)(q-k).
CP-SAT maximiert k.  Das Ergebnis wird unabhaengig geprueft (alle D-Geraden).

Aufruf: kreuz.py q P [zeit] [threads] [kmin]
  P = kubik | zufall:S   (wie konzentration/quot.py; zufall wird solange gezogen,
                          bis x genau eine Kollision hat)
      frob:a:b:y:z       v_t = (t, t^(p^a), t^(p^b)) und v_inf = (0, y, z)
"""
import sys, random, itertools, time
sys.path.insert(0, __file__.rsplit('/', 3)[0] + '/fernziel/packung')
from koerper import Koerper
from ortools.sat.python import cp_model


def main():
    q = int(sys.argv[1]); art = sys.argv[2]
    zeit = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    threads = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    kmin = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    K = Koerper(q)
    add, mul, neg, inv = K.add, K.mul, K.neg, K.inv
    sub = lambda a, b: add[a][neg[b]]
    vsub = lambda a, b: tuple(sub(x, y) for x, y in zip(a, b))
    vadd = lambda a, b: tuple(add[x][y] for x, y in zip(a, b))
    vmul = lambda l, a: tuple(mul[l][x] for x in a)

    def norm(d):
        for x in d:
            if x:
                return vmul(inv[x], d)
        raise ValueError

    if art == 'kubik':
        P = [(t, mul[t][t], mul[t][mul[t][t]]) for t in range(q)] + [(0, 0, 1)]
    elif art.startswith('frob'):
        # v_t = (t, t^(p^a), t^(p^b)), dazu v_inf = (0, y, z);  Aufruf frob:a:b:y:z
        _, a, b_, yy, zz = art.split(':')
        def hoch(t, e):
            r = 1
            for _ in range(e):
                r = mul[r][t]
            return r
        P = [(t, hoch(t, K.p ** int(a)), hoch(t, K.p ** int(b_))) for t in range(q)]
        P.append((0, int(yy), int(zz)))
        assert len(set(P)) == q + 1
    else:
        rnd = random.Random(int(art.split(':')[1]))
        while True:
            xs = list(range(q)) + [0]
            P = [(x, rnd.randrange(q), rnd.randrange(q)) for x in xs]
            if len(set(P)) == q + 1 and P[0][1:] != P[q][1:]:
                break
    D = sorted({norm(vsub(a, b)) for a, b in itertools.combinations(P, 2)})
    D0 = [d for d in D if d[0] == 0]
    Dq = [d for d in D if d[0] != 0]          # normiert: d = (1, d1, d2)
    assert len(D0) == 1, 'x soll genau eine Kollisionsrichtung haben'
    d0 = D0[0]
    # Geraden durch o in E0: Richtungen (0, 1, mu) und (0, 0, 1)
    Om = [(0, 1, mu) for mu in range(q)] + [(0, 0, 1)]
    M = cp_model.CpModel()
    rho = {w: M.NewBoolVar(f'r{w}') for w in Om}
    g = {(c, y, z): M.NewBoolVar(f'g{c}_{y}_{z}')
         for c in range(1, q) for y in range(q) for z in range(q)}
    # je Ebene x = c genau ein Punkt je d0-Gerade
    for c in range(1, q):
        gesehen = set()
        for y in range(q):
            for z in range(q):
                p = (c, y, z)
                if p in gesehen:
                    continue
                linie = [vadd(p, vmul(t, d0)) for t in range(q)]
                gesehen.update(linie)
                M.AddExactlyOne([g[l] for l in linie])
    # entfernte Punkte: alle Quergeraden muessen G treffen
    for w in Om:
        for tau in range(1, q):
            r = vmul(tau, w)
            for d in Dq:
                M.AddBoolOr([g[vadd(r, vmul(c, d))] for c in range(1, q)]
                            + [rho[w].Not()])
    M.Add(sum(rho.values()) >= kmin)
    M.Maximize(sum(rho.values()))
    S = cp_model.CpSolver()
    S.parameters.max_time_in_seconds = zeit
    S.parameters.num_search_workers = threads
    S.parameters.random_seed = 1
    t0 = time.time()
    st = S.Solve(M)
    dt = time.time() - t0
    name = S.StatusName(st)
    print(f'q={q} P={art} |D|={len(D)} d0={d0} status={name} zeit={dt:.1f}s')
    print('P', P)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return
    weg = [w for w in Om if S.Value(rho[w])]
    k = len(weg)
    R = {vmul(tau, w) for w in weg for tau in range(1, q)}
    C = {(0, y, z) for y in range(q) for z in range(q)} - R
    C |= {p for p, v in g.items() if S.Value(v)}
    # unabhaengige Pruefung: jede Gerade jeder Richtung in D trifft C
    for d in D:
        for p in itertools.product(range(q), repeat=3):
            assert any(vadd(p, vmul(t, d)) in C for t in range(q)), (d, p)
    m = len(C) - q * q
    assert m == (q - 1) * (q - k)
    print(f'k={k} obere_schranke_k={S.BestObjectiveBound():.0f} |C|={len(C)} m={m} '
          f'formel (q-1)*ceil(q/2)={(q - 1) * ((q + 1) // 2)} geprueft=ja')
    print('entfernte Geradenrichtungen', weg)
    print('C', sorted(C))


if __name__ == '__main__':
    main()
