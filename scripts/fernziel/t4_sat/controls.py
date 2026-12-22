#!/usr/bin/env python3
"""Positive and negative controls for encode.py.

  python3 controls.py harmonic Q...      Gemini's harmonic pair words
  python3 controls.py c5 FILE [N]        Astra's C5 colourings (q = 11)
  python3 controls.py genuine            genuine object at q = 3
  python3 controls.py free MODEL Q SYM   solve, decode, check model independently

Every SAT answer is decoded and re-checked by the plain Python checkers
below, which only use the definitions (not the CNF).  CADICAL must point to
a CaDiCaL binary.
"""

import os
import subprocess
import sys
import tempfile
from itertools import combinations as C

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import encode  # noqa: E402

CADICAL = os.environ.get("CADICAL", "cadical")


# ------------------------------------------------------------ finite fields
def gf(q):
    """add/mul tables of GF(q) for q prime or q = 9 (= GF(3)[i], i^2 = -1)."""
    if q == 9:
        el = [(a, b) for a in range(3) for b in range(3)]
        ix = {e: k for k, e in enumerate(el)}
        add = [[ix[((a[0] + b[0]) % 3, (a[1] + b[1]) % 3)] for b in el]
               for a in el]
        mul = [[ix[((a[0] * b[0] - a[1] * b[1]) % 3,
                    (a[0] * b[1] + a[1] * b[0]) % 3)] for b in el] for a in el]
    else:
        assert all(q % p for p in range(2, q))
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
    neg = [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]
    inv = [None] + [next(b for b in range(q) if mul[a][b] == 1)
                    for a in range(1, q)]
    return add, mul, neg, inv


def harmonic(q):
    """Pair words on P^1(F_q) (index q = infinity), values in F_q^*/{+-1}
    labelled 1..(q-1)/2.  (x_AB)_C = class(u_B - u_A), u = h_C^{-1},
    h_inf(x) = x, h_C(x) = C - 1/x, i.e. u_y = 1/(C - y), u_inf = 0."""
    add, mul, neg, inv = gf(q)
    INF = q
    label, k = {}, 0
    for d in range(1, q):
        if d not in label:
            k += 1
            label[d] = label[neg[d]] = k

    def u(C, y):
        if C == INF:
            return y
        if y == INF:
            return 0
        return inv[add[C][neg[y]]]

    words = {}
    for A, B in C(range(q + 1), 2):
        w = []
        for X in range(q + 1):
            if X in (A, B):
                w.append(0)
            else:
                w.append(label[add[u(X, B)][neg[u(X, A)]]])
        words[frozenset((A, B))] = w
    return words


def genuine3():
    """q = 3: Laguerre plane rows (a,b,c,a+b+c) mod 3, arc word (0,0,0,1);
    after renaming column 3 the arc is 0.  x_S = the row with zero set S."""
    q = 3
    rows = [(a, b, c, (a + b + c - 1) % 3)
            for a in range(3) for b in range(3) for c in range(3)]
    words = {}
    for r in rows:
        S = frozenset(i for i in range(4) if r[i] == 0)
        assert len(S) <= 3
        if len(S) in (2, 3):
            assert S not in words
            words[S] = list(r)
    assert len(words) == 6 + 4
    return words


# ------------------------------------------------------------- checkers
def agree(a, b):
    return sum(x == y for x, y in zip(a, b))


def check_words(words, q, pairs_only=False, disjoint=True, implied=True):
    """Definitions of the skeleton (or its pair part); returns list of
    violations (empty = ok)."""
    bad = []
    co = range(q + 1)
    for S, w in words.items():
        if len(w) != q + 1 or any((w[x] == 0) != (x in S) for x in co) or \
                any(not 0 <= v < q for v in w):
            bad.append(("zeros/range", sorted(S)))
    for (S, a), (T, b) in C(words.items(), 2):
        h = len(S & T)
        if h == 0 and not disjoint:
            continue
        if agree(a, b) > 2:
            bad.append(("agree>2", sorted(S), sorted(T), agree(a, b)))
    if implied and q % 2:
        for x in co:
            for A in co:
                if A == x:
                    continue
                cnt = {}
                for B in co:
                    if B not in (A, x):
                        c = words[frozenset((A, B))][x]
                        cnt[c] = cnt.get(c, 0) + 1
                if any(v not in (0, 2) for v in cnt.values()):
                    bad.append(("degree", x, A))
        for A in co:
            for B, B2 in C([b for b in co if b != A], 2):
                if agree(words[frozenset((A, B))],
                         words[frozenset((A, B2))]) != 2:
                    bad.append(("exactly-one", A, B, B2))
    return bad


