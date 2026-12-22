#!/usr/bin/env python3
"""Controls for the new clauses of encode2.py (T4_CUBES_OPUS.md, Teil 3).

  python3 controls2.py lemma Q...     statements D1-D4 on the derived plane
                                      of a conic in PG(2,q) (independent of
                                      the CNF; plain definitions)
  python3 controls2.py genuine        genuine q = 3 object as units in
                                      skel/two with --dp 1 (must be SAT)
  python3 controls2.py free MODEL Q SYM   solve with --dp 1, decode, check
                                      (base checkers of ../t4_sat/controls.py
                                      plus D2/D3 on all points)
"""

import os
import sys
from itertools import combinations as C

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "t4_sat"))
import controls  # noqa: E402
import encode2  # noqa: E402


# ------------------------------------------------ derived plane of a conic
def conic_plane(q):
    """Affine plane AG(2,q) from PG(2,q) minus the tangent x = 0 of the conic
    y^2 = xz at V = (0:0:1).  Columns = verticals a = const (oval point
    (a, a^2) gets value 0).  Returns (lines, slope): each non-vertical line
    b = m a + c as a word of length q (value at column a), and its slope."""
    add, mul, neg, inv = controls.gf(q)
    lab = {0: 0}
    for k, d in enumerate(range(1, q)):
        lab[d] = k + 1
    words, slope = [], []
    for m in range(q):
        for c in range(q):
            w = []
            for a in range(q):
                b = add[mul[m][a]][c]
                w.append(lab[add[b][neg[mul[a][a]]]])
            words.append(w)
            slope.append(m)
    return words, slope


def agreements(u, v):
    return [j for j in range(len(u)) if u[j] == v[j]]


