"""Literal F_7 checks of the norm-circle lemma (Normmengen) used by tri.cpp / independent.cpp.

Part 1, V/L_i = K^2 = F_7^4, T = diag(t,-t) (dominant generator in K-coordinates of the alternative carrier):
  every 2-dim F_7 subspace W of K^2 is classified; T-invariant non-K subspaces are exactly the
  graphs y = c*conj(x); their K-point set is the circle N(z) = N(c); conversely a non-K subspace
  whose K-points form a circle w.r.t. the axes 0, inf is T-invariant.  For every U the set
  axes + K-lines(N in U) + D-lines(N not in U) partitions the 2400 nonzero vectors.
Part 2, V = K^3 = F_7^6: random T-invariant images lifted to non-K-linear L_u; the K-points of L_u,
  projected from i = <e1>, form the circle of the same norm w.r.t. the pulled-back axes.
"""
import itertools, random
P = 7
def add(x, y): return ((x[0]+y[0]) % P, (x[1]+y[1]) % P)
def neg(x): return ((-x[0]) % P, (-x[1]) % P)
def mul(x, y): return ((x[0]*y[0]+3*x[1]*y[1]) % P, (x[0]*y[1]+x[1]*y[0]) % P)
def conj(x): return (x[0], (-x[1]) % P)
def norm(x): return (x[0]*x[0]-3*x[1]*x[1]) % P
K = [(a, b) for b in range(P) for a in range(P)]
Z, ONE, T_ = (0, 0), (1, 0), (0, 1)
def inv(x):
    for y in K:
        if mul(x, y) == ONE: return y
    raise ValueError
INV = {x: inv(x) for x in K if x != Z}
def div(x, y): return mul(x, INV[y])
def slope(v):  # K-point of a nonzero vector (x,y) in K^2: y/x or 'inf'
    x, y = v
    return 'inf' if x == Z else div(y, x)
def vec_of(c):  # F_7^4 coordinates
    return c
def _unused_span2(u, v):  # all F_7 combinations of two vectors in K^2
    out = set()
    for a in range(P):
        for b in range(P):
            w = tuple(add(mul((a, 0), u[t]), mul((b, 0), v[t])) for t in range(2))
            out.add(w)
    return frozenset(out)
NZ = [(x, y) for x in K for y in K if (x, y) != (Z, Z)]
assert len(NZ) == 2400
subs = set()
def tok(v4): return ((v4[0], v4[1]), (v4[2], v4[3]))
for piv in itertools.combinations(range(4), 2):
    free0 = [c for c in range(4) if c > piv[0] and c != piv[1]]
    free1 = [c for c in range(4) if c > piv[1]]
    for f0 in itertools.product(range(P), repeat=len(free0)):
        for f1 in itertools.product(range(P), repeat=len(free1)):
            r0 = [0]*4; r1 = [0]*4
            r0[piv[0]] = 1; r1[piv[1]] = 1
            for c, val in zip(free0, f0): r0[c] = val
            for c, val in zip(free1, f1): r1[c] = val
            S = frozenset(tok([(a*r0[t]+b*r1[t]) % P for t in range(4)]) for a in range(P) for b in range(P))
            subs.add(S)
assert len(subs) == 2850, len(subs)
def Tmap(w): return (mul(T_, w[0]), mul(neg(T_), w[1]))
def isK(S): return all((mul(T_, w[0]), mul(T_, w[1])) in S for w in S)
def isT(S): return all(Tmap(w) in S for w in S)
cnt = {'K': 0, 'Dnonaxis': 0, 'circle_nonK': 0}
circles_by_norm = {n: 0 for n in range(1, 7)}
for S in subs:
    pts = {slope(w) for w in S if w != (Z, Z)}
    k, t = isK(S), isT(S)
    if k:
        cnt['K'] += 1; assert len(pts) == 1
        continue
    assert len(pts) == 8
    circ = all(p != 'inf' and p != Z for p in pts) and len({norm(p) for p in pts}) == 1
    if circ: cnt['circle_nonK'] += 1
    assert circ == t, "T-invariance <=> K-points form a circle w.r.t. the axes"
    if t:
        cnt['Dnonaxis'] += 1
        n = norm(next(iter(pts)))
        circles_by_norm[n] += 1
        # explicit graph form y = c conj(x) with N(c) = n
        cs = {div(w[1], conj(w[0])) for w in S if w[0] != Z}
        assert len(cs) == 1 and norm(next(iter(cs))) == n
