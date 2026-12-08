"""Independent reference counter for X_S, Z_S, T_S (plane formulas, no MILP).

X_S: sum over the 3q planes of (a*b - m), a, b = projection sizes of the plane.
Z_S: sum over the planes of q(m-1) - (a*b - m).
T_S: number of w not in S whose three axis lines all contain a point of S,
     tested by direct scan of each line (not via projections).
V_j: number of w not in S with exactly j occupied axis lines (same scan).
r_S: sum_i (|S| - |pi_i(S)|).
"""
from itertools import product


def counts(q, S):
    S = set(S)
    k = len(S) - q
    e = X = Z = 0
    for c in range(3):
        u, v = [i for i in range(3) if i != c]
        for val in range(q):
            pts = [p for p in S if p[c] == val]
            m = len(pts)
            if m == 0:
                e += 1
                continue
            x = len({p[u] for p in pts}) * len({p[v] for p in pts}) - m
            X += x
            Z += q * (m - 1) - x
    V = [0, 0, 0, 0]  # V[j] = #{w not in S : exactly j occupied axis lines through w}
    for w in product(range(q), repeat=3):
        if w in S:
            continue
        D = 0
        for i in range(3):
            for t in range(q):
                c = list(w)
                c[i] = t
                if tuple(c) in S:
                    D += 1
                    break
        V[D] += 1
    T = V[3]
    r = 0
    for i in range(3):
        r += len(S) - len({tuple(p[j] for j in range(3) if j != i) for p in S})
    return dict(k=k, e=e, X=X, Z=Z, T=T, r=r, V=tuple(V))
