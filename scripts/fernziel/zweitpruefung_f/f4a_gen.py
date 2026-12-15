#!/usr/bin/env python3
"""F4-A second check: CNF for the class of Fable KERN_BELEGUNG §3 at q=3, n=5.

Definition (R3_TQ_KERN_BELEGUNG_FABLE.md §3, F4-A 'Modell'): S subset of [3]^5 with
  (L) every axis line contains at most one point of S;
  (F) every 2-face contains at least one point of S;
  (Z) cell rule: for two points p,p' of S in one 2-face (directions i,j), each of their two cells x
      (x=(p_i,p'_j) and (p'_i,p_j) inside the face) and every third direction c not in {i,j},
      the c-line through x contains no point of S.
  |S| = N exactly.
Encoding (own):
  (L) pairwise binary clauses per line;
  (F) one positive 9-clause per face;
  (Z) literal transcription: for every face, every unordered pair {p,p'} of face points that differ in
      both face coordinates, both cells x, every c not in {i,j}, every point y on the c-line through x
      (including x itself): clause (-p, -p', -y). Pairs on a common line have no cells (they are
      already excluded by (L)).
  |S|=N: two Sinz sequential counters (<= N on s, <= 243-N on not s).
  symmetry: unit clause s[00000] (S nonempty by (F); per-coordinate symbol permutations map any
      point of S to 00000 and preserve (L),(F),(Z),N). No other symmetry breaking.
Usage: f4a_gen.py N out.cnf [--nosym]"""
import sys
from itertools import product, combinations
from cnf import CNF

Q, n = 3, 5

def main():
    N, out = int(sys.argv[1]), sys.argv[2]
    nosym = '--nosym' in sys.argv
    C = CNF()
    P = list(product(range(Q), repeat=n))
    s = {p: C.new() for p in P}
    def line(p, c):
        return [p[:c] + (a,) + p[c + 1:] for a in range(Q)]
    # (L)
    for c in range(n):
        for p in P:
            if p[c] == 0:
                for u, v in combinations(line(p, c), 2):
                    C.add([-s[u], -s[v]])
    # (F) and (Z)
    zc = set()
    for i, j in combinations(range(n), 2):
        others = [c for c in range(n) if c not in (i, j)]
        for p0 in P:
            if p0[i] or p0[j]:
                continue
            face = [p0[:i] + (a,) + p0[i + 1:] for a in range(Q)]
            face = [r[:j] + (b,) + r[j + 1:] for r in face for b in range(Q)]
            C.add([s[r] for r in face])
            for p, pp in combinations(face, 2):
                if p[i] == pp[i] or p[j] == pp[j]:
                    continue
                for x in (p[:j] + (pp[j],) + p[j + 1:], pp[:j] + (p[j],) + pp[j + 1:]):
                    assert x[i] in (p[i], pp[i])
                    for c in others:
                        for y in line(x, c):
                            zc.add(tuple(sorted((s[p], s[pp], s[y]))))
    for t in sorted(zc):
        C.add([-v for v in t])
    xs = [s[p] for p in P]
    C.at_most_k_seq(xs, N)
    C.at_least_k_seq(xs, N)
    if not nosym:
        C.add([s[(0,) * n]])
    C.write(out, ['F4-A q=3 n=5 |S|=%d sym=%s; vars 1..243 = points in lexicographic order' % (N, not nosym)])
    print('N', N, 'vars', C.nv, 'clauses', len(C.cl), 'cell 3-clauses', len(zc))

if __name__ == '__main__':
    main()
