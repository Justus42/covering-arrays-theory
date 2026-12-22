#!/usr/bin/env python3
"""CNF encodings for the t = 4 relaxations (Laguerre arc of size q+1).

Models
  one   one generator P: colouring c_P of pairs/triples of V_P (q points)
  two   two generators P, Q: colourings c_P, c_Q coupled on U = K - {P, Q}
  skel  skeleton: one word per 2- and 3-subset of the q+1 coordinates,
        zeros exactly on the subset, any two words agree in <= 2 places
  pairs skeleton restricted to the pair words x_e (no x_T); the bound for
        disjoint pairs is optional (--disjoint)

Symmetry breaking (--sym):
  0  none
  1  symbol names only (per column / per side; see T4_SAT_OPUS.md, Satz S1)
  2  1 + coordinate breaking (Satz S2 / S3)

Implied clauses (--implied 1, default): permutation ALO clauses, explicit
residual-degree parity, and for odd q "exactly one further agreement" of
pair words with a common zero.  All are consequences of the model
(T4_SAT_OPUS.md, Abschnitt 2); --implied 0 drops them.

Output: DIMACS on stdout (or --out).  Variable numbering is deterministic;
controls.py rebuilds it to decode models.
"""

import argparse
import sys
from itertools import combinations as C
from itertools import permutations


class CNF:
    def __init__(self):
        self.n = 0
        self.names = {}
        self.clauses = []

    def var(self, key):
        v = self.names.get(key)
        if v is None:
            self.n += 1
            v = self.names[key] = self.n
        return v

    def new(self):
        self.n += 1
        return self.n

    def add(self, cl):
        self.clauses.append(cl)

    def amo(self, lits):
        lits = list(lits)
        if len(lits) <= 6:
            for a, b in C(lits, 2):
                self.add([-a, -b])
            return
        # sequential (Sinz) at-most-one
        s = [self.new() for _ in lits[:-1]]
        self.add([-lits[0], s[0]])
        for i in range(1, len(lits) - 1):
            self.add([-lits[i], s[i]])
            self.add([-s[i - 1], s[i]])
            self.add([-lits[i], -s[i - 1]])
        self.add([-lits[-1], -s[-1]])

    def exactly_one(self, lits):
        lits = list(lits)
        self.add(lits)
        self.amo(lits)

    def atmost(self, lits, k):
        lits = list(lits)
        if k >= len(lits):
            return
        if k == 0:
            for a in lits:
                self.add([-a])
        elif k == 1:
            self.amo(lits)
        elif len(lits) <= 9:
            for bad in C(lits, k + 1):
                self.add([-z for z in bad])
        else:
            # sequential counter
            n = len(lits)
            s = [[self.new() for _ in range(k)] for _ in range(n)]
            for i in range(n):
                self.add([-lits[i], s[i][0]])
                if i > 0:
                    for j in range(k):
                        self.add([-s[i - 1][j], s[i][j]])
                    for j in range(1, k):
                        self.add([-lits[i], -s[i - 1][j - 1], s[i][j]])
                    self.add([-lits[i], -s[i - 1][k - 1]])

    def zero_or_two(self, lits):
        """number of true literals in {0, 2}"""
        lits = list(lits)
        self.atmost(lits, 2)
        for a in lits:
            self.add([-a] + [b for b in lits if b != a])

    def dimacs(self, out, comment=()):
        for c in comment:
            out.write("c %s\n" % c)
        out.write("p cnf %d %d\n" % (self.n, len(self.clauses)))
        for cl in self.clauses:
            out.write(" ".join(map(str, cl)) + " 0\n")


def even_partitions(n, minpart):
    """partitions of n into even parts >= minpart, non-increasing"""
    def rec(n, mx):
        if n == 0:
            yield []
            return
        for p in range(min(n, mx), minpart - 1, -1):
            if p % 2 == 0:
                for rest in rec(n - p, p):
                    yield [p] + rest
    return list(rec(n, n))


def cases_skel(q):
    """Satz S4: iso types of (M_3, M_1) at point 0 (odd q): an alternating
    path 1-2-...-3 with p (odd, >= 3) vertices plus even cycles >= 4 on the
    other q - p points of {1..q}.  Returns list of (p, cycles)."""
    out = []
    for p in range(3, q + 1, 2):
        for cyc in even_partitions(q - p, 4):
            out.append((p, cyc))
    return out


