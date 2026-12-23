#!/usr/bin/env python3
"""Independent check of rim.c (Satz R1/R2 in T4_CUBES_OPUS.md).

  python3 check_rims.py N RIMS

1. counts the normalised rims for K_N by its own enumeration (colour classes
   filled one colour at a time as matchings, not edge by edge as in rim.c);
2. checks every representative in RIMS against the definition;
3. generates the full orbit of every representative (all N! vertex
   permutations, colours re-normalised at the new vertex 0), checks that the
   orbits are pairwise disjoint, that each has the size printed by rim.c,
   and that their union has exactly the number of elements counted in 1.
Then the representatives cover every rim up to point and colour names.
"""
import sys
from itertools import permutations

sys.path.insert(0, __import__("os").path.dirname(__file__))
import rimcases  # noqa: E402


def count_normalised(N):
    """rims with r(0,B) = B-1: colour X (X < N-1) already contains edge
    {0, X+1}; colour N-1 does not touch 0.  Fill colours 0, 1, ..., N-1 in
    turn with matchings on the free edges among 1..N-1 so that every edge is
    used once and every class gets N/2 or N/2 - 1 edges.  Pruning: every
    vertex has degree N-1, so it misses exactly one of the N colours."""
    edges = [(a, b) for a in range(1, N) for b in range(a + 1, N)]
    used = set()
    total = 0
    miss = [0] * N   # colours closed so far that miss vertex v (at most 1)

    def fill(X, start, covered, size, nleft):
        nonlocal total
        # covered: vertices already met by colour X
        if X == N:
            if nleft == 0:
                total += 1
            return
        # option: close colour X here
        if size in (N // 2, N // 2 - 1):
            # remaining colours N-1-X must still absorb nleft edges: each
            # absorbs at most N/2 (colour N-1) or N/2 - 1 (others)
            rest = N - 1 - X
            cap = (rest - 1) * (N // 2 - 1) + N // 2 if rest else 0
            out = [v for v in range(N) if v not in covered]
            for v in out:
                miss[v] += 1
            if nleft <= cap and all(miss[v] <= 1 for v in out):
                nc = {0, X + 2} if X + 1 < N - 1 else set()
                fill(X + 1, 0, nc, 1 if X + 1 < N - 1 else 0, nleft)
            for v in out:
                miss[v] -= 1
        if size >= N // 2:
            return
        for i in range(start, len(edges)):
            a, b = edges[i]
            if (a, b) in used or a in covered or b in covered:
                continue
            used.add((a, b))
            fill(X, i + 1, covered | {a, b}, size + 1, nleft - 1)
            used.discard((a, b))
    fill(0, 0, {0, 1}, 1, len(edges))
    return total


def encode(r, N):
    x = 0
    for a in range(1, N):
        for b in range(a + 1, N):
            x = x * N + r[(a, b)]
    return x


def image(r, N, perm):
    """vertex v -> perm[v], then colours renamed so that r'(0, B) = B - 1"""
    inv = [0] * N
    for v in range(N):
        inv[perm[v]] = v
    o0 = inv[0]

    def old(a, b):
        return r[(a, b) if a < b else (b, a)]
    ren = {old(o0, inv[B]): B - 1 for B in range(1, N)}
    (miss,) = set(range(N)) - set(ren)
    ren[miss] = N - 1
    return {(a, b): ren[old(inv[a], inv[b])]
            for a in range(N) for b in range(a + 1, N)}


def main():
    N, path = int(sys.argv[1]), sys.argv[2]
    total = count_normalised(N)
    print("independent count of normalised rims, N=%d: %d" % (N, total))
    reps = rimcases.read_rims(path, N)
    sizes = [int(l.split()[1]) for l in open(path) if l.startswith("rep ")]
    seen = set()
    ok = True
    for r, s in zip(reps, sizes):
        ok &= rimcases.check_rim(r, N)
        orb = set()
        for perm in permutations(range(N)):
            orb.add(encode(image(r, N, perm), N))
        if len(orb) != s or orb & seen:
            ok = False
            print("orbit mismatch", len(orb), s, len(orb & seen))
        seen |= orb
    print("representatives %d, orbit sizes ok, disjoint: %s, union %d" %
          (len(reps), ok, len(seen)))
    ok &= len(seen) == total
    print("COVER %s" % ("OK" if ok else "FAIL"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
