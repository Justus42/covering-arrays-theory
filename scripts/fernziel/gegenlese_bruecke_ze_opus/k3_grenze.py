"""§6 der Vorlage: Spalten (1, t, f(t)), f = Einheitsvektoren an drei Stellen, sonst 0;
W = {(0,0,y)} u {(0,b,y): b != 0, y in {0, e1}}. Eigene Nachrechnung."""
from fractions import Fraction
from itertools import product, combinations
from math import comb
from feld import pruef_schicht, p2_lift, lift_woerter, direkt_p2_block, h2
from matching import max_matching


def bau(p):
    unit = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    cols = [(1, t) + (unit[t] if t < 3 else (0, 0, 0)) for t in range(p)]
    U = [(0, 0) + y for y in product(range(p), repeat=3)]
    E = [(0, b) + y for b in range(1, p) for y in ((0, 0, 0), (1, 0, 0))]
    return cols, U, E


print("== k3: Grenzbeispiel §6 ==")
for p in (5, 7, 11, 13):
    cols, U, E = bau(p)
    W = U + E
    fasern, delta = pruef_schicht(cols, W, p)   # Rang 5, Blockierung, Abstand >= 2
    assert delta == 2 * (p - 1)
    p2l = p2_lift(fasern)
    formel = comb(p - 3, 2) * p * (p - 1) + (7 * p - 9) * (p - 2)
    untere = comb(p - 3, 2) * 2 * comb(p, 2)
    assert p2l >= untere
    # U ist exakte Transversale: jede Klasse jeder Paarebene genau ein U-Punkt
    from feld import schluessel
    for ann, cnt in fasern.values():
        ku = [schluessel(ann, u, p) for u in U]
        assert len(set(ku)) == len(ku) == p ** 3
    H2 = h2(cols, p)
    # Fensterwerte in Einheiten Q = p^{p-2}: c_T/Q = delta/p^3, P2/(qQ) = P2lift/p^4
    cTQ = Fraction(delta, p ** 3)
    v = Fraction(p2l, p ** 4)
    zeile = (f"p={p} delta={delta} H2={H2} P2/lift={p2l} formel={'=' if formel == p2l else '!='} "
             f"untere={untere} c_T*q^2/Q={float(cTQ * p * p):.3f} P2/(qQ)={float(v):.4f} "
             f"(v):{'ja' if v >= Fraction(1, 4) else 'nein'} (iv)-Ziel M>=Q/(2q) vs M<=c_T: "
             f"c_T/(Q/(2q))={float(cTQ * 2 * p):.3f}")
    print(zeile)
    if p in (5, 7):
        T = lift_woerter(cols, W, p)
        assert len(T) == len(W) * p ** (p - 5)
        assert direkt_p2_block(T, p, p) == p2l * p ** (p - 5)
        # Konfliktgraph (Abstand 2) und Knotenueberdeckung durch E-Woerter
        Eset = set(E)
        idx = {x: k for k, x in enumerate(T)}
        def syn(x):
            s = [0] * 5
            for xi, c in zip(x, cols):
                for k in range(5):
                    s[k] = (s[k] + xi * c[k]) % p
            return tuple(s)
        inE = [syn(x) in Eset for x in T]
        kanten = []
        for a, b in combinations(range(p), 2):
            gr = {}
            for k, x in enumerate(T):
                gr.setdefault(x[:a] + x[a + 1:b] + x[b + 1:], []).append(k)
            for g in gr.values():
                for u, w in combinations(g, 2):
                    kanten.append((u, w))
        assert all(inE[u] or inE[w] for u, w in kanten)
        cT = sum(inE)
        assert cT == delta * p ** (p - 5)
        if p == 5:
            M = max_matching(len(T), kanten)
            print(f"  p=5: |T|={len(T)} Kanten={len(kanten)} M(exakt)={M} c_T={cT} Q/(2q)={p**3/(2*p)}")
        else:
            frei = [True] * len(T)
            Mg = 0
            for u, w in kanten:
                if frei[u] and frei[w]:
                    frei[u] = frei[w] = False
                    Mg += 1
            print(f"  p=7: |T|={len(T)} Kanten={len(kanten)} M_gierig={Mg} <= M <= c_T={cT} "
                  f"Q/(2q)={p**5/(2*p):.1f}")