def layout_skel(q, case):
    """explicit edge lists (M3, M1) for a case of cases_skel"""
    p, cyc = case
    path = [1, 2] + list(range(4, p + 1)) + [3]
    M3, M1 = [], []
    for i in range(len(path) - 1):
        (M3 if i % 2 == 0 else M1).append((path[i], path[i + 1]))
    nxt = p + 1
    for L in cyc:
        c = list(range(nxt, nxt + L))
        nxt += L
        for i in range(L):
            (M3 if i % 2 == 0 else M1).append((c[i], c[(i + 1) % L]))
    assert nxt == q + 1
    return M3, M1


def cases_two(q):
    """Satz S5: iso types of (M, N) at point 0 (odd q): the cycle through the
    other anchor (length a, even >= 2) and a partition of the remaining
    q - 1 - a points into even cycles (>= 2; 2 = common edge)."""
    out = []
    for a in range(2, q, 2):
        for cyc in even_partitions(q - 1 - a, 2):
            out.append((a, cyc))
    return out


def layout_two(q, case):
    a, cyc = case
    star = q - 1
    M, N = [], []

    def put(c):
        L = len(c)
        if L == 2:
            M.append(tuple(c))
            N.append(tuple(c))
            return
        for i in range(L):
            (M if i % 2 == 0 else N).append((c[i], c[(i + 1) % L]))
    put([star] + list(range(1, a)))
    nxt = a
    for L in cyc:
        put(list(range(nxt, nxt + L)))
        nxt += L
    assert nxt == q - 1
    return M, N


def blocks(points):
    return [frozenset(t) for k in (2, 3) for t in C(points, k)]


# ---------------------------------------------------------------- colourings
def colouring(f, side, q, implied, other):
    """Side `side` of a generator colouring on points 0..q-1; point q-1 is the
    other anchor (if other).  Colours 0..q-2.  Returns var(S, X)."""
    pts = list(range(q))
    objs = blocks(pts)
    n = q - 1

    def v(S, X):
        return f.var(("c", side, tuple(sorted(S)), X))

    for S in objs:
        f.exactly_one([v(S, X) for X in range(n)])
    for e in C(pts, 2):
        e = frozenset(e)
        for X in range(n):
            group = [e] + [e | {z} for z in pts if z not in e]
            lits = [v(S, X) for S in group]
            f.add(lits)  # at least one (pair equation)
            f.amo(lits)
    for A in pts:
        for X in range(n):
            lits = [v({A, B}, X) for B in pts if B != A]
            if q % 2:
                if implied:
                    f.zero_or_two(lits)
                else:
                    f.atmost(lits, 2)
            else:
                f.exactly_one(lits) if implied else f.atmost(lits, 1)
    return v


def symbols_side(f, v, q):
    """Satz S1 for a side: the q-1 objects over the pair {0,1} carry all
    colours once; name them 0..q-2 (triples 01z by z, then the pair)."""
    objs = [frozenset({0, 1, z}) for z in range(2, q)] + [frozenset({0, 1})]
    for X, S in enumerate(objs):
        f.add([v(S, X)])


def model_one(f, q, a):
    v = colouring(f, 0, q, a.implied, False)
    if a.sym >= 1:
        symbols_side(f, v, q)
    return {"v": v}


