"""Arithmetic of the mixed Andre closure (b = 15..19) and the conic control.

1. Minimal numbers of low-alternative passing stars (Nachtrag 404 sec. 3.2/3.3, recomputed).
2. Outer counting against the three-centre bound N3 <= 8 (tri.cpp / independent.cpp).
3. SSS avoidance threshold (at most 8 further block points on one circle).
4. Saturated position s = 13, b = 17.
5. Conic control: 15 points of a conic over a Sigma-set are 15 pencil centres; the pure
   arc condition alone cannot exclude anything (why the outer points are needed).
"""
import itertools
N3 = 8      # non-SSS maximum, tri.cpp and independent.cpp
NSSS = 28   # SSS maximum (local data only)
print("1. minimal low-alternative passing stars")
mins = {}
# b = 15: t >= 12 passing, x high-passing, 10x + 2(t-x) <= 34
best = None
for t in range(12, 16):
    for x in range(0, t + 1):
        if 10 * x + 2 * (t - x) <= 34:
            l = t - x
            best = l if best is None else min(best, l)
mins[15] = best
for b in range(16, 20):
    mins[b] = min(l for l in range(0, b + 1) if (b - l) * (25 - b) + l * max(0, 17 - b) <= 49 - b)
for b in range(15, 20):
    print(f"  b={b}: min low-alternative = {mins[b]}")
assert [mins[b] for b in range(15, 20)] == [11, 14, 13, 14, 14]
print("2. outer counting for a non-SSS triangle of low-alternative centres")
for b in range(15, 20):
    n = 49 - b
    g = 19 - b            # K-good outer points at a low-alternative centre: 18 - (b-1)
    avoid = n - 3 * g     # outer points whose K-span line misses the three centres
    lines = -(-avoid // 2)  # at most two outer points per K-line
    ok = lines > N3
    print(f"  b={b}: n={n} g<={g} avoiding>={avoid} lines>={lines} vs N3={N3}: {'contradiction' if ok else 'open'}")
    assert ok
print("3. SSS avoidance: at a centre all others on one circle needs m-1 <= 8")
for m in range(3, 16):
    forced = (m - 1) > 8
    if m in (9, 10):
        print(f"  m={m}: non-SSS triangle forced = {forced}")
assert all(mins[b] >= 10 for b in mins)
print("4. saturated s=13, b=17: 13 low-alt (g=0 by saturation), 4 high (8 outer K-good each = 32)")
n = 32
print(f"  outer points avoiding any low triangle: {n}; lines needed >= {n//2}; non-SSS bound {N3}; SSS bound {NSSS}")
assert n // 2 > N3
# 5. conic control in PG(2,49)
P = 7
def add(x, y): return ((x[0]+y[0]) % P, (x[1]+y[1]) % P)
def neg(x): return ((-x[0]) % P, (-x[1]) % P)
def sub(x, y): return add(x, neg(y))
def mul(x, y): return ((x[0]*y[0]+3*x[1]*y[1]) % P, (x[0]*y[1]+x[1]*y[0]) % P)
def norm(x): return (x[0]*x[0]-3*x[1]*x[1]) % P
K = [(a, b) for b in range(P) for a in range(P)]
Z, ONE = (0, 0), (1, 0)
INV = {}
for x in K:
    for y in K:
        if mul(x, y) == ONE: INV[x] = y
def div(x, y): return mul(x, INV[y])
INF = 'inf'
sigma0 = [Z, INF] + [z for z in K if z != Z and norm(z) in (1, 2)]
T = sigma0[:15]
def cpt(t): return (Z, Z, ONE) if t == INF else (ONE, t, mul(t, t))
def cross(a, b):
    return (sub(mul(a[1], b[2]), mul(a[2], b[1])), sub(mul(a[2], b[0]), mul(a[0], b[2])), sub(mul(a[0], b[1]), mul(a[1], b[0])))
def det2(u, v): return sub(mul(u[0], v[1]), mul(u[1], v[0]))
def par(l, l0, l1):
    for a, b in itertools.combinations(range(3), 2):
        D = sub(mul(l0[a], l1[b]), mul(l0[b], l1[a]))
        if D != Z:
            s = div(sub(mul(l[a], l1[b]), mul(l[b], l1[a])), D)
            t = div(sub(mul(l0[a], l[b]), mul(l0[b], l[a])), D)
            return (s, t)
    raise ValueError
PG1 = [(z, ONE) for z in K] + [(ONE, Z)]
def ratio(u):  # homogeneous pair -> canonical index
    return INF if u[1] == Z else div(u[0], u[1])
centres = 0
for t0 in T:
    p0 = cpt(t0)
    dirs = [cross(p0, cpt(t)) for t in T if t != t0]
    # basis of the pencil at p0: two lines through p0
    l0 = cross(p0, (Z, ONE, Z) if p0[1] == Z and p0[0] == Z else (Z, Z, ONE))
    l1 = cross(p0, (ONE, Z, Z) if p0[0] == Z else (Z, ONE, Z))
    pars = [par(d, l0, l1) for d in dirs]
    vals = {ratio(u) for u in pars}
    assert len(vals) == 14
    found = False
    for A1, A2 in itertools.combinations(PG1, 2):
        R = next(r for r in PG1 if r != A1 and r != A2)
        cls = set(); ok = True
        for u in pars:
            if ratio(u) == ratio(A1) or ratio(u) == ratio(A2): continue
            num = mul(det2(u, A1), det2(R, A2)); den = mul(det2(u, A2), det2(R, A1))
            cls.add(norm(div(num, den)))
        if len(cls) <= 2:
            found = True; break
    centres += found
print(f"5. conic control: {centres} of 15 conic points are Sigma-centres (pure pencil condition)")
assert centres == 15
print("arith OK")