def check_side(col, q):
    """col: dict block (frozenset of points 0..q-1) -> colour 0..q-2."""
    bad = []
    pts = range(q)
    for e in C(pts, 2):
        e = frozenset(e)
        cols = [col[e]] + [col[e | {z}] for z in pts if z not in e]
        if sorted(cols) != list(range(q - 1)):
            bad.append(("pair-eq", sorted(e)))
    for A in pts:
        cnt = {}
        for B in pts:
            if B != A:
                c = col[frozenset((A, B))]
                cnt[c] = cnt.get(c, 0) + 1
        for X in range(q - 1):
            d = cnt.get(X, 0)
            if (q % 2 and d not in (0, 2)) or (q % 2 == 0 and d != 1):
                bad.append(("degree", A, X, d))
    return bad


def check_two(cP, cQ, q):
    bad = check_side(cP, q) + check_side(cQ, q)
    U = range(q - 1)
    B = [frozenset(t) for k in (2, 3) for t in C(U, k)]
    for t, u in C(B, 2):
        if len(t & u) == 1 and cP[t] == cP[u] and cQ[t] == cQ[u]:
            bad.append(("cell", sorted(t), sorted(u)))
    return bad


def sides_from_words(words, q, P, Q=None):
    """Colouring at generator P (and Q) from skeleton words.  Points of a side
    are renumbered 0..q-1 with the other anchor last."""
    co = [x for x in range(q + 1) if x != P]
    if Q is not None:
        co = [x for x in co if x != Q] + [Q]
    ren = {x: i for i, x in enumerate(co)}
    col = {}
    for S, w in words.items():
        if P in S:
            continue
        col[frozenset(ren[x] for x in S)] = w[P] - 1
    return col


# ------------------------------------------------------------- solving
def solve(f, units=(), proof=False):
    with tempfile.TemporaryDirectory() as d:
        cnf = os.path.join(d, "f.cnf")
        with open(cnf, "w") as g:
            f.dimacs(g)
            for u in units:
                g.write("%d 0\n" % u)
        # header clause count must include units: rewrite
        txt = open(cnf).read().split("\n", 1)
        nv, nc = f.n, len(f.clauses) + len(units)
        open(cnf, "w").write("p cnf %d %d\n" % (nv, nc) + txt[1])
        r = subprocess.run([CADICAL, "-q", cnf], capture_output=True, text=True)
    status = None
    model = set()
    for line in r.stdout.splitlines():
        if line.startswith("s "):
            status = line[2:].strip()
        elif line.startswith("v "):
            model.update(int(x) for x in line[2:].split() if int(x) > 0)
    return status, model


def units_words(f, words, q):
    us = []
    for S, w in words.items():
        for x in range(q + 1):
            if x in S:
                continue
            for c in range(1, q):
                v = f.names.get(("w", tuple(sorted(S)), x, c))
                if v is not None:
                    us.append(v if w[x] == c else -v)
    return us


def units_side(f, col, side, q):
    us = []
    for S, X in col.items():
        for Y in range(q - 1):
            v = f.names[("c", side, tuple(sorted(S)), Y)]
            us.append(v if X == Y else -v)
    return us


def decode_words(f, model, q, pairs_only):
    words = {}
    sizes = (2,) if pairs_only else (2, 3)
    for k in sizes:
        for S in C(range(q + 1), k):
            w = []
            for x in range(q + 1):
                if x in S:
                    w.append(0)
                else:
                    vs = [c for c in range(1, q)
                          if f.names[("w", S, x, c)] in model]
                    assert len(vs) == 1
                    w.append(vs[0])
            words[frozenset(S)] = w
    return words


