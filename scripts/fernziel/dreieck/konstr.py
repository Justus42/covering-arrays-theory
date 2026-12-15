#!/usr/bin/env python3
"""Explizite exakte Designs (Bericht R3_TQ_DREIECK_OPUS.md §2) und ihre Pruefung.

  konstr.py stern q      r = 3, q ungerade: drei schwere Geraden durch einen
                         Punkt ausserhalb von S, w = (q-1)/2 (Satz D3)
  konstr.py dreieck q    r = 4, q = 2^h >= 8: Ebenenmodell mit P = F_2^2,
                         schweres Dreieck plus vierter Punkt, w = q/2 - 1 (Satz D4)
Gezaehlt wird zweimal: im Quotienten (Kopien z - dP, quot.py) und nach dem
Heben S = {y in L : sum_i y_i u_i in C} mit dem unabhaengigen Zaehler
kugel/zaehle.py (volle Huelle, Definition).
"""
import sys
from itertools import product
from quot import Quot
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/kugel')
from zaehle import zaehle  # noqa: E402


def stern(q):
    Q = Quot(q, 2, 3, [(0, 0), (1, 0), (0, 1)])
    K = Q.K
    # A ⊂ F_q^*, A ⊔ -A = F_q^*: aus jedem Paar {a, -a} das kleinere Label
    A = [a for a in range(1, q) if a < K.neg[a]]
    nA = [a for a in range(1, q) if a not in A]
    C = [(a, 0) for a in nA] + [(0, b) for b in A] + [(a, K.neg[a]) for a in A]
    return Q, C


def dreieck(q):
    Q = Quot(q, 2, 4, [(0, 0), (1, 0), (0, 1), (1, 1)])
    K = Q.K
    assert K.p == 2 and q >= 8
    s = 1
    U = [x for x in range(q) if x not in (0, s)]
    B = [x for x in U if x < K.add[x][s]]
    A = [K.add[x][s] for x in B]
    C = ([(x, 0) for x in A] + [(0, y) for y in B]
         + [(x, K.add[s][x]) for x in B] + [(s, s)])
    return Q, C


def hebe(Q, C):
    K, r, c, q = Q.K, Q.r, Q.c, Q.q
    Cs = set(C)
    S = []
    for y in product(range(q), repeat=r - 1):
        s = 0
        for v in y:
            s = K.add[s][v]
        y = y + (K.neg[s],)
        z = [0] * c
        for yi, u in zip(y, Q.P):
            for k in range(c):
                z[k] = K.add[z[k]][K.mul[yi][u[k]]]
        if tuple(z) in Cs:
            S.append(y)
    return S


def main():
    art, q = sys.argv[1], int(sys.argv[2])
    Q, C = stern(q) if art == 'stern' else dreieck(q)
    idx = [Q.idx[p] for p in C]
    zq = Q.zaehle(idx)
    hist = {}
    for g in Q.geraden:
        u = sum(1 for n in g if n in set(idx))
        hist[u] = hist.get(u, 0) + 1
    print(f"{art} q={q} r={Q.r} |C|={len(C)} Quotient: m={zq['m']} unbedeckt={zq['unbedeckt']} "
          f"Nk={zq['Nk']} N2/m={zq['ratio']:.4f} Geraden-u={dict(sorted(hist.items()))}")
    S = hebe(Q, C)
    z = zaehle(Q.K, Q.r, S)
    e = z['e']
    print(f"  gehoben: |S|={len(S)} e={e} unbedeckt={z['unbedeckt']} Nk={z['Nk']} "
          f"N2/e={z['N2']/e:.4f} Pi/e={z['Pi']/e:.4f}")
    print("  u je Typ:", sorted(set(tuple(sorted(h.items())) for h in z['typhist'].values())))


if __name__ == "__main__":
    main()
