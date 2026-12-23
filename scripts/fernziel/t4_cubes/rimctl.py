#!/usr/bin/env python3
"""Controls for the rim cases (T4_CUBES_OPUS.md, Teil 3).

  python3 rimctl.py [RIMDIR]

* genuine q = 3: Satz R1 holds for the rim at every ordered pair of columns;
* free solve of the q = 3 rim case (skel, --n4 min): SAT, decoded words
  checked with the plain checkers, rim and n4 condition re-checked;
* q = 5 and q = 7: every rim case (skel and two, with and without --n4 min)
  is UNSAT (uncertified here; certified runs: run_all.sh neg).
RIMDIR must hold rims2.txt, rims4.txt, rims6.txt (rim.c output).
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "t4_sat"))
import controls  # noqa: E402
import rimcases  # noqa: E402


def rim_of(W, q, P, Q):
    U = [x for x in range(q + 1) if x not in (P, Q)]
    ix = {A: i for i, A in enumerate(U)}
    r = {}
    for a in range(len(U)):
        for b in range(a + 1, len(U)):
            r[(a, b)] = W[frozenset({Q, U[a], U[b]})][P] - 1
    m = {ix[A]: W[frozenset({Q, A})][P] - 1 for A in U}
    return r, m


def check_R1(W, q):
    bad = []
    N = q - 1
    for P in range(q + 1):
        for Q in range(q + 1):
            if P == Q:
                continue
            r, m = rim_of(W, q, P, Q)
            if not rimcases.check_rim(r, N) or rimcases.missing(r, N) != m:
                bad.append((P, Q))
    return bad


def n4_words(W, q, P, Q):
    r, _ = rim_of(W, q, P, Q)
    return rimcases.n4(r, q - 1)


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
    ok = True
    W = controls.genuine3()
    ok &= controls.report("genuine q=3: Satz R1 at all 12 ordered pairs",
                          "n/a", "n/a", check_R1(W, 3))
    f = rimcases.build("skel", 3, os.path.join(d, "rims2.txt"), 0,
                       ["--n4", "min"])
    st, m = controls.solve(f)
    bad = None
    if st == "SATISFIABLE":
        W2 = controls.decode_words(f, m, 3, False)
        bad = controls.check_words(W2, 3) + check_R1(W2, 3)
        k = n4_words(W2, 3, 3, 2)
        bad += [x for x in range(4) for y in range(4)
                if x != y and n4_words(W2, 3, x, y) < k]
    ok &= controls.report("free q=3 rim case 0 skel --n4 min", "SATISFIABLE",
                          st, bad)
    for q in (5, 7):
        path = os.path.join(d, "rims%d.txt" % (q - 1))
        n = len(rimcases.read_rims(path, q - 1))
        for model in ("skel", "two"):
            for extra in ([], ["--n4", "min"]):
                if model == "two" and extra:
                    continue
                for i in range(n):
                    f = rimcases.build(model, q, path, i, list(extra))
                    st, _ = controls.solve(f)
                    ok &= controls.report("q=%d rim %d %s %s" % (
                        q, i, model, " ".join(extra)), "UNSATISFIABLE", st)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
