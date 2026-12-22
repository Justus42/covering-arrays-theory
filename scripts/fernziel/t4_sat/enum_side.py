#!/usr/bin/env python3
"""Enumerate side-P colourings of the two-generator model (q odd) under the
side-P part of the symmetry breaking (Satz S1 + matching M of S5 at point 0).

  python3 enum_side.py Q CASE SECONDS OUT

Uses CaDiCaL (pysat) with blocking clauses on the colour variables of side
P.  Writes one colouring per line (colours of all blocks in encode order).
Prints the count and whether the enumeration is complete (final UNSAT).
"""

import sys
import time
from itertools import combinations as C

from pysat.solvers import Solver

import encode


def main():
    q, case, secs, out = int(sys.argv[1]), int(sys.argv[2]), \
        float(sys.argv[3]), sys.argv[4]
    f = encode.CNF()
    a = encode.parser().parse_args(["one", str(q), "--sym", "1"])
    v = encode.colouring(f, 0, q, 1, True)
    encode.symbols_side(f, v, q)
    M, _ = encode.layout_two(q, encode.cases_two(q)[case])
    for x, y in M:
        encode.same(f, v, {0, x}, {0, y}, q - 1)
    objs = encode.blocks(range(q))
    keys = [[v(S, X) for X in range(q - 1)] for S in objs]
    s = Solver(name="cadical195", bootstrap_with=f.clauses)
    t0 = time.time()
    n = 0
    done = False
    with open(out, "w") as g:
        while time.time() - t0 < secs:
            if not s.solve():
                done = True
                break
            m = set(x for x in s.get_model() if x > 0)
            cols = [next(X for X in range(q - 1) if ks[X] in m) for ks in keys]
            g.write("".join(map(str, cols)) + "\n")
            s.add_clause([-ks[c] for ks, c in zip(keys, cols)])
            n += 1
            if n % 1000 == 0:
                print("  %d after %.0f s" % (n, time.time() - t0), flush=True)
    print("q=%d case=%d side-P colourings: %d, complete=%s, %.1f s" %
          (q, case, n, done, time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
