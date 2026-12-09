"""Abnahme KOMPLEMENT-GLOBAL (ChatGPT) -- eigener Pruefcode, Claude 09.12.2026.

1. K2 (q = 3, 4): Sum_F W_F / (J d) = q^2 (Extremfall W2), alle Flaechen schwer, V leer.
2. Beispiel (a) 'two' (q = 3, 4): Nullpunkt hat t = 2 und c(0) = C(q,2).
3. Leere der globalen Ungleichung: je schwerer Flaeche l_F <= q m_F (a_F + b_F - 2).
4. Neue Kenngroesse e_bar = X/(J d) und s_bar an CA(340;4,6,4), CA(4250;5,7,5) und Schranke K3.
Aufruf: python3 abnahme_komplement_global_check.py <ca-tools/table/arrays>
"""
import sys, os, itertools
from fractions import Fraction as Fr
from collections import defaultdict, Counter
from math import comb

def faces(S, n):
    F = defaultdict(list)
    for p in S:
        for i, j in itertools.combinations(range(n), 2):
            F[(i, j, tuple(p[k] for k in range(n) if k not in (i, j)))].append((p[i], p[j]))
    return F

def wall_sum(q, S):
    n = q + 2; F = faces(S, n); J = comb(n, 2); d = len(S) - q ** q
    W = 0; vac = True
    for (i, j, rest), pts in F.items():
        m = len(pts)
        if m < 3: continue
        A = {x for x, _ in pts}; Bp = {y for _, y in pts}; a, b = len(A), len(Bp)
        l = q * (q - 1) - (q - a) * (q - b)
        if l > q * m * (a + b - 2): vac = False
        for idx in range(len(rest)):
            for val in range(q):
                if val == rest[idx]: continue
                r2 = list(rest); r2[idx] = val
                W += sum(1 for (x, y) in F.get((i, j, tuple(r2)), []) if x in A or y in Bp)
    return W, J * d, vac

def ebar(q, S):
    n = q + 2; F = faces(S, n); J = comb(n, 2); d = len(S) - q ** q
    X = 0; sm = 0
    for pts in F.values():
        m = len(pts); a = len({x for x, _ in pts}); b = len({y for _, y in pts})
        X += a * b - m
        if m >= 2: sm += (m - 1) * min(a, b)
    e = Fr(X, J * d); s = Fr(sm, J * d)
    bound = Fr(q * q * (q - 1)) / (q + 1 + J * e)
    return d, e, s, bound, Fr(d, q ** (q - 2))

for q in (3, 4):
    n = q + 2
    K2 = {p for p in itertools.product(range(q), repeat=n) if sum(p) % q == 0}
    W, Jd, vac = wall_sum(q, K2)
    print(f"K2 q={q}: Sum W = {W}, Jd = {Jd}, Verhaeltnis = {Fr(W, Jd)} (q^2 = {q*q}), leer: {vac}")
    U = list(itertools.product(range(q), repeat=n))
    two = {p for p in U if sum(v != 0 for v in p) >= 2 or (sum(v != 0 for v in p) == 1 and (p[0] != 0 or p[1] != 0))}
    F = faces(two, n); zero = (0,) * n
    occ = [any(tuple(zero[:k] + (v,) + zero[k+1:]) in two for v in range(q)) for k in range(n)]
    c0 = 0
    for i, j in itertools.combinations(range(n), 2):
        pts = F[(i, j, tuple(0 for k in range(n) if k not in (i, j)))]
        A = {x for x, _ in pts}; Bp = {y for _, y in pts}
        if len(pts) >= 3 and 0 not in A and 0 not in Bp: c0 += 1
    print(f"Beispiel two q={q}: t(0) = {sum(occ)}, c(0) = {c0}, C(q,2) = {comb(q,2)}")

base = sys.argv[1]
for q, fn in ((4, "CA_340_4_6_4.txt"), (5, "CA_4250_5_7_5.txt")):
    S = {tuple(int(x) for x in l.split()) for l in open(os.path.join(base, fn)) if l.strip()}
    d, e, s, bound, ratio = ebar(q, S)
    print(f"Array q={q}: d = {d}, e_bar = {e} = {float(e):.4f} (q/2 = {q/2}), s_bar = {float(s):.4f}, "
          f"K3-Schranke d/q^(q-2) >= {float(bound):.4f}, tatsaechlich {float(ratio):.4f}")
    W, Jd, vac = wall_sum(q, S)
    print(f"  Leere je schwerer Flaeche (l_F <= q m (a+b-2)): {vac}")
