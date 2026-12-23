#!/usr/bin/env python3
"""Sharper encodings for the t = 4 relaxations (T4_CUBES_OPUS.md).

Base CNF: ../t4_sat/encode.py (unchanged, same variable numbers).  New
clauses are appended; they come from the derived affine plane at a point
A of the arc (Satz D1-D4 in T4_CUBES_OPUS.md, odd q only):

  skel --dp 1   parallel classes of the circles through A, expressed by
                agreements of the words (Satz D2, D3)
  two  --dp 1   one Latin square L_A per point A of U on the grid of the
                two verticals P, Q (Satz D4)

  python3 encode2.py MODEL Q [encode.py options] [--dp 0|1] [--out F]
"""

import os
import sys
from itertools import combinations as C

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "t4_sat"))
import encode  # noqa: E402


def dp_skel(f, q, info, tag):
    """Satz D2/D3 at every point A of the arc (q odd)."""
    w = info["w"]
    coords = list(range(q + 1))
    vals = range(1, q)
    eq = {}

    def E(S, T, j):
        """fully defined: words S and T carry the same value at column j"""
        key = (tuple(sorted(S)), tuple(sorted(T)), j)
        if key not in eq:
            e = eq[key] = f.var(("dpE",) + key)
            for c in vals:
                f.add([-w(S, j, c), -w(T, j, c), e])
                f.add([-e, -w(S, j, c), w(T, j, c)])
        return eq[key]

    pis = {}
    for A in coords:
        oth = [x for x in coords if x != A]
        pi = {}
        for B, Cc in C(oth, 2):
            T = frozenset({A, B, Cc})
            pi[(B, Cc)] = {}
            for D in oth:
                if D in (B, Cc):
                    continue
                v = f.var(("pi", tag, A, B, Cc, D))
                pi[(B, Cc)][D] = v
                S = frozenset({A, D})
                Es = [E(S, T, j) for j in coords if j not in (A, B, Cc, D)]
                f.add([v] + Es)          # no agreement -> parallel
                for e in Es:
                    f.add([-v, -e])      # parallel -> no agreement
            f.exactly_one(list(pi[(B, Cc)].values()))       # D2 (i)
        for D in oth:
            for B in oth:
                if B == D:
                    continue
                lits = [pi[tuple(sorted((B, Cc)))][D] for Cc in oth
                        if Cc not in (B, D)]
                f.exactly_one(lits)                          # D2 (ii)
        # D3: secants with disjoint zero pairs agree outside A exactly once,
        # unless they lie in the same parallel class (then never).
        for (B, Cc), (B2, C2) in C(list(pi), 2):
            if {B, Cc} & {B2, C2}:
                continue
            T1, T2 = frozenset({A, B, Cc}), frozenset({A, B2, C2})
            Es = [E(T1, T2, j) for j in coords if j not in T1 | T2]
            for D, p1 in pi[(B, Cc)].items():
                p2 = pi[(B2, C2)].get(D)
                if p2 is None:
                    f.add([-p1] + Es)
                else:
                    for e in Es:
                        f.add([-p1, -p2, -e])
                    f.add([-p1, p2] + Es)
        pis[A] = pi
    return pis


def dp_two(f, q, info):
    """Satz D4: for every A in U a Latin square of parallel classes on the
    grid (value at P, value at Q), values 0 = arc point (q odd)."""
    vP, vQ = info["vP"], info["vQ"]
    n = q - 1
    star = q - 1
    U = list(range(q - 1))
    P, Q = "P", "Q"
    K = U + [P, Q]
    out = {}

    def cells(S):
        """(condition literals, X, Y) for the possible grid cells of S"""
        S = set(S)
        if P in S and Q in S:
            return [([], 0, 0)]
        if Q in S:
            Sp = (S - {Q}) | {star}
            return [([vP(Sp, X)], X + 1, 0) for X in range(n)]
        if P in S:
            Sq = (S - {P}) | {star}
            return [([vQ(Sq, Y)], 0, Y + 1) for Y in range(n)]
        return [([vP(S, X), vQ(S, Y)], X + 1, Y + 1)
                for X in range(n) for Y in range(n)]

    for A in U:
        oth = [x for x in K if x != A]
        cls = {D: i for i, D in enumerate(oth)}
        L = [[[f.var(("L", A, X, Y, i)) for i in range(q)] for Y in range(q)]
             for X in range(q)]
        for X in range(q):
            for Y in range(q):
                f.exactly_one(L[X][Y])
        for i in range(q):
            for X in range(q):
                f.exactly_one([L[X][Y][i] for Y in range(q)])
            for Y in range(q):
                f.exactly_one([L[X][Y][i] for X in range(q)])
        for D in oth:   # tangent x_{AD} lies in class D
            for lits, X, Y in cells({A, D}):
                f.add([-l for l in lits] + [L[X][Y][cls[D]]])
        pi = {}
        for B, Cc in C(oth, 2):
            pi[(B, Cc)] = {D: f.var(("piL", A, B, Cc, D)) for D in oth
                           if D not in (B, Cc)}
            f.exactly_one(list(pi[(B, Cc)].values()))
            cl = cells({A, B, Cc})
            for D, p in pi[(B, Cc)].items():
                for lits, X, Y in cl:
                    f.add([-l for l in lits] + [-p, L[X][Y][cls[D]]])
        for D in oth:
            for B in oth:
                if B == D:
                    continue
                lits = []
                for Cc in oth:
                    if Cc in (B, D):
                        continue
                    k = (B, Cc) if (B, Cc) in pi else (Cc, B)
                    lits.append(pi[k][D])
                f.exactly_one(lits)
        out[A] = (L, pi)
    return out


