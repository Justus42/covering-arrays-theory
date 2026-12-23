#!/usr/bin/env python3
"""Control of the n4 counter in rimcases.n4_skel (Satz R3).

  python3 n4ctl.py RIMS8 IDX...

At q = 9 the words w_S (S of size 2, 3) on column x get exactly-one value
constraints only; the rim at the ordered pair (0, 1) is fixed to orbit
representative IDX (values w_{1A}(0) = m(A)+1, w_{1AB}(0) = r(A,B)+1 on
U = 2..9); n4_skel(bound b, mode min) asks n4 >= b at every ordered pair
except (9, 8).  The other rims are unconstrained, so the CNF is satisfiable
iff b <= n4(IDX): expect SAT for b = n4(IDX), UNSAT for b = n4(IDX) + 1.
"""
import os
import subprocess
import sys
import tempfile
from itertools import combinations as C

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "t4_sat"))
import encode  # noqa: E402
import rimcases as rc  # noqa: E402

q = 9
CAD = os.environ.get("CADICAL", "cadical")


def solve(f):
    with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as g:
        f.dimacs(g)
        p = g.name
    r = subprocess.run([CAD, "-q", p], capture_output=True, text=True)
    os.remove(p)
    return {10: "SATISFIABLE", 20: "UNSATISFIABLE"}.get(r.returncode, "?")


def build(r, b):
    f = encode.CNF()
    coords = list(range(q + 1))

    def w(S, x, c):
        return f.var(("w", tuple(sorted(S)), x, c))
    for k in (2, 3):
        for S in C(coords, k):
            for x in coords:
                if x not in S:
                    f.exactly_one([w(S, x, c) for c in range(1, q)])
    P, Q, U = 0, 1, list(range(2, q + 1))
    m = rc.missing(r, q - 1)
    for A in range(q - 1):
        f.add([w({Q, U[A]}, P, m[A] + 1)])
    for (A, B), c in r.items():
        f.add([w({Q, U[A], U[B]}, P, c + 1)])
    rc.n4_skel(f, q, w, b, "min")
    return f


def main():
    reps = rc.read_rims(sys.argv[1], q - 1)
    ok = True
    for i in map(int, sys.argv[2:]):
        r = reps[i]
        k = rc.n4(r, q - 1)
        for b, want in ((k, "SATISFIABLE"), (k + 1, "UNSATISFIABLE")):
            got = solve(build(r, b))
            ok &= got == want
            print("n4 counter, orbit %3d (n4 = %2d), bound %2d: %-13s %s"
                  % (i, k, b, got, "PASS" if got == want else "FAIL"))
    print("N4CTL %s" % ("OK" if ok else "FAIL"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