def decode_side(f, model, side, q):
    col = {}
    for k in (2, 3):
        for S in C(range(q), k):
            vs = [X for X in range(q - 1)
                  if f.names[("c", side, S, X)] in model]
            assert len(vs) == 1
            col[frozenset(S)] = vs[0]
    return col


def report(tag, expect, status, bad=None):
    ok = status == expect and not bad
    print("%-58s expect=%-13s got=%-13s check=%s  %s" % (
        tag, expect, status, "-" if bad is None else
        ("ok" if not bad else "FAIL %s" % bad[:3]), "PASS" if ok else "FAIL"),
        flush=True)
    return ok


# ------------------------------------------------------------- controls
def ctl_harmonic(qs):
    ok = True
    for q in qs:
        H = harmonic(q)
        bad = check_words(H, q, pairs_only=True, disjoint=False)
        ok &= report("harmonic q=%d: definitions (pairs, no disjoint)" % q,
                     "n/a", "n/a", bad)
        dis = max(agree(H[e], H[g]) for e, g in C(H, 2) if not e & g)
        print("   harmonic q=%d: max agreements of disjoint pair words = %d"
              " (skeleton bound 2)" % (q, dis))
        for args, expect in (
                (["pairs", str(q), "--sym", "0"], "SATISFIABLE"),
                (["pairs", str(q), "--sym", "0", "--disjoint", "1"],
                 "SATISFIABLE" if dis <= 2 else "UNSATISFIABLE"),
                (["skel", str(q), "--sym", "0"], None)):
            f, _, _ = encode.build(args)
            st, m = solve(f, units_words(f, H, q))
            if expect is None:
                print("   harmonic q=%d fixed in full skeleton (x_T free): %s"
                      % (q, st), flush=True)
                continue
            ok &= report("harmonic q=%d units in %s" % (q, " ".join(args)),
                         expect, st)
    return ok


def read_c5(path, q=11):
    trip = sorted(C(range(q), 3), key=lambda t: sum(1 << x for x in t))
    for line in open(path):
        s = list(map(int, line.strip()))
        col = {frozenset(t): s[i] for i, t in enumerate(trip)}
        for e in C(range(q), 2):
            e = frozenset(e)
            used = {col[e | {z}] for z in range(q) if z not in e}
            (miss,) = set(range(q - 1)) - used
            col[e] = miss
        yield col


def normalise(col, q):
    """rename colours so that the objects over {0,1} get 0..q-2 (Satz S1)."""
    objs = [frozenset({0, 1, z}) for z in range(2, q)] + [frozenset({0, 1})]
    pi = {col[S]: X for X, S in enumerate(objs)}
    return {S: pi[X] for S, X in col.items()}


def ctl_c5(path, count):
    ok = True
    q = 11
    for i, col in enumerate(read_c5(path)):
        if i >= count:
            break
        bad = check_side(col, q)
        for sym, c in ((0, col), (1, normalise(col, q))):
            f, _, _ = encode.build(["one", "11", "--sym", str(sym)])
            st, _ = solve(f, units_side(f, c, 0, q))
            ok &= report("C5 colouring #%d in one-generator model sym=%d"
                         % (i, sym), "SATISFIABLE", st, bad)
    return ok


def ctl_genuine():
    ok = True
    q = 3
    W = genuine3()
    ok &= report("genuine q=3 words: skeleton definitions", "n/a", "n/a",
                 check_words(W, q))
    for model in ("skel", "pairs"):
        f, _, _ = encode.build([model, "3", "--sym", "0", "--disjoint", "1"])
        st, _ = solve(f, units_words(f, W, q))
        ok &= report("genuine q=3 units in %s sym=0" % model,
                     "SATISFIABLE", st)
    cP = sides_from_words(W, q, 3)
    f, _, _ = encode.build(["one", "3", "--sym", "0"])
    st, _ = solve(f, units_side(f, cP, 0, q))
    ok &= report("genuine q=3 units in one sym=0", "SATISFIABLE", st,
                 check_side(cP, q))
    cP = sides_from_words(W, q, 3, 2)
    cQ = sides_from_words(W, q, 2, 3)
    f, _, _ = encode.build(["two", "3", "--sym", "0"])
    st, _ = solve(f, units_side(f, cP, 0, q) + units_side(f, cQ, 1, q))
    ok &= report("genuine q=3 units in two sym=0", "SATISFIABLE", st,
                 check_two(cP, cQ, q))
    return ok


