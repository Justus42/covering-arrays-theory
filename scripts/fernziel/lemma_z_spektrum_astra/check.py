"""Small exact checks for the spectral and quotient arguments. No solver."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from boxes import boxes, collisions, planes

ROOT = Path(__file__).resolve().parents[3]


def proj(x, drop):
    return tuple(a for i, a in enumerate(x) if i not in drop)


def spectrum(q, S):
    # A[z] is the squared L2 norm (SUM, not mean) at z missing coordinates.
    # Recover it from sums of norms of averaging projections of each order.
    n = q+2
    A = []
    for r in range(n+1):
        m = 0
        for drop in combinations(range(n), r):
            c = Counter(proj(x, drop) for x in S)
            m += sum(v*v for v in c.values())
        A.append(F(m, q**r))
    for r in reversed(range(n+1)):
        A[r] -= sum(comb(z, r)*A[z] for z in range(r+1, n+1))
    assert min(A) >= 0 and sum(A) == len(S)
    return A


def check(q, S, name):
    n = q+2
    B = q**q
    V = q*q*B
    N = len(S)
    d = N-B
    assert len(set(S)) == N and all(len(x) == n and min(x) >= 0 and max(x) < q for x in S)
    A = spectrum(q, S)
    assert A[n] == F(N*N, V)
    h = Counter(S)
    for x in S:
        for i in range(n):
            for t in range(q):
                if x[i] != t:
                    h[x[:i]+(t,)+x[i+1:]] += 1
    assert all(h[x] == 1 for x in S)
    pairs = list(combinations(range(n), 2))
    occ = {ij: Counter(proj(x, ij) for x in S) for ij in pairs}
    assert all(len(table) == B for table in occ.values())
    P = sum(m*(m-1) for table in occ.values() for m in table.values())
    assert P == sum(comb(k, 2) for k in h.values())
    L = (q-1)*B + (q*q+q-1)*d
    assert sum(h.values())-V == L
    assert sum((k-1)**2 for k in h.values()) + V-len(h) == 2*P-L
    M = sum((z-1)*A[z] for z in range(n))
    assert M == F(2*N, q)-(n-1)*A[n]
    T = sum((z-1)*(z-2)*A[z] for z in range(n))
    assert q*q*T == 2*P-L-F(L*L, V)+(2*q-q*q)*M-N+A[n]
    R = F(q*q, B)*sum(comb(z, 2)*A[z] for z in range(3, n))
    assert R <= F(3*q*q, 2*B)*T
    # Direct pure-top projection: successively subtract all line means.
    direct = F(0)
    active = {ij: Counter() for ij in pairs}
    num = mass = slack = 0
    for triple in combinations(range(n), 3):
        cubes = Counter(proj(x, triple) for x in S)
        for u, count in cubes.items():
            k = count-q
            assert k >= 0
            if not k:
                continue
            sizes = {}
            for i in triple:
                ij = tuple(j for j in triple if i != j)
                slot = i-sum(j < i for j in ij)
                sizes[ij] = {u[:slot]+(v,)+u[slot:] : occ[ij][u[:slot]+(v,)+u[slot:]]
                             for v in range(q)}
                assert sum(m-1 for m in sizes[ij].values()) == k
            # One multiple face per orientation, with small k finite tolerance.
            if not all(max(row.values()) == k+1 for row in sizes.values()):
                continue
            num += 1
            mass += 3*k
            for ij in sizes:
                active[ij].update(sizes[ij].keys())
            # Directly count words outside the three heads.
            heads = {ij: max(row, key=row.get) for ij, row in sizes.items()}
            missed = 0
            for t in product(range(q), repeat=3):
                if any(t[a] == heads[tuple(j for j in triple if j != i)][i-a]
                       for a, i in enumerate(triple)):
                    continue
                it = iter(u)
                x = tuple(t[triple.index(i)] if i in triple else next(it) for i in range(n))
                missed += x in S
            assert missed <= q-2*k
            slack += missed
    norm = pairing = 0
    for ij, table in occ.items():
        w = {u: m-1 for u, m in table.items()}
        for i in range(q):
            sums = Counter()
            for u, a in w.items():
                sums[u[:i]+u[i+1:]] += a
            w = {u: q*a-sums[u[:i]+u[i+1:]] for u, a in w.items()}
        for u, m in table.items():
            score = active[ij][u]
            norm += score*score
            pairing += (m-1)*score
        assert sum(w[u]*c for u, c in active[ij].items()) == 0
        direct += F(sum(((m-1)*B-w[u])**2 for u, m in table.items()), B**3)
    assert pairing == mass
    assert direct == R + comb(n, 2)*F(d*d, B*B)
    assert F(mass, B)**2 <= direct * F(norm, B)
    print(f"{name} q={q} N={N} P={P} L={L} T={T} R={R}")
    print(f"  cubes={num} missed={slack} pairing={F(mass,B)} norm={F(norm,B)} residual={direct}")


def split():
    # F_2^3 x F_2^3. A pair of three-bit vectors is encoded by six bits.
    a = [1, 2, 3, 4, 5, 6]
    b = [6, 5, 2, 3, 4, 1]
    sub = [[0, i << 3, j, (i << 3) ^ j] for i, j in zip(a, b)]
    W = {61, 28, 16, 47, 1, 11, 50, 36, 23}
    U = set(range(64))
    for direction in sub:
        assert len({x ^ u for x in W for u in direction}) == 4*len(W)
    tests = 0
    for j in range(6):
        for k in range(6):
            if k == j:
                continue
            H = {x ^ y for x in sub[j] for y in sub[k]}
            pi = {x: min(x ^ h for h in H) for x in U}
            counts = Counter(pi[x] for x in W)
            assert len(counts) == 4 and min(counts.values()) >= 1
            for i in range(6):
                if i == j or a[i] not in {a[k], a[j]^a[k]}:
                    continue
                G = {x ^ y for x in sub[j] for y in sub[i]}
                for x in U:
                    group = {x ^ y for y in G}
                    assert len({pi[y] for y in group}) <= 2
                    f = Counter(pi[y] for y in W & group)
                    assert max(f.values()) <= 2 or len({pi[y] for y in group}) == 1
                    tests += 1
    S = []
    for x in product(range(4), repeat=6):
        z = 0
        for i, t in enumerate(x):
            z ^= sub[i][t]
        if z in W:
            S.append(x)
    assert len(S) == 576
    print(f"split: W={len(W)} projected coset tests={tests}")
    return S


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for q, path in [(3, "scripts/fernziel/lemma_z_kd/hint/q3_N33_S.txt"),
                    (4, "scripts/fernziel/konstruktiv464/out/best_fam2_d3n0_B43_344.txt"),
                    (5, "results/phase7/CA_4250_5_7_5.txt")]:
        words = {tuple(map(int, row.split())) for row in (ROOT/path).read_text().splitlines()}
        check(q, words, "repo")
        boxes(q, words)
        if q == 4:
            boxes(q, words, True)
            collisions(2, 2, words)
    words = set(split())
    check(4, words, "split")
    boxes(4, words, True, full=True)
    collisions(2, 2, words)
    # A symbol transposition preserves blocking, but may break these fibers.
    twisted = {((2, 1, 0, 3)[x[0]],)+x[1:] for x in words}
    print("twisted split")
    boxes(4, twisted, True)
    collisions(2, 2, twisted)
    planes()