def check_lemma(q):
    words, slope = conic_plane(q)
    bad = []
    zs = [frozenset(j for j, x in enumerate(w) if x == 0) for w in words]
    tang = {next(iter(z)): i for i, z in enumerate(zs) if len(z) == 1}
    sec = {z: i for i, z in enumerate(zs) if len(z) == 2}
    if len(tang) != q or len(sec) != q * (q - 1) // 2:
        bad.append("counts")

    def par(i, k):   # parallel = no common affine point
        return not agreements(words[i], words[k])
    # sanity: 'no agreement' is exactly 'same slope' (different lines)
    for i, k in C(range(len(words)), 2):
        if par(i, k) != (slope[i] == slope[k]):
            bad.append(("par", i, k))
            break
    # D1: tangents meet pairwise in exactly one point, value != 0
    for D, E in C(tang, 2):
        ag = agreements(words[tang[D]], words[tang[E]])
        if len(ag) != 1 or words[tang[D]][ag[0]] == 0:
            bad.append(("D1", D, E))
    # D2 (i): each secant parallel to exactly one tangent (not at its zeros)
    cls = {}
    for z, i in sec.items():
        ds = [D for D in tang if par(i, tang[D])]
        if len(ds) != 1 or ds[0] in z:
            bad.append(("D2i", tuple(z), ds))
        else:
            cls[z] = ds[0]
    # D2 (ii): class D: secant zero pairs form a perfect matching of K - D
    for D in tang:
        cov = sorted(x for z in sec if cls.get(z) == D for x in z)
        if cov != sorted(x for x in range(q) if x != D):
            bad.append(("D2ii", D, cov))
    # D3: disjoint secants agree 0 times (same class) or once (else)
    for z1, z2 in C(sec, 2):
        if z1 & z2:
            continue
        n = len(agreements(words[sec[z1]], words[sec[z2]]))
        if n != (0 if cls[z1] == cls[z2] else 1):
            bad.append(("D3", tuple(z1), tuple(z2), n))
    # D4: for two columns the cells (value at P, value at Q) of all lines
    # are a bijection, classes (= tangent parallel to the line) a Latin square
    P, Q = 0, q - 1
    cell = {}
    for i, w in enumerate(words):
        cell[(w[P], w[Q])] = i
    if len(cell) != q * q:
        bad.append("D4 bijection")
    clsl = {}
    for i in range(len(words)):
        ds = [D for D in tang if slope[tang[D]] == slope[i]]
        clsl[i] = ds[0]
    for X in range(q):
        if len({clsl[cell[(X, Y)]] for Y in range(q)}) != q:
            bad.append(("D4 row", X))
        if len({clsl[cell[(Y, X)]] for Y in range(q)}) != q:
            bad.append(("D4 col", X))
    # each class: 1 tangent, (q-1)/2 secants, (q-1)/2 passants
    for D in tang:
        kinds = sorted(len(zs[i]) for i in range(len(words)) if clsl[i] == D)
        exp = [0] * ((q - 1) // 2) + [1] + [2] * ((q - 1) // 2)
        if kinds != exp:
            bad.append(("class sizes", D, kinds))
    return bad


def check_dp_words(W, q):
    """D1-D3 at every point A of a full skeleton (dict S -> word)."""
    bad = []
    for A in range(q + 1):
        oth = [x for x in range(q + 1) if x != A]

        def ag(S, T):
            return [j for j in range(q + 1) if j != A and W[S][j] != 0
                    and W[S][j] == W[T][j]]
        cls = {}
        for B, Cc in C(oth, 2):
            T = frozenset({A, B, Cc})
            ds = [D for D in oth if D not in (B, Cc)
                  and not ag(frozenset({A, D}), T)]
            if len(ds) != 1:
                bad.append(("D2i", A, B, Cc, ds))
            else:
                cls[(B, Cc)] = ds[0]
        for D in oth:
            cov = sorted(x for k, d in cls.items() if d == D for x in k)
            if cov != sorted(x for x in oth if x != D):
                bad.append(("D2ii", A, D))
        for k1, k2 in C(cls, 2):
            if set(k1) & set(k2):
                continue
            n = len(ag(frozenset({A, *k1}), frozenset({A, *k2})))
            if n != (0 if cls[k1] == cls[k2] else 1):
                bad.append(("D3", A, k1, k2, n))
    return bad


def ctl_lemma(qs):
    ok = True
    for q in qs:
        bad = check_lemma(q)
        ok &= controls.report("D1-D4 on derived conic plane q=%d" % q,
                              "n/a", "n/a", bad)
    return ok


def ctl_genuine():
    ok = True
    q = 3
    W = controls.genuine3()
    ok &= controls.report("genuine q=3 words: D1-D3 at all points", "n/a",
                          "n/a", check_dp_words(W, q))
    f, _, _, _ = encode2.build(["skel", "3", "--sym", "0", "--dp", "1"])
    st, _ = controls.solve(f, controls.units_words(f, W, q))
    ok &= controls.report("genuine q=3 units in skel sym=0 dp=1",
                          "SATISFIABLE", st)
    cP = controls.sides_from_words(W, q, 3, 2)
    cQ = controls.sides_from_words(W, q, 2, 3)
    f, _, _, _ = encode2.build(["two", "3", "--sym", "0", "--dp", "1"])
    st, _ = controls.solve(f, controls.units_side(f, cP, 0, q) +
                           controls.units_side(f, cQ, 1, q))
    ok &= controls.report("genuine q=3 units in two sym=0 dp=1",
                          "SATISFIABLE", st)
    return ok


def ctl_free(model, q, sym):
    f, _, a, _ = encode2.build([model, str(q), "--sym", str(sym), "--dp",
                                "1"])
    st, m = controls.solve(f)
    bad = None
    if st == "SATISFIABLE":
        if model == "skel":
            W = controls.decode_words(f, m, q, False)
            bad = controls.check_words(W, q) + check_dp_words(W, q)
        else:
            bad = controls.check_two(controls.decode_side(f, m, 0, q),
                                     controls.decode_side(f, m, 1, q), q)
    print("free %s %d --sym %d --dp 1: %s  check=%s" % (
        model, q, sym, st, "-" if bad is None else
        ("ok" if not bad else bad[:3])), flush=True)
    return st == "SATISFIABLE" and not bad


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "lemma":
        sys.exit(0 if ctl_lemma(list(map(int, sys.argv[2:]))) else 1)
    if cmd == "genuine":
        sys.exit(0 if ctl_genuine() else 1)
    if cmd == "free":
        sys.exit(0 if ctl_free(sys.argv[2], int(sys.argv[3]),
                               int(sys.argv[4])) else 1)
    sys.exit(2)