def ctl_free(model, q, sym):
    args = [model, str(q), "--sym", str(sym)]
    f, _, a = encode.build(args)
    st, m = solve(f)
    bad = None
    if st == "SATISFIABLE":
        if model in ("skel", "pairs"):
            W = decode_words(f, m, q, model == "pairs")
            bad = check_words(W, q, pairs_only=model == "pairs",
                              disjoint=model == "skel" or a.disjoint)
        elif model == "one":
            bad = check_side(decode_side(f, m, 0, q), q)
        else:
            bad = check_two(decode_side(f, m, 0, q), decode_side(f, m, 1, q),
                            q)
    print("free %-30s %s  check=%s" % (" ".join(args), st,
          "-" if bad is None else ("ok" if not bad else bad[:3])), flush=True)
    return st, bad


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "harmonic":
        sys.exit(0 if ctl_harmonic(list(map(int, sys.argv[2:]))) else 1)
    if cmd == "c5":
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 5
        sys.exit(0 if ctl_c5(sys.argv[2], n) else 1)
    if cmd == "genuine":
        sys.exit(0 if ctl_genuine() else 1)
    if cmd == "free":
        st, bad = ctl_free(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
        sys.exit(0 if not bad else 1)



# ------------------------------------------------- canonical forms (S1-S6)
def canon_words(words, q):
    """Satz S2/S4/S6 on pair words: pick (A, C, B) with minimal path length
    p, relabel coordinates (A -> 0, C -> 3, B -> 1, partner -> 2, path,
    cycles by non-increasing length).  Returns (case index, relabelled)."""
    co = range(q + 1)

    def M(A, C):
        d = {}
        rest = [x for x in co if x not in (A, C)]
        for x, y in C2(rest):
            if words[frozenset((A, x))][C] == words[frozenset((A, y))][C]:
                d[x], d[y] = y, x
        assert len(d) == q - 1
        return d
    best = None
    for A in co:
        for Cc in co:
            if Cc == A:
                continue
            mc = M(A, Cc)
            for B in co:
                if B in (A, Cc):
                    continue
                mb = M(A, B)
                path = [B]
                while path[-1] != Cc:
                    nx = (mc if len(path) % 2 == 1 else mb)[path[-1]]
                    path.append(nx)
                if best is None or len(path) < best[0]:
                    best = (len(path), A, Cc, B, path, mc, mb)
    p, A, Cc, B, path, mc, mb = best
    pi = {A: 0, B: 1, path[1]: 2, Cc: 3}
    for k, v in enumerate(path[2:-1]):
        pi[v] = 4 + k
    cycles, done = [], set(pi)
    for s0 in co:
        if s0 in done:
            continue
        c, i = [s0], 0
        while True:
            nx = (mc if i % 2 == 0 else mb)[c[-1]]
            if nx == s0:
                break
            c.append(nx)
            i += 1
        done.update(c)
        cycles.append(c)
    cycles.sort(key=len, reverse=True)
    nxt = p + 1
    for c in cycles:
        for k, v in enumerate(c):
            pi[v] = nxt + k
        nxt += len(c)
    case = (p, [len(c) for c in cycles])
    k = encode.cases_skel(q).index(case)
    new = {}
    for S, w in words.items():
        nw = [0] * (q + 1)
        for x in co:
            nw[pi[x]] = w[x]
        new[frozenset(pi[x] for x in S)] = nw
    return k, new


def C2(xs):
    return C(xs, 2)


def canon_two(cP, cQ, q):
    """Satz S1/S5/S6 on a pair of side colourings (points 0..q-2 = U,
    q-1 = other anchor): point of minimal l -> 0, layout of S5, colour
    normalisation of S1 on each side."""
    star = q - 1
    U = range(q - 1)

    def mt(col, A):
        d = {}
        pts = [x for x in range(q) if x != A]
        for x, y in C2(pts):
            if col[frozenset((A, x))] == col[frozenset((A, y))]:
                d[x], d[y] = y, x
        return d
    best = None
    for A in U:
        m, nn = mt(cP, A), mt(cQ, A)
        c, i = [star], 0
        while True:
            nx = (m if i % 2 == 0 else nn)[c[-1]]
            if nx == star:
                break
            c.append(nx)
            i += 1
        ln = max(len(c), 2) if len(c) > 1 else 2
        if m[star] == nn[star]:
            c, ln = [star, m[star]], 2
        if best is None or ln < best[0]:
            best = (ln, A, m, nn, c)
    ln, A, m, nn, c0 = best
    pi = {A: 0, star: star}
    for k, v in enumerate(c0[1:]):
        pi[v] = 1 + k
    cycles, done = [], set(pi) | {A}
    for s0 in U:
        if s0 in done:
            continue
        if m[s0] == nn[s0]:
            c = [s0, m[s0]]
        else:
            c, i = [s0], 0
            while True:
                nx = (m if i % 2 == 0 else nn)[c[-1]]
                if nx == s0:
                    break
                c.append(nx)
                i += 1
        done.update(c)
        cycles.append(c)
    cycles.sort(key=len, reverse=True)
    nxt = len(c0)
    for c in cycles:
        for k, v in enumerate(c):
            pi[v] = nxt + k
        nxt += len(c)
    case = (ln, [len(c) for c in cycles])
    k = encode.cases_two(q).index(case)
    rel = [{frozenset(pi[x] for x in S): X for S, X in col.items()}
           for col in (cP, cQ)]
    return k, [normalise(r, q) for r in rel]


def ctl_symtest(qs):
    """Bring known models of relaxations into the canonical form of the
    symmetry breaking and check them against the CNF with --sym 4:
    harmonic pair words (pairs model; S2, S4, S6) and two independent
    one-generator colourings (two --nocell; S1, S5, S6)."""
    ok = True
    for q in qs:
        k, H = canon_words(harmonic(q), q)
        for sym in (2, 3, 4):
            f, _, _ = encode.build(["pairs", str(q), "--sym", str(sym),
                                    "--case", str(k)])
            st, _ = solve(f, units_words(f, H, q))
            ok &= report("symtest harmonic q=%d canonical (case %d) sym=%d"
                         % (q, k, sym), "SATISFIABLE", st,
                         check_words(H, q, pairs_only=True, disjoint=False))
        if q in (7, 9):
            f0, _, _ = encode.build(["one", str(q), "--sym", "0"])
            for trial in range(3):
                # two different one-generator colourings as sides P and Q
                st, m = solve(f0, [])
                cP = decode_side(f0, m, 0, q)
                st, m = solve(f0, [-f0.names[("c", 0, tuple(sorted(S)), X)]
                                   for S, X in list(cP.items())[:trial + 1]])
                cQ = decode_side(f0, m, 0, q)
                k, (nP, nQ) = canon_two(cP, cQ, q)
                for sym in (1, 3, 4):
                    f, _, _ = encode.build(["two", str(q), "--sym", str(sym),
                                            "--case", str(k), "--nocell", "1"])
                    st, _ = solve(f, units_side(f, nP, 0, q) +
                                  units_side(f, nQ, 1, q))
                    ok &= report("symtest two-nocell q=%d trial %d (case %d) "
                                 "sym=%d" % (q, trial, k, sym), "SATISFIABLE",
                                 st, check_side(nP, q) + check_side(nQ, q))
    return ok


if __name__ == "__main__" and sys.argv[1] == "symtest":
    sys.exit(0 if ctl_symtest(list(map(int, sys.argv[2:]))) else 1)