def model_two(f, q, a):
    n = q - 1  # index of the other anchor on each side
    vP = colouring(f, 0, q, a.implied, True)
    vQ = colouring(f, 1, q, a.implied, True)
    U = list(range(q - 1))
    B = blocks(U)
    if a.cellenc and not a.nocell:
        # product encoding: z[S,X,Y] = c_P(S)=X & c_Q(S)=Y; per point A of U
        # and cell (X,Y) at most one block through A.
        for A in U:
            through = [S for S in B if A in S]
            for X in range(n):
                for Y in range(n):
                    zs = []
                    for S in through:
                        z = f.var(("z", tuple(sorted(S)), X, Y))
                        zs.append(z)
                    f.amo(zs)
        for S in B:
            for X in range(n):
                for Y in range(n):
                    z = f.var(("z", tuple(sorted(S)), X, Y))
                    f.add([-vP(S, X), -vQ(S, Y), z])
                    if a.cellenc == 2:
                        f.add([-z, vP(S, X)])
                        f.add([-z, vQ(S, Y)])
    for t, u in C(B, 2):
        if len(t & u) != 1 or a.nocell or a.cellenc == 3:
            continue
        e0 = f.new()
        e1 = f.new()
        for X in range(n):
            f.add([-vP(t, X), -vP(u, X), e0])
            f.add([-vQ(t, X), -vQ(u, X), e1])
        f.add([-e0, -e1])
    if a.sym >= 1:
        symbols_side(f, vP, q)
        symbols_side(f, vQ, q)
    if a.sym >= 3 and q % 2:
        # Satz S5: residual matchings of point 0 on both sides fixed
        M, N = layout_two(q, cases_two(q)[a.case])
        for x, y in M:
            same(f, vP, {0, x}, {0, y}, n)
        for x, y in N:
            same(f, vQ, {0, x}, {0, y}, n)
        if a.sym >= 4:
            # Satz S6: point 0 minimises the length l of the cycle through
            # the other anchor in M_A + N_A; forbid l' < l at every A.
            l = cases_two(q)[a.case][0]
            star = q - 1
            for A in U:
                pts = [x for x in U if x != A]
                mv, nv = {}, {}

                def eqv(side, v, x, y, cache):
                    k = frozenset((x, y))
                    if k not in cache:
                        g = cache[k] = f.new()
                        for X in range(n):
                            f.add([-v({A, x}, X), -v({A, y}, X), g])
                    return cache[k]
                for ll in range(2, l, 2):
                    if ll > 6:
                        break
                    for inner in permutations(pts, ll - 1):
                        cyc = [star] + list(inner) + [star]
                        cl = []
                        for i in range(ll):
                            if i % 2 == 0:
                                cl.append(-eqv(0, vP, cyc[i], cyc[i + 1], mv))
                            else:
                                cl.append(-eqv(1, vQ, cyc[i], cyc[i + 1], nv))
                        f.add(cl)
    elif a.sym >= 2 and q % 2:
        # Satz S3: residual matching of point 0 on side P is standard:
        # {1,2},{3,4},...,{q-4,q-3},{q-2,Q}  (Q = q-1 on side P)
        for b in range(1, q - 3, 2):
            same(f, vP, {0, b}, {0, b + 1}, n)
        same(f, vP, {0, q - 2}, {0, q - 1}, n)
    return {"vP": vP, "vQ": vQ}


def same(f, v, S, T, n):
    for X in range(n):
        f.add([-v(S, X), v(T, X)])
        f.add([v(S, X), -v(T, X)])


# ------------------------------------------------------------------ skeleton
def model_skel(f, q, a, pairs_only=False):
    coords = list(range(q + 1))
    words = [frozenset(t) for t in C(coords, 2)]
    if not pairs_only:
        words += [frozenset(t) for t in C(coords, 3)]
    vals = range(1, q)

    def w(S, x, c):
        return f.var(("w", tuple(sorted(S)), x, c))

    for S in words:
        for x in coords:
            if x not in S:
                f.exactly_one([w(S, x, c) for c in vals])
    agree = {}
    for S, T in C(words, 2):
        h = len(S & T)
        cap = 2 - h
        if pairs_only and h == 0 and not a.disjoint:
            continue
        outside = [x for x in coords if x not in S | T]
        if cap >= len(outside):
            continue
        need_def = (q % 2 == 1 and a.implied and len(S) == 2 and len(T) == 2
                    and h == 1)
        flags = []
        for x in outside:
            if cap == 0:
                for c in vals:
                    f.add([-w(S, x, c), -w(T, x, c)])
                continue
            g = f.var(("g", tuple(sorted(S)), tuple(sorted(T)), x))
            agree[(S, T, x)] = g
            flags.append(g)
            for c in vals:
                f.add([-w(S, x, c), -w(T, x, c), g])
                if need_def:
                    f.add([-g, -w(S, x, c), w(T, x, c)])
                    f.add([-g, w(S, x, c), -w(T, x, c)])
        if cap:
            f.atmost(flags, cap)
            if need_def:
                f.add(flags)  # exactly one further agreement (odd q)
    if a.implied and not pairs_only:
        # permutation (ALO): words over pair e take every value at x
        for e in C(coords, 2):
            e = frozenset(e)
            for x in coords:
                if x in e:
                    continue
                grp = [e] + [e | {z} for z in coords if z not in e and z != x]
                for c in vals:
                    f.add([w(S, x, c) for S in grp])
    if a.implied or pairs_only:
        # residual degree at column x, point A
        for x in coords:
            for A in coords:
                if A == x:
                    continue
                for c in vals:
                    lits = [w({A, B}, x, c) for B in coords if B not in (A, x)]
                    if q % 2:
                        if a.implied:
                            f.zero_or_two(lits)
                        else:
                            f.atmost(lits, 2)
                    elif not pairs_only:
                        f.exactly_one(lits)
    if a.sym >= 1 and not pairs_only:
        # Satz S1: per column x, the words over the first pair {a,b} not
        # containing x get the values 1..q-1 in a fixed order.
        for x in coords:
            p, r = [i for i in coords if i != x][:2]
            grp = [frozenset({p, r, z}) for z in coords
                   if z not in (p, r, x)] + [frozenset({p, r})]
            for c, S in zip(vals, grp):
                f.add([w(S, x, c)])
    if a.sym >= 2 and q % 2:
        # Satz S2: near-one-factor M_3 of point 0 is {12,45,67,...}
        M = [(1, 2)] + [(b, b + 1) for b in range(4, q, 2)]
        if a.sym >= 3:
            # Satz S4: (M_3, M_1) of point 0 in canonical position
            M, M1 = layout_skel(q, cases_skel(q)[a.case])
            for B, B2 in M1:
                for c in vals:
                    f.add([-w({0, B}, 1, c), w({0, B2}, 1, c)])
                    f.add([w({0, B}, 1, c), -w({0, B2}, 1, c)])
        for B, B2 in M:
            for c in vals:
                f.add([-w({0, B}, 3, c), w({0, B2}, 3, c)])
                f.add([w({0, B}, 3, c), -w({0, B2}, 3, c)])
        if a.sym >= 4:
            # Satz S6: (0, 3, 1) minimises the path length p over all
            # (A, C, B); forbid shorter paths (only p' = 3, 5 are encoded).
            p = cases_skel(q)[a.case][0]

            def G(A, x, y, col):
                S, T = frozenset({A, x}), frozenset({A, y})
                return agree.get((S, T, col)) or agree[(T, S, col)]
            for A in coords:
                rest = [x for x in coords if x != A]
                for B in rest:
                    for Cc in rest:
                        if Cc == B:
                            continue
                        mid = [x for x in rest if x not in (B, Cc)]
                        for plen in (3, 5):
                            if plen >= p:
                                continue
                            for inner in permutations(mid, plen - 2):
                                path = [B] + list(inner) + [Cc]
                                cl = []
                                for i in range(plen - 1):
                                    col = Cc if i % 2 == 0 else B
                                    cl.append(-G(A, path[i], path[i + 1],
                                                 col))
                                f.add(cl)
    return {"w": w, "words": words}


