"""Gegenlese Opus, Teil 2 (vermutet): groesste koplanare Teilmenge der Kappenpunkte [l_t : a_t] in PG(3,9)
fuer die 35 dh-Reste (Dots DH7-Liste) und den letzten Neuner. Eigene F9-Arithmetik (a+3b, i^2=-1)."""
import sys
from itertools import combinations
def f9(a, b):  # (a0 + a1 i)(b0 + b1 i), i^2 = -1
    a0, a1, b0, b1 = a % 3, a // 3, b % 3, b // 3
    return (a0 * b0 - a1 * b1) % 3 + 3 * ((a0 * b1 + a1 * b0) % 3)
def ad(a, b): return (a % 3 + b % 3) % 3 + 3 * ((a // 3 + b // 3) % 3)
def ng(a): return (-(a % 3)) % 3 + 3 * ((-(a // 3)) % 3)
INV = {a: next(b for b in range(1, 9) if f9(a, b) == 1) for a in range(1, 9)}
def rank(rows):
    M = [list(r) for r in rows]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; iv = INV[M[r][c]]; M[r] = [f9(x, iv) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [ad(x, ng(f9(f, y))) for x, y in zip(M[i], M[r])]
        r += 1
    return r
def pts(r1, r2, extra=()):
    off = [(0, 0), (0, 0)] + [(int(a), int(b)) for a, b in zip(r1, r2)] + list(extra)
    P = []
    for t, (a1, a2) in enumerate(off):
        l = (1, 0) if t == 9 else (ng(t), 1)
        P.append((l[0], l[1], a1, a2))
    return P
def maxplanar(P):
    best = 3
    for T in combinations(range(len(P)), 3):
        if rank([P[i] for i in T]) < 3: return -1  # keine Kappe
        k = sum(1 for j in range(len(P)) if rank([P[i] for i in T] + [P[j]]) == 3)
        best = max(best, k)
    return best
stat = {}
for line in open(sys.argv[1]):
    w = line.split()
    if not w or w[0] != 'DH7': continue
    m = maxplanar(pts(w[2], w[3])); rk = int(w[4].split('=')[1])
    stat.setdefault(rk, []).append(m)
for rk in sorted(stat): print(f"dh-Reste Rang {rk}: groesste koplanare Teilmenge (Anzahl Kappenpunkte):", sorted(stat[rk]))
P9 = pts("10615", "01462", [(6, 3), (6, 8)])
print("Neuner 52871: groesste koplanare Teilmenge", maxplanar(P9))
# Zehnte Richtung (inf): welche Offsets machen aus dem Neuner einen 10-Bogen (keine vier Punkte koplanar)?
def is_arc(P):
    return all(rank([P[i] for i in Q]) == 4 for Q in combinations(range(len(P)), 4))
arcs = [(x, y) for x in range(9) for y in range(9) if is_arc(P9 + [((1, 0, x, y))])]
print("Neuner 52871 + Richtung inf: 10-Boegen fuer Offsets", arcs)
