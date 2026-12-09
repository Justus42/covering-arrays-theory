"""Abnahme KORRELATION-MESSUNG (Claude Code, PR #308) -- eigener Pruefcode, Claude 09.12.2026.

Unabhaengig vom Liefercode: eta_eps, K2 (a), (b), (c) fuer eps in {1/4, 1/3, 1/2} und schwere Flaechen,
K3-Budget nd - P1 und Sum D_F, K4 Hochtyp-Zellen, an CA(340;4,6,4) und CA(4250;5,7,5).
Aufruf: python3 abnahme_korrelation_check.py <ca-tools/table/arrays>
"""
import sys, os, itertools
from fractions import Fraction as Fr
from collections import Counter, defaultdict
from math import comb

def run(q, path):
    S = {tuple(int(x) for x in l.split()) for l in open(path) if l.strip()}
    n = q + 2; B = q ** q; d = len(S) - B; J = comb(n, 2)
    proj = [Counter(tuple(p[k] for k in range(n) if k != r) for p in S) for r in range(n)]
    P1 = sum(len(c) for c in proj) - n * B
    def r_(x, r): return proj[r][tuple(x[k] for k in range(n) if k != r)]
    F = defaultdict(list)
    for p in S:
        for i, j in itertools.combinations(range(n), 2):
            F[(i, j, tuple(p[k] for k in range(n) if k not in (i, j)))].append((p[i], p[j]))
    tcache = {}
    def t(x):
        if x not in tcache: tcache[x] = sum(1 for r in range(n) if r_(x, r) > 0)
        return tcache[x]
    def full(i, j, rest, a, b):
        x = [0] * n
        for k, v in zip([k for k in range(n) if k not in (i, j)], rest): x[k] = v
        x[i] = a; x[j] = b; return tuple(x)
    info = {}
    for (i, j, rest), pts in F.items():
        m = len(pts)
        if m < 2: continue
        A = {a for a, _ in pts}; Bp = {b for _, b in pts}; ps = set(pts)
        v = sum((Fr(2, t(full(i, j, rest, a, b))) for a in A for b in Bp if (a, b) not in ps), Fr(0))
        info[(i, j, rest)] = (m, A, Bp, v)
    out = {}
    classes = {}
    for eps in (Fr(1, 4), Fr(1, 3), Fr(1, 2)):
        val = {K for K, (m, A, Bp, v) in info.items() if v >= eps * q * (m - 1)}
        out[f"eta {eps}"] = Fr(sum(info[K][0] - 1 for K in val), J * d)
        classes[str(eps)] = val
    classes["H"] = {K for K, (m, A, Bp, v) in info.items() if m >= 3}
    # K2: c(x) fuer alle x nicht in S
    cnt = {name: Counter() for name in classes}
    for name, fam in classes.items():
        for K in fam:
            i, j, rest = K; m, A, Bp, v = info[K]
            for a in range(q):
                if a in A: continue
                for b in range(q):
                    if b in Bp: continue
                    cnt[name][full(i, j, rest, a, b)] += 1
    nonS = [x for x in itertools.product(range(q), repeat=n) if x not in S]
    W = sum(max(t(x) - 1, 0) for x in nonS)
    for name in classes:
        a_ = Fr(sum(max(t(x) - 1, 0) * cnt[name][x] for x in nonS), W)
        b_ = Fr(sum(cnt[name][x] for x in nonS), len(nonS))
        out[f"K2 {name}: (a), (b), (c)"] = (round(float(a_), 3), round(float(b_), 3), round(float(a_ / b_), 3) if b_ else None)
    # K3
    out["K3 Budget nd - P1"] = n * d - P1
    for name in ("1/4", "1/2", "H"):
        D = 0
        for K in classes[name]:
            i, j, rest = K; m, A, Bp, v = info[K]
            for a in range(q):
                if a in A: continue
                for b in range(q):
                    if b in Bp: continue
                    x = full(i, j, rest, a, b)
                    D += sum(max(r_(x, r) - 1, 0) for r in range(n) if r not in (i, j))
        out[f"K3 Sum D_F {name}"] = D
    # K4
    out["K4 Hochtyp (t >= q/2)"] = sum(1 for x in nonS if 2 * t(x) >= q)
    return out

base = sys.argv[1]
for q, fn in ((4, "CA_340_4_6_4.txt"), (5, "CA_4250_5_7_5.txt")):
    for k, v in run(q, os.path.join(base, fn)).items():
        print(f"q={q} {k}: {v}")
