#!/usr/bin/env python3
"""Orbit sizes of S_2(4) and S_3(4) under value permutations per axis and axis permutations
(group of order 4!^3 * 6 = 82944), to compare with the number of minimisers found by the
brute force (enum_q4 '3 full': k=2 34560, k=3 6912)."""
from itertools import permutations
from common import S2, S3

q = 4
P = list(permutations(range(q)))
A = list(permutations(range(3)))


def orbit(S):
    seen = set()
    for ax in A:
        T0 = [tuple(p[ax[i]] for i in range(3)) for p in S]
        for p0 in P:
            for p1 in P:
                for p2 in P:
                    seen.add(frozenset((p0[a], p1[b], p2[c]) for a, b, c in T0))
    return seen


for name, S in (("S_2(4)", S2(q)), ("S_3(4)", S3(q))):
    o = orbit(S)
    print(f"{name}: |S| = {len(S)}, k = {len(S) - q}, orbit size {len(o)}")


def from_mask(m):
    return frozenset((c // 16, c // 4 % 4, c % 4) for c in range(64) if m >> c & 1)


if __name__ == "__main__" and len(__import__("sys").argv) > 1:
    # classify all rho = 1 sets dumped by './enum_q4 3 full dump'
    import sys
    o2, o3 = orbit(S2(q)), orbit(S3(q))
    rest = {}
    for line in open(sys.argv[1]):
        k, m = line.split()[1:]
        S = from_mask(int(m, 16))
        if S in o2 or S in o3:
            continue
        rest.setdefault(k, []).append(S)
    for k, L in rest.items():
        print(f"{k}: {len(L)} minimisers outside the orbits of S_2(4), S_3(4); example {sorted(L[0])}")
        oo = orbit(sorted(L[0]))
        print(f"   orbit size of the example: {len(oo)}; all others in it: {all(S in oo for S in L)}")