def leave_sizes(q):
    """Satz L1: allowed sizes of a residual graph D_X (edges)."""
    if q % 2 == 0:
        return [q // 2]
    r = (q * (q - 1) // 2) % 3
    return [s for s in [0] + list(range(3, q + 1)) if s % 3 == r]


def card_in(f, lits, allowed):
    """number of true literals in `allowed` (sequential counter with
    equivalences s[i][k] <-> (at least k of lits[0..i]))."""
    m = max(allowed) + 1
    prev = None
    for i, x in enumerate(lits):
        cur = [None] + [f.new() for _ in range(m)]
        for k in range(1, m + 1):
            s = cur[k]
            if prev is None:
                if k == 1:
                    f.add([-s, x])
                    f.add([s, -x])
                else:
                    f.add([-s])
                continue
            lo = prev[k - 1] if k > 1 else None
            f.add([-prev[k], s])
            if lo is None:
                f.add([-x, s])
                f.add([-s, prev[k], x])
            else:
                f.add([-x, -lo, s])
                f.add([-s, prev[k], x])
                f.add([-s, prev[k], lo])
        prev = cur
    f.add([-prev[m]])
    for v in range(1, m):
        if v not in allowed:
            f.add([-prev[v], prev[v + 1]])
    if 0 not in allowed:
        f.add([prev[1]])


def leave_two(f, q, info):
    for v in (info["vP"], info["vQ"]):
        for X in range(q - 1):
            card_in(f, [v(set(e), X) for e in C(range(q), 2)],
                    leave_sizes(q))


def leave_skel(f, q, info):
    w = info["w"]
    for x in range(q + 1):
        pts = [y for y in range(q + 1) if y != x]
        for c in range(1, q):
            card_in(f, [w(frozenset(e), x, c) for e in C(pts, 2)],
                    leave_sizes(q))


def build(argv):
    dp = leave = 0
    rest = []
    it = iter(argv)
    for x in it:
        if x == "--dp":
            dp = int(next(it))
        elif x == "--leave":
            leave = int(next(it))
        else:
            rest.append(x)
    f, info, a = encode.build(rest)
    nbase = len(f.clauses)
    if dp:
        if a.q % 2 == 0:
            raise SystemExit("--dp: odd q only")
        if a.model == "skel":
            info["dp"] = dp_skel(f, a.q, info, 0)
        elif a.model == "two":
            info["dp"] = dp_two(f, a.q, info)
        else:
            raise SystemExit("--dp: models skel, two")
    if leave:
        if a.model == "skel":
            leave_skel(f, a.q, info)
        elif a.model in ("two", "one"):
            if a.model == "one":
                info["vQ"] = info["vP"] = info["v"]
            leave_two(f, a.q, info)
        else:
            raise SystemExit("--leave: models skel, two, one")
    a.dp = dp
    a.leave = leave
    return f, info, a, nbase


def main():
    f, info, a, nbase = build(sys.argv[1:])
    out = open(a.out, "w") if a.out else sys.stdout
    f.dimacs(out, comment=[
        "t4_cubes encode2.py model=%s q=%d sym=%d case=%d dp=%d leave=%d" %
        (a.model, a.q, a.sym, a.case, a.dp, a.leave),
        "base clauses %d, new clauses %d" % (nbase, len(f.clauses) - nbase)])
    if a.out:
        out.close()
    print("model=%s q=%d dp=%d leave=%d vars=%d clauses=%d (base %d)" %
          (a.model, a.q, a.dp, a.leave, f.n, len(f.clauses), nbase),
          file=sys.stderr)


if __name__ == "__main__":
    main()
