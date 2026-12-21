#!/usr/bin/env python3
"""check_satz_b.py -- Kontrollrechnung zu Satz B an einem konkreten CA(N; 4, 7, 5).

Testarray: RS-Code [6,4] ueber F_5 (Positionen F_5 u {inf}, Grad <= 3), 7. Spalte
(a0 + 2 a1 + a2 a3) mod 5, dann gierig Zeilen fuer fehlende 4-Tupel ergaenzt.
Geprueft wird fuer jedes Spaltenpaar (i, j) und jedes exakte Symbolpaar (a, b):
  (K1) W_ab hat q^2 Zeilen und ist auf den uebrigen q Spalten ein OA(q^2; 2, q, q);
  (K2) |Bad1| <= C(q,3) e_a und |Bad2| <= C(q,3) e'_b;
  (K3) fuer jede 4-Menge S der uebrigen Spalten haben W u Good1 u Good2 hoechstens
       q^3 verschiedene S-Tupel (Segre-Schritt: alles quadratisch);
  (K4) N >= q^4 + (q-1) q^2 + e_a + e'_b - |Bad1| - |Bad2|  (Zwischenungleichung).
Schreibt das Testarray nach argv[1] (fuer die beiden Verifier).
--raw: keine Ergaenzung (kein CA); geprueft werden nur K1 und K3 an den Fasern,
die auf den uebrigen Spalten ein OA(q^2; 2, q, q) bilden (Segre-Schritt allein).
"""
import sys, itertools
from math import comb
from collections import Counter
q = 5; k = q + 2
SEVENTH = (lambda c: (c[0] + 2 * c[1] + c[2] * c[3]) % q) if '--lin' not in sys.argv else (lambda c: (c[1] + c[2]) % q)
def rs():
    rows = []
    for c in itertools.product(range(q), repeat=4):
        w = [sum(c[i] * pow(x, i, q) for i in range(4)) % q for x in range(q)] + [c[3]]
        w.append(SEVENTH(c))
        rows.append(tuple(w))
    return rows
A = rs()
sets4 = list(itertools.combinations(range(k), 4))
def missing(A):
    cov = {S: set(tuple(w[i] for i in S) for w in A) for S in sets4}
    return {(S, tau) for S in sets4 for tau in itertools.product(range(q), repeat=4) if tau not in cov[S]}
RAW = '--raw' in sys.argv
M = set() if RAW else missing(A)
while M:
    S, tau = min(M)
    best, bestgain = None, -1
    # fuelle die uebrigen Spalten gierig
    w = [None] * k
    for i, v in zip(S, tau): w[i] = v
    for col in range(k):
        if w[col] is not None: continue
        gains = []
        for v in range(q):
            w[col] = v
            g = sum(1 for (S2, t2) in M if all(w[i] is None or w[i] == t2[S2.index(i)] for i in S2) and col in S2)
            gains.append((g, -v))
        w[col] = -max(gains)[1]
    w = tuple(w); A.append(w)
    M = {(S2, t2) for (S2, t2) in M if tuple(w[i] for i in S2) != t2}
N = len(A); d = N - q ** 4
with open(sys.argv[1], 'w') as f:
    for w in A: f.write(' '.join(map(str, w)) + '\n')
print(f"Testarray: N = {N}, d = {d}")
ok_all = True; n_checked = 0; n_k1 = 0
for i, j in itertools.permutations(range(k), 2):
    P = [c for c in range(k) if c not in (i, j)]
    cnt_i = Counter(w[i] for w in A); cnt_j = Counter(w[j] for w in A)
    for a, b in itertools.product(range(q), repeat=2):
        W = [w for w in A if w[i] == a and w[j] == b]
        if len(W) != q * q: continue
        n_checked += 1
        k1 = all(len(set((w[p1], w[p2]) for w in W)) == q * q for p1, p2 in itertools.combinations(P, 2))
        if RAW and not k1: continue   # Rohmodus: nur Fasern, die ein OA(q^2;2,q,q) sind
        n_k1 += 1
        e_a, e_b = cnt_i[a] - q ** 3, cnt_j[b] - q ** 3
        def bad(c): return any(sum(1 for p in P if c[p] == w[p]) >= 3 for w in W)
        F1 = [c for c in A if c[i] == a and c[j] != b]
        F2 = [c for c in A if c[j] == b and c[i] != a]
        B1 = [c for c in F1 if bad(c)]; B2 = [c for c in F2 if bad(c)]
        k2 = RAW or (len(B1) <= comb(q, 3) * e_a and len(B2) <= comb(q, 3) * e_b)
        good = W + [c for c in F1 if not bad(c)] + [c for c in F2 if not bad(c)]
        k3 = all(len(set(tuple(c[p] for p in S) for c in good)) <= q ** 3 for S in itertools.combinations(P, 4))
        k4 = RAW or N >= q ** 4 + (q - 1) * q * q + e_a + e_b - len(B1) - len(B2)
        if not (k1 and k2 and k3 and k4):
            ok_all = False
            print("VERLETZT", i, j, a, b, k1, k2, k3, k4)
print(f"Modus {'roh' if RAW else 'CA'}: geprueft: {n_checked} exakte Fasern (alle Spaltenpaare), davon mit K1 voll geprueft: {n_k1}, alle Kontrollen K1-K4: {ok_all}")
