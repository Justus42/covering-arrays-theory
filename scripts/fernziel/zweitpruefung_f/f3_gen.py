#!/usr/bin/env python3
"""F3 second check: CNF for kernels in [q]^(q+1).

Definition (from R3_TQ_TEILPERM_ROBUST_FABLE.md §2.1, Lemma G 1-2, and F3_KERN §0):
  family L of axis-parallel lines in Lambda=[q]^(q+1), nonempty;
  Q1: every point of Lambda lies on 0 or 2 lines of L;
  Q2: two distinct parallel lines of L differ in >= 2 of their q fixed coordinates.
  H' = |L_0| (number of lines of direction 0).
Encoding (own, deliberately different in form from the ChatGPT model):
  Q1 as  'even number of chosen lines through p' (direct parity clauses) AND 'no three chosen' (negative 3-clauses).
  Q2 as  pairwise binary exclusion of every Hamming-distance-1 parallel pair.
  cap:   Sinz sequential counter |L_0| <= cap  (only direction 0, no use of G.4).
  symmetry: only the single unit clause x[0,(0,...,0)] (some line exists; permute coordinates to make
           its direction 0 and symbols per coordinate to make its fixed values 0). Non-emptiness follows.
Usage: f3_gen.py q cap out.cnf  -> also writes out.cnf.map (var -> line)."""
import sys
from itertools import product, combinations
from cnf import CNF

def main():
    q, cap, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    n = q + 1
    C = CNF()
    var = {}
    for b in range(n):
        for f in product(range(q), repeat=q):
            var[b, f] = C.new()
    def line_through(p, b):
        return var[b, p[:b] + p[b + 1:]]
    # Q1
    for p in product(range(q), repeat=n):
        xs = [line_through(p, b) for b in range(n)]
        C.even_parity(xs)
        for t in combinations(xs, 3):
            C.add([-v for v in t])
    # Q2: pairs at distance exactly 1 in the fixed coordinates
    for b in range(n):
        for f in product(range(q), repeat=q):
            for j in range(q):
                for v in range(f[j] + 1, q):
                    g = f[:j] + (v,) + f[j + 1:]
                    C.add([-var[b, f], -var[b, g]])
    # cap on direction 0
    C.at_most_k_seq([var[0, f] for f in product(range(q), repeat=q)], cap)
    # symmetry / non-emptiness
    C.add([var[0, (0,) * q]])
    C.write(out, ['F3 kernel q=%d cap=%d (|L_0|<=cap); vars 1..%d are lines' % (q, cap, len(var))])
    with open(out + '.map', 'w') as fh:
        for (b, f), v in sorted(var.items(), key=lambda t: t[1]):
            fh.write('%d %d %s\n' % (v, b, ''.join(map(str, f))))
    print('q', q, 'cap', cap, 'vars', C.nv, 'clauses', len(C.cl))

if __name__ == '__main__':
    main()
