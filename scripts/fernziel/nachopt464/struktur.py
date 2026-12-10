#!/usr/bin/env python3
"""struktur.py - face statistics of an array S in [q]^n with t = n - 2 (here q = 4, n = 6).
A face F of orientation {i,j}: the other n-2 coordinates fixed. m_F = |S cap F|, a_F, b_F
the numbers of distinct values on axes i, j. Full: m_F = a_F = b_F = q. Heavy: m_F >= 3.
Also: rows by number of t-tuples they cover alone. Usage: struktur.py array.txt q"""
import sys, itertools
from collections import Counter
A = [tuple(map(int, l.split())) for l in open(sys.argv[1]) if l.strip()]
q = int(sys.argv[2]); n = len(A[0]); N = len(A); J = n * (n - 1) // 2
print("N=%d n=%d q=%d d=N-q^(n-2)=%d J=%d" % (N, n, q, N - q ** (n - 2), J))
tot_excess = 0; nfull = 0; heavy = {}; mdist = Counter(); empty = 0
for i, j in itertools.combinations(range(n), 2):
    rest = [c for c in range(n) if c not in (i, j)]
    F = {}
    for r in A:
        F.setdefault(tuple(r[c] for c in rest), []).append((r[i], r[j]))
    empty += q ** (n - 2) - len(F)
    h = 0
    for pts in F.values():
        m = len(pts); mdist[m] += 1; tot_excess += m - 1
        a = len({x for x, _ in pts}); b = len({y for _, y in pts})
        if m == a == b == q: nfull += 1
        if m >= 3: h += 1
    heavy[(i, j)] = h
print("empty faces (uncovered t-tuples): %d" % empty)
print("sum (m_F - 1) = %d, J*d = %d" % (tot_excess, J * (N - q ** (n - 2))))
print("m_F distribution: %s" % dict(sorted(mdist.items())))
print("full faces N_v = %d" % nfull)
print("heavy faces (m_F>=3) per orientation: %s" % " ".join("%d%d:%d" % (i, j, h) for (i, j), h in heavy.items()))
print("heavy faces total = %d" % sum(heavy.values()))
cnt = Counter()
for r in A:
    for s in itertools.combinations(range(n), n - 2): cnt[(s, tuple(r[c] for c in s))] += 1
uc = Counter(sum(1 for s in itertools.combinations(range(n), n - 2) if cnt[(s, tuple(r[c] for c in s))] == 1) for r in A)
print("rows by number of tuples covered alone: %s" % dict(sorted(uc.items())))
print("duplicate rows: %d" % (N - len(set(A))))
# NCK-free entries: entry (r, c) whose every t-tuple (column sets through c) is covered at least twice
sets = list(itertools.combinations(range(n), n - 2))
free = [sum(1 for c in range(n) if all(cnt[(s, tuple(r[x] for x in s))] >= 2 for s in sets if c in s)) for r in A]
print("NCK-free entries (single, not jointly): %d of %d; rows by free entries: %s" % (sum(free), N * n, dict(sorted(Counter(free).items()))))
