#!/usr/bin/env python3
"""mu_check.py -- unabhaengige Zweitrechnung zu mu.c.

Andere Methode: fuer jede 4-Menge S = {p1, p2, p3, p4} wird das Polynom vom Grad <= 2
durch die Werte an p1, p2, p3 per Lagrange-Interpolation an p4 ausgewertet
(unendlich = Leitkoeffizient) und mit w(p4) verglichen. Nebenklassenvertreter:
w = 0 auf den drei letzten Positionen (andere Informationsmenge als mu.c).
Vektorisiert mit numpy. Ausgabe: Histogramm von m(w) und mu(q).
"""
import sys, itertools
import numpy as np

def field(q):
    if q != 9:
        add = np.array([[(a + b) % q for b in range(q)] for a in range(q)], dtype=np.int64)
        mul = np.array([[(a * b) % q for b in range(q)] for a in range(q)], dtype=np.int64)
    else:
        def ad(a, b): return (a % 3 + b % 3) % 3 + 3 * ((a // 3 + b // 3) % 3)
        def mu(a, b):
            a0, a1, b0, b1 = a % 3, a // 3, b % 3, b // 3
            return (a0 * b0 - a1 * b1) % 3 + 3 * ((a0 * b1 + a1 * b0) % 3)
        add = np.array([[ad(a, b) for b in range(9)] for a in range(9)], dtype=np.int64)
        mul = np.array([[mu(a, b) for b in range(9)] for a in range(9)], dtype=np.int64)
    neg = np.array([int(np.where(add[a] == 0)[0][0]) for a in range(q)])
    inv = {a: int(np.where(mul[a] == 1)[0][0]) for a in range(1, q)}
    return add, mul, neg, inv

def main():
    q = int(sys.argv[1]); n = q + 1; INF = q
    add, mul, neg, inv = field(q)
    sub = lambda a, b: add[a, neg[b]]
    # Lagrange-Koeffizienten: f(p4) = sum_k lam_k f(p_k), fuer endliche Punkte;
    # Punkt INF liefert den Leitkoeffizienten c = sum_k f(p_k) / prod_{l!=k}(p_k - p_l).
    def coeffs(S):
        p = list(S[:3]); x = S[3]
        lam = []
        if INF not in S:
            for kk in range(3):
                num, den = 1, 1
                for l in range(3):
                    if l != kk:
                        num = mul[num, sub(x, p[l])]; den = mul[den, sub(p[kk], p[l])]
                lam.append(mul[num, inv[den]])
            return p, x, lam
        # INF ist einer der vier Punkte: ordne so, dass INF unter den ersten drei liegt
        # und schreibe f = c t^2 + (Grad <= 1); Interpolation auf den zwei endlichen
        # Stuetzstellen plus Leitkoeffizient.
        fin = [s for s in S if s != INF]
        a1, a2, x = fin[0], fin[1], fin[2]
        # f(x) = c (x - a1)(x - a2) + [f(a1) (x - a2) - f(a2) (x - a1)] / (a1 - a2)
        d12 = inv[sub(a1, a2)]
        l_inf = mul[sub(x, a1), sub(x, a2)]
        l_a1 = mul[sub(x, a2), d12]
        l_a2 = mul[neg[sub(x, a1)], d12]
        return [a1, a2, INF], x, [l_a1, l_a2, l_inf]
    free = list(range(0, n - 3))  # w = 0 auf den Positionen n-3, n-2, n-1
    tot = q ** len(free)
    idx = np.arange(tot, dtype=np.int64)
    W = np.zeros((tot, n), dtype=np.int64)
    t = idx.copy()
    for pos in free:
        W[:, pos] = t % q; t //= q
    m = np.zeros(tot, dtype=np.int64)
    for S in itertools.combinations(range(n), 4):
        p, x, lam = coeffs(S)
        val = np.zeros(tot, dtype=np.int64)
        for pk, lk in zip(p, lam):
            val = add[val, mul[lk, W[:, pk]]]
        m += (val == W[:, x])
    h = np.bincount(m)
    print(f"q={q}  C(q+1,4)={len(list(itertools.combinations(range(n), 4)))}  Nebenklassen={tot}")
    for v in range(len(h)):
        if h[v]: print(f"  m={v:3d} : {h[v]} Nebenklassen")
    nz = [v for v in range(len(h)) if h[v] and v < len(list(itertools.combinations(range(n), 4)))]
    print(f"  mu({q}) = {min(nz)}")

if __name__ == '__main__':
    main()
