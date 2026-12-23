#!/usr/bin/env python3
"""Rim cases (Satz R2 in T4_CUBES_OPUS.md).

  python3 rimcases.py MODEL Q RIMS INDEX OUT [--dp 1] [--leave 1]

MODEL two: base two-generator model without symmetry clauses (--sym 0),
  plus Satz S1 on side Q only, plus the rim of side P fixed to orbit
  representative INDEX of RIMS (output of rim.c): c_P({A,*}) = colour
  missing at A, c_P({A,B,*}) = r(A,B), points A,B in U = 0..q-2, * = q-1.
MODEL skel: skeleton without symmetry clauses, generators P = q, Q = q-1;
  the rim is w_{QA}(P), w_{QAB}(P) for A, B in 0..q-2 (values r+1); every
  column x != P gets Satz S1 (as in ../t4_sat/encode.py).
"""

import os
import sys
from itertools import combinations as C

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "t4_sat"))
import encode  # noqa: E402
import encode2  # noqa: E402


def read_rims(path, N):
    E = [(a, b) for a in range(1, N) for b in range(a + 1, N)]
    reps = []
    for line in open(path):
        if not line.startswith("rep "):
            continue
        xs = list(map(int, line.split()[2:]))
        assert len(xs) == len(E)
        r = {}
        for B in range(1, N):
            r[(0, B)] = B - 1
        for (a, b), c in zip(E, xs):
            r[(a, b)] = c
        reps.append(r)
    return reps


def missing(r, N):
    m = {}
    for A in range(N):
        cs = {r[tuple(sorted((A, B)))] for B in range(N) if B != A}
        (m[A],) = set(range(N)) - cs
    return m


