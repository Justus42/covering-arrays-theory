#!/usr/bin/env python3
"""Independent verification of order 49 spreads:
  1. Verifies spread axioms (0, I, 49 matrices, all differences invertible,
     exact partition of F_7^4 \\ {0}).
  2. Verifies Lemma WS (product of det(M) over nonzero M in Sigma_0 equals (-1)^2 = 1).
  3. Checks André subset equivalence (confirming all included André planes are distinct).
  4. For PG(2,49) with hidden pair {0, 49}, explicitly constructs the 2 algebraic conic
     dual arcs through (c1:0, c2:0, c3:l3) and verifies both independently against
     the raw affine incidence of F_7^4 (48 lines, 1 per visible class, no 3 concurrent).
"""
import sys

P = 7
Q = 49
NC = 50
NP = Q * Q

def md(x): return x % P
def mdet(A): return md(A[0]*A[3] - A[1]*A[2])
def msub(A, B): return tuple(md(A[i] - B[i]) for i in range(4))

def parse_spreads(path):
    planes = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            left, right = line.split(":")
            parts = left.split()
            pid, name = int(parts[0]), parts[1]
            g = list(map(int, right.split()))
            assert len(g) == Q
            planes.append((pid, name, g))
    return planes

def verify_spread_and_ws(pid, name, g):
    S = [(v // P, v % P, g[v] // P, g[v] % P) for v in range(Q)]
    assert (0, 0, 0, 0) in S and (1, 0, 0, 1) in S
    assert len(set(S)) == Q
    for i in range(Q):
        for j in range(i + 1, Q):
            assert mdet(msub(S[i], S[j])) != 0, f"{name}: singular diff {i},{j}"
    seen = set()
    for M in S:
        for x1 in range(P):
            for x2 in range(P):
                if x1 == 0 and x2 == 0:
                    continue
                pt = (x1, x2, md(x1*M[0] + x2*M[2]), md(x1*M[1] + x2*M[3]))
                assert pt not in seen, f"{name}: overlap at {pt}"
                seen.add(pt)
    for y1 in range(P):
        for y2 in range(P):
            if y1 == 0 and y2 == 0:
                continue
            pt = (0, 0, y1, y2)
            assert pt not in seen
            seen.add(pt)
    assert len(seen) == NP - 1
    det_prod = 1
    for M in S:
        if M != (0, 0, 0, 0):
            det_prod = md(det_prod * mdet(M))
    assert det_prod == 1, f"{name}: Lemma WS failed ({det_prod})"
    return True

# F_49 = F_7[w]/(w^2 + 1)
def fadd(x, y): return (md(x[0] + y[0]), md(x[1] + y[1]))
def fsub(x, y): return (md(x[0] - y[0]), md(x[1] - y[1]))
def fmul(x, y): return (md(x[0]*y[0] - x[1]*y[1]), md(x[0]*y[1] + x[1]*y[0]))
def finv(x):
    n = md(x[0]*x[0] + x[1]*x[1])
    assert n != 0
    ni = pow(n, P - 2, P)
    return (md(x[0]*ni), md(-x[1]*ni))
def fdiv(x, y): return fmul(x, finv(y))

def verify_pg_two_conics(g):
    # Verify g is the exact field F_49 = F_7[w]/(w^2 + 1)
    for a in range(P):
        for b in range(P):
            assert g[a*P + b] == md(-b)*P + a
    # Hidden classes: 0 (y=0) and 49 (x=0). Visible classes: m = (a, b) != (0, 0).
    # Pick triple: c1 = 7 -> m1=(1,0), c2 = 1 -> m2=(0,1), c3 = 2 -> m3=(0,2), l3 = 7 -> (1,0)
    m1, m2, m3 = (1, 0), (0, 1), (0, 2)
    t3 = (1, 0)
    # Two algebraic dual-arc families (parabola and hyperbola in (m, t)-space):
    # Family 1: t(m) = alpha * (m - m1)(m - m2)
    # Family 2: t(m) = beta * (m - m1)(m - m2) / m
    alpha = fdiv(t3, fmul(fsub(m3, m1), fsub(m3, m2)))
    beta = fdiv(fmul(t3, m3), fmul(fsub(m3, m1), fsub(m3, m2)))

    arcs = []
    for label, fn in [
        ("parabola", lambda m: fmul(alpha, fmul(fsub(m, m1), fsub(m, m2)))),
        ("hyperbola", lambda m: fdiv(fmul(beta, fmul(fsub(m, m1), fsub(m, m2))), m)),
    ]:
        # Verify on raw affine plane F_7^4: line of slope m, intercept t is { (x, x*m + t) : x in F_49 }
        deg = {}
        arc = {}
        for a in range(P):
            for b in range(P):
                if a == 0 and b == 0:
                    continue
                m = (a, b)
                t = fn(m)
                arc[m] = t
                for x1 in range(P):
                    for x2 in range(P):
                        x = (x1, x2)
                        y = fadd(fmul(x, m), t)
                        pt = (x, y)
                        d = deg.get(pt, 0) + 1
                        assert d <= 2, f"{label}: 3 concurrent lines at {pt}"
                        deg[pt] = d
        assert len(arc) == Q - 1
        assert arc[m1] == (0, 0) and arc[m2] == (0, 0) and arc[m3] == t3
        n1 = sum(1 for v in deg.values() if v == 1)
        n2 = sum(1 for v in deg.values() if v == 2)
        assert n2 == (Q - 1) * (Q - 2) // 2 and n1 == 2 * (Q - 1)
        # Check hidden-class parity: every line of x=c (class 49) and y=c (class 0) has even # of degree-1 pts
        for c1 in range(P):
            for c2 in range(P):
                c = (c1, c2)
                s1_inf = sum(1 for y1 in range(P) for y2 in range(P) if deg.get((c, (y1, y2)), 0) == 1)
                s1_0 = sum(1 for x1 in range(P) for x2 in range(P) if deg.get(((x1, x2), c), 0) == 1)
                assert s1_inf % 2 == 0 and s1_0 % 2 == 0
        arcs.append((label, arc, n1, n2))
    assert arcs[0][1] != arcs[1][1], "the two conic arcs must be distinct"
    print(f"PG(2,49) algebraic witness check: 2 distinct dual conic arcs verified (parabola, hyperbola); n1={arcs[0][2]}, n2={arcs[0][3]}")
    # Also check how many lines in hidden classes 0 and 49 carry all degree-1 points (should be exactly 1 each!)
    for label, arc, _, _ in arcs:
        deg = {}
        for m, t in arc.items():
            for x1 in range(P):
                for x2 in range(P):
                    x = (x1, x2)
                    y = fadd(fmul(x, m), t)
                    deg[(x, y)] = deg.get((x, y), 0) + 1
        heavy_inf = [(c, sum(1 for y1 in range(P) for y2 in range(P) if deg.get((c, (y1, y2)), 0) == 1))
                     for c in [(a, b) for a in range(P) for b in range(P)]]
        heavy_0 = [(c, sum(1 for x1 in range(P) for x2 in range(P) if deg.get(((x1, x2), c), 0) == 1))
                   for c in [(a, b) for a in range(P) for b in range(P)]]
        nz_inf = [(c, s) for c, s in heavy_inf if s > 0]
        nz_0 = [(c, s) for c, s in heavy_0 if s > 0]
        print(f"  {label}: hidden class 49 degree-1 support = {nz_inf}; hidden class 0 degree-1 support = {nz_0}")

def check_andre_equiv():
    # Two André subsets S1, S2 of F_7* are equivalent if S2 = c*S1 or S2 = c*(F_7* \ S1)
    # for some c in F_7* (up to scaling and swapping twisted/untwisted reguli).
    # (Also note: inverting S -> S^-1 comes from swapping x and y.)
    named = {
        "Hall(49)": frozenset({6}),
        "N(2,7)": frozenset({3, 5, 6}),
        "Andre_2_4": frozenset({2, 4}),
        "Andre_2_3": frozenset({2, 3}),
        "Andre_2_5": frozenset({2, 5}),
        "Andre_2_3_4": frozenset({2, 3, 4}),
        "Andre_2_3_5": frozenset({2, 3, 5}),
    }
    Fstar = {1, 2, 3, 4, 5, 6}
    def canon(S):
        forms = []
        for base in (S, Fstar - S):
            for inv in (False, True):
                b2 = {pow(x, P - 2, P) for x in base} if inv else set(base)
                for c in Fstar:
                    forms.append(tuple(sorted(md(c * x) for x in b2)))
        return min(forms)
    seen = {}
    for name, S in named.items():
        c = canon(S)
        if c in seen:
            print(f"  ANDRE NOTE: {name} equivalent to {seen[c]} (canon={c})")
        else:
            seen[c] = name
            print(f"  ANDRE DISTINCT: {name} canon={c}")

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "spreads49.txt"
    planes = parse_spreads(path)
    for pid, name, g in planes:
        verify_spread_and_ws(pid, name, g)
        print(f"OK spread+WS: {pid} {name}")
    check_andre_equiv()
    verify_pg_two_conics(planes[0][2])

if __name__ == "__main__":
    main()