print("subspaces", len(subs), "K-lines", cnt['K'], "T-invariant non-K", cnt['Dnonaxis'],
      "non-K with circle K-points", cnt['circle_nonK'], "per norm", [circles_by_norm[n] for n in range(1, 7)])
assert cnt['K'] == 50 and cnt['Dnonaxis'] == 48 and all(v == 8 for v in circles_by_norm.values())
# Andre spreads for every U: axes + K-lines with N in U + D-lines with N not in U
Klines = {}
for z in K:
    if z == Z: continue
    Klines[z] = frozenset((x, mul(z, x)) for x in K)
Dlines = {c: frozenset((x, mul(c, conj(x))) for x in K) for c in K if c != Z}
axes = [frozenset((x, Z) for x in K), frozenset((Z, y) for y in K)]
nspreads = 0
for r in (2, 3):
    for U in itertools.combinations(range(1, 7), r):
        comps = axes + [Klines[z] for z in Klines if norm(z) in U] + [Dlines[c] for c in Dlines if norm(c) not in U]
        assert len(comps) == 50
        cover = {}
        for S in comps:
            for w in S:
                if w != (Z, Z):
                    assert w not in cover
                    cover[w] = 1
        assert len(cover) == 2400
        nspreads += 1
print("Andre spreads checked (|U|=2,3):", nspreads, "all partition 2400 vectors")

# Part 2: literal lift to K^3 = F_7^6
random.seed(20261231)
def matmul2(A, B):
    return [[add(mul(A[r][0], B[0][c]), mul(A[r][1], B[1][c])) for c in range(2)] for r in range(2)]
def matvec2(A, v): return (add(mul(A[0][0], v[0]), mul(A[0][1], v[1])), add(mul(A[1][0], v[0]), mul(A[1][1], v[1])))
def inv2(A):
    d = add(mul(A[0][0], A[1][1]), neg(mul(A[0][1], A[1][0])))
    di = INV[d]
    return [[mul(A[1][1], di), mul(neg(A[0][1]), di)], [mul(neg(A[1][0]), di), mul(A[0][0], di)]]
def cr_norm(ax1, ax2, z):  # norm of cross ratio class of direction z w.r.t. axes, ref fixed by caller
    pass
def hom_slope(v):  # direction (y:z) of a vector in K^2 as homogeneous pair
    return v
def pt(v):
    a, b = v
    if a == Z: return 'inf'
    return div(b, a)
def det2(u, v): return add(mul(u[0], v[1]), neg(mul(u[1], v[0])))
checks = 0
for trial in range(400):
    while True:
        g = [[random.choice(K) for _ in range(2)] for _ in range(2)]
        if det2(g[0], g[1]) != Z: break
    gi = inv2(g)
    # T' = g diag(t,-t) g^-1 on V/L_i; eigenvectors g e1, g e2
    e1 = (g[0][0], g[1][0]); e2 = (g[0][1], g[1][1])
    # a D-line in eigen-coordinates: y = c conj(x); image W = g * {(x, c conj x)}
    c = random.choice([x for x in K if x != Z]); n = norm(c)
    W = [matvec2(g, (x, mul(c, conj(x)))) for x in K]
    # lift: L_u = {(lam(w), w)} with lam F_7-linear W -> K, random on an F_7 basis of W
    b1 = matvec2(g, (ONE, mul(c, conj(ONE)))); b2 = matvec2(g, (T_, mul(c, conj(T_))))
    l1, l2 = random.choice(K), random.choice(K)
    L = []
    for a in range(P):
        for b in range(P):
            w = (add(mul((a, 0), b1[0]), mul((b, 0), b2[0])), add(mul((a, 0), b1[1]), mul((b, 0), b2[1])))
            lam = add(mul((a, 0), l1), mul((b, 0), l2))
            L.append((lam, w[0], w[1]))
    # L_u not K-linear and its K-span does not contain e1 (i not on l_u): automatic since image W is not a K-line
    kpts = set()
    for v in L:
        if v == (Z, Z, Z): continue
        # normalise K-point
        f = next(x for x in v if x != Z); fi = INV[f]
        kpts.add(tuple(mul(x, fi) for x in v))
    assert len(kpts) == 8
    # project from i = <e1>: direction (y:z); compare with axes e1,e2 via coordinates in eigenbasis
    norms = set()
    for q in kpts:
        d = matvec2(gi, (q[1], q[2]))  # eigen-coordinates
        assert d[0] != Z and d[1] != Z  # not an axis
        norms.add(norm(div(d[1], d[0])))
    assert norms == {n}
    checks += 1
print("lifted non-K-linear L_u checked:", checks, "projected K-points = circle of the D-norm")
print("normmengen OK")