def check_rim(r, N):
    """definition check (independent of rim.c): proper colouring, classes
    of size N/2 or N/2 - 1"""
    m = missing(r, N)
    for X in range(N):
        k = sum(1 for e in r if r[e] == X)
        if k not in (N // 2, N // 2 - 1):
            return False
        if sum(1 for A in m if m[A] == X) != N - 2 * k:
            return False
    return True


def n4(r, N):
    """number of bichromatic 4-cycles A-B-C-D-A: r(AB) = r(CD), r(BC) = r(DA)"""
    def rc(a, b):
        return r[(a, b) if a < b else (b, a)]
    n = 0
    for a, b, c, d in C(range(N), 4):
        for x, y, z, u in ((a, b, c, d), (a, c, b, d), (a, b, d, c)):
            if rc(x, y) == rc(z, u) and rc(y, z) == rc(u, x):
                n += 1
    return n


def atleast(f, lits, k, relax=None, cond=None):
    """at least k of lits true: counter s[i][j] -> (at least j true among
    lits[0..i]) (only this direction is needed), assert s[n-1][k]."""
    pre = ([-cond] if cond else []) + ([relax] if relax else [])
    if k <= 0:
        return
    prev = None
    for i, x in enumerate(lits):
        cur = [None] + [f.new() for _ in range(k)]
        for j in range(1, k + 1):
            s = cur[j]
            if prev is None:
                if j == 1:
                    f.add([-s, x])
                else:
                    f.add([-s])
                continue
            f.add([-s, prev[j], x])
            if j > 1:
                f.add([-s, prev[j], prev[j - 1]])
        prev = cur
    if prev is None:
        f.add(pre)
        return
    f.add(pre + [prev[k]])


def n4_skel(f, q, w, bound, mode, rev=None):
    """Satz R3: for every ordered pair (P', Q') of columns other than
    (q, q-1): n4(rim at (P', Q')) <= bound (mode max) or >= bound (min).
    rim at (P', Q'): r(A, B) = w_{Q'AB}(P') on the other q-1 columns."""
    coords = list(range(q + 1))
    vals = range(1, q)
    allinds = {}
    for P in coords:
        for Q in coords:
            if P == Q or (P, Q) == (q, q - 1):
                continue
            U = [x for x in coords if x not in (P, Q)]
            eq = {}

            def E(e1, e2):
                key = (min(e1, e2), max(e1, e2))
                if key not in eq:
                    v = eq[key] = f.new()
                    S = frozenset((Q,) + key[0])
                    T = frozenset((Q,) + key[1])
                    for c in vals:
                        f.add([-w(S, P, c), -w(T, P, c), v])
                        if mode == "min":
                            f.add([-v, -w(S, P, c), w(T, P, c)])
                return eq[key]
            inds = []
            for a, b, c, d in C(U, 4):
                for x, y, z, u in ((a, b, c, d), (a, c, b, d), (a, b, d, c)):
                    e1 = E(tuple(sorted((x, y))), tuple(sorted((z, u))))
                    e2 = E(tuple(sorted((y, z))), tuple(sorted((u, x))))
                    g = f.new()
                    f.add([-e1, -e2, g])
                    if mode == "min":
                        f.add([-g, e1])
                        f.add([-g, e2])
                    inds.append(g)
            allinds[(P, Q)] = inds
            if mode == "max":
                f.atmost(inds, bound)
            else:
                atleast(f, inds, bound)
    if rev is not None:
        # Satz R4: key (n4(P,Q), n4(Q,P)) lexicographically minimal at
        # (P,Q) = (q, q-1); here n4(q-1, q) = rev exactly and every pair
        # (P',Q') with n4(P',Q') = bound has n4(Q',P') >= rev.
        assert mode == "min"
        back = allinds[(q - 1, q)]
        atleast(f, back, rev)
        f.atmost(back, rev)
        for (P, Q), inds in allinds.items():
            if (P, Q) == (q - 1, q) or rev == 0:
                continue
            z = f.new()            # z -> n4(P,Q) >= bound + 1
            atleast(f, inds, bound + 1, cond=z)
            atleast(f, allinds[(Q, P)] if (Q, P) in allinds else [], rev,
                    relax=z)


def build(model, q, rims, idx, extra):
    N = q - 1
    mode = rev = None
    if "--rev" in extra:
        k = extra.index("--rev")
        rev = int(extra[k + 1])
        extra = extra[:k] + extra[k + 2:]
    if "--n4" in extra:
        k = extra.index("--n4")
        mode = extra[k + 1]
        extra = extra[:k] + extra[k + 2:]
    r = read_rims(rims, N)[idx]
    assert check_rim(r, N)
    m = missing(r, N)
    if model == "two":
        f, info, a, nbase = encode2.build(["two", str(q), "--sym", "0"] +
                                          extra)
        encode.symbols_side(f, info["vQ"], q)
        vP = info["vP"]
        star = q - 1
        units = []
        for A in range(N):
            for X in range(N):
                units.append(vP({A, star}, X) * (1 if m[A] == X else -1))
        for (A, B), c in r.items():
            for X in range(N):
                units.append(vP({A, B, star}, X) * (1 if c == X else -1))
    else:
        f, info, a, nbase = encode2.build(["skel", str(q), "--sym", "0"] +
                                          extra)
        w = info["w"]
        P, Q = q, q - 1
        coords = list(range(q + 1))
        for x in coords:          # Satz S1 on every column except P
            if x == P:
                continue
            p, s = [i for i in coords if i != x][:2]
            grp = [frozenset({p, s, z}) for z in coords
                   if z not in (p, s, x)] + [frozenset({p, s})]
            for c, S in zip(range(1, q), grp):
                f.add([w(S, x, c)])
        if mode:
            n4_skel(f, q, w, n4(r, N), mode, rev)
        units = []
        for A in range(N):
            for c in range(1, q):
                units.append(w(frozenset({Q, A}), P, c) *
                             (1 if m[A] + 1 == c else -1))
        for (A, B), cc in r.items():
            for c in range(1, q):
                units.append(w(frozenset({Q, A, B}), P, c) *
                             (1 if cc + 1 == c else -1))
    for u in units:
        f.add([u])
    return f


def main():
    if sys.argv[1] == "--n4list":   # indices of orbits with given n4
        reps = read_rims(sys.argv[2], int(sys.argv[3]))
        print(" ".join(str(i) for i, r in enumerate(reps)
                       if n4(r, int(sys.argv[3])) == int(sys.argv[4])))
        return
    model, q, rims, idx, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], \
        int(sys.argv[4]), sys.argv[5]
    f = build(model, q, rims, idx, sys.argv[6:])
    with open(out, "w") as g:
        f.dimacs(g, comment=["t4_cubes rimcases.py %s q=%d rims=%s idx=%d %s"
                             % (model, q, os.path.basename(rims), idx,
                                " ".join(sys.argv[6:]))])


if __name__ == "__main__":
    main()
