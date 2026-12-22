#!/usr/bin/env python3
"""Cubes (case split on first variables) for encode.py --sym 3, odd q.

  python3 cubes.py MODEL Q CASE OUTDIR [--check]

two:  cube = colours of the (q-1)/2 residual classes at point 0 on side P
      (the class of the pair {0,1} has colour q-2 by Satz S1; the other
      classes get distinct colours from 0..q-3).
skel: cube = values of the (q-1)/2 classes of M_3 at column 3 (the class
      {1,2} has value q-1 by Satz S1; the others distinct from 1..q-2).

Writes OUTDIR/base.cnf, OUTDIR/cubes.icnf (one line 'a lits 0' per cube)
and OUTDIR/taut.cnf = base + one clause (negated cube) per cube.  taut.cnf
must be UNSAT: then the cubes cover every model of base.cnf (checked with
its own certificate).
"""

import os
import sys
from itertools import permutations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import encode  # noqa: E402


def cube_list(model, q, case):
    f, info, a = encode.build([model, str(q), "--sym", "3", "--case",
                               str(case)])
    cubes = []
    if model == "two":
        M, N = encode.layout_two(q, encode.cases_two(q)[case])
        # classes at point 0 on side P are the edges of M (in point labels
        # of side P, other anchor = q-1); class containing 1 is fixed.
        free = [e for e in M if 1 not in e]
        for cols in permutations(range(q - 2), len(free)):
            lits = []
            for (x, y), X in zip(free, cols):
                lits.append(f.names[("c", 0, tuple(sorted((0, x))), X)])
            cubes.append(lits)
    else:
        M3, M1 = encode.layout_skel(q, encode.cases_skel(q)[case])
        free = [e for e in M3 if 1 not in e]
        for vals in permutations(range(1, q - 1), len(free)):
            lits = []
            for (x, y), c in zip(free, vals):
                lits.append(f.names[("w", tuple(sorted((0, x))), 3, c)])
            cubes.append(lits)
    return f, cubes


def main():
    model, q, case, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), \
        sys.argv[4]
    os.makedirs(out, exist_ok=True)
    f, cubes = cube_list(model, q, case)
    head = ["t4_sat cubes.py %s q=%d case=%d" % (model, q, case)]
    with open(os.path.join(out, "base.cnf"), "w") as g:
        f.dimacs(g, comment=head)
    with open(os.path.join(out, "cubes.icnf"), "w") as g:
        for c in cubes:
            g.write("a " + " ".join(map(str, c)) + " 0\n")
    nb = len(f.clauses)
    for c in cubes:
        f.add([-x for x in c])
    with open(os.path.join(out, "taut.cnf"), "w") as g:
        f.dimacs(g, comment=head + ["base + negated cubes (%d)" % len(cubes)])
    print("%s q=%d case=%d: %d cubes, base %d clauses" %
          (model, q, case, len(cubes), nb))


if __name__ == "__main__":
    main()