def build(argv):
    """Build (CNF, info, args) for an argument list (used by controls.py)."""
    a = parser().parse_args(argv)
    f = CNF()
    if a.model == "one":
        info = model_one(f, a.q, a)
    elif a.model == "two":
        info = model_two(f, a.q, a)
    else:
        info = model_skel(f, a.q, a, pairs_only=a.model == "pairs")
    return f, info, a


def parser():
    ap = argparse.ArgumentParser()
    ap.add_argument("model", choices=["one", "two", "skel", "pairs"])
    ap.add_argument("q", type=int)
    ap.add_argument("--sym", type=int, default=1)
    ap.add_argument("--implied", type=int, default=1)
    ap.add_argument("--disjoint", type=int, default=0)
    ap.add_argument("--cellenc", type=int, default=0,
                    help="two: add product cell encoding (1, 2 = with "
                    "reverse implications, 3 = product only)")
    ap.add_argument("--nocell", type=int, default=0,
                    help="two: drop the cell condition (control only)")
    ap.add_argument("--case", type=int, default=0,
                    help="case index for --sym 3 (see --list-cases)")
    ap.add_argument("--out")
    return ap


def main():
    if sys.argv[1:2] == ["--list-cases"]:
        q = int(sys.argv[2])
        for i, c in enumerate(cases_skel(q)):
            print("skel", q, i, c, layout_skel(q, c))
        for i, c in enumerate(cases_two(q)):
            print("two", q, i, c, layout_two(q, c))
        return
    f, info, a = build(sys.argv[1:])
    q = a.q
    nbase = len(f.clauses)
    out = open(a.out, "w") if a.out else sys.stdout
    f.dimacs(out, comment=[
        "t4_sat encode.py model=%s q=%d sym=%d implied=%d disjoint=%d"
        " case=%d" % (a.model, q, a.sym, a.implied, a.disjoint, a.case),
        "base clauses %d, fixed %d" % (nbase, len(f.clauses) - nbase)])
    if a.out:
        out.close()
    print("model=%s q=%d vars=%d clauses=%d" %
          (a.model, q, f.n, len(f.clauses)), file=sys.stderr)


if __name__ == "__main__":
    main()
