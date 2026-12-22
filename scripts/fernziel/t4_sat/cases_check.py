#!/usr/bin/env python3
"""Exhaustiveness of the case splits of encode.py --sym 3 (Satz S4, S5).

For every admissible configuration the script constructs an explicit
relabelling (fixing the distinguished points) onto the layout of its case
and checks it.  Odd q only.

S4 (skeleton): M  = perfect matching of {1..q} - {3} containing {1,2},
               M' = perfect matching of {1..q} - {1}, edge-disjoint from M.
S5 (two):      M, N = perfect matchings of {1..q-1}; point q-1 fixed.
"""

import sys
from itertools import combinations

sys.path.insert(0, __import__("os").path.dirname(__file__) or ".")
import encode  # noqa: E402


def matchings(vs):
    vs = sorted(vs)
    if not vs:
        yield []
        return
    a = vs[0]
    for b in vs[1:]:
        rest = [v for v in vs if v not in (a, b)]
        for m in matchings(rest):
            yield [(a, b)] + m


def norm(m):
    return sorted(tuple(sorted(e)) for e in m)


def partner(m):
    d = {}
    for a, b in m:
        d[a] = b
        d[b] = a
    return d


def walk(start, first, second, nxt_label, lab):
    """alternating walk from start, first edge from `first`; returns list"""
    seq = [start]
    use = [first, second]
    i = 0
    v = start
    while True:
        w = use[i % 2].get(v)
        if w is None or w == start:
            return seq
        seq.append(w)
        v = w
        i += 1


def check_skel(q):
    V = range(1, q + 1)
    cases = encode.cases_skel(q)
    lay = {(c[0], tuple(c[1])): tuple(map(norm, encode.layout_skel(q, c)))
           for c in cases}
    seen = set()
    count = 0
    for m in matchings([v for v in V if v not in (1, 2, 3)]):
        M = [(1, 2)] + m
        Ms = set(norm(M))
        for M1 in matchings([v for v in V if v != 1]):
            if Ms & set(norm(M1)):
                continue
            count += 1
            pm, p1 = partner(M), partner(M1)
            path = walk(1, pm, p1, None, None)
            assert path[-1] == 3 and len(path) % 2 == 1, path
            pi = {1: 1, 2: 2, 3: 3}
            for k, v in enumerate(path[2:-1]):
                pi[v] = 4 + k
            nxt = len(path) + 1
            cycles, done = [], set(pi)
            for s in V:
                if s not in done:
                    c = walk(s, pm, p1, None, None)
                    done.update(c)
                    cycles.append(c)
            cycles.sort(key=len, reverse=True)
            for c in cycles:
                for k, v in enumerate(c):
                    pi[v] = nxt + k
                nxt += len(c)
            case = (len(path), [len(c) for c in cycles])
            key = (case[0], tuple(case[1]))
            assert key in lay, case
            img = (norm([(pi[a], pi[b]) for a, b in M]),
                   norm([(pi[a], pi[b]) for a, b in M1]))
            tgt = lay[key]
            assert img == tgt, (case, img, tgt)
            seen.add(key)
    print("S4 q=%d: %d configurations, %d cases realised of %d listed"
          % (q, count, len(seen), len(cases)))
    return len(seen) == len(cases)


def check_two(q):
    star = q - 1
    V = range(1, q)
    cases = encode.cases_two(q)
    lay = {}
    for c in cases:
        M, N = encode.layout_two(q, c)
        lay[(c[0], tuple(c[1]))] = (norm(M), norm(N))
    seen = set()
    count = 0
    allm = [norm(m) for m in matchings(list(V))]
    for M in allm:
        pm = partner(M)
        for N in allm:
            pn = partner(N)
            count += 1
            pi = {}

            def cycle(s):
                c = [s]
                v, i = s, 0
                while True:
                    w = (pm if i % 2 == 0 else pn)[v]
                    if w == s and i % 2 == 1:
                        return c
                    if len(c) == 2 and w == s:  # common edge (2-cycle)
                        return c
                    c.append(w)
                    v = w
                    i += 1
            c0 = cycle(star)
            if pm[star] == pn[star]:
                c0 = [star, pm[star]]
            pi[star] = star
            for k, v in enumerate(c0[1:]):
                pi[v] = 1 + k
            nxt = len(c0)
            cyc = []
            left = [v for v in V if v not in pi]
            while left:
                s = left[0]
                c = [s, pm[s]] if pm[s] == pn[s] else cycle(s)
                cyc.append(len(c))
                for k, v in enumerate(c):
                    pi[v] = nxt + k
                nxt += len(c)
                left = [v for v in V if v not in pi]
            # order cycles by length (layout uses non-increasing order):
            # relabel blocks so that longer cycles come first
            key = (len(c0), tuple(sorted(cyc, reverse=True)))
            assert key in lay, key
            seen.add(key)
            # rebuild pi with cycles sorted by length
            pi = {star: star}
            for k, v in enumerate(c0[1:]):
                pi[v] = 1 + k
            nxt = len(c0)
            cycles = []
            left = [v for v in V if v not in pi]
            done = set(pi)
            for s in V:
                if s in done:
                    continue
                c = [s, pm[s]] if pm[s] == pn[s] else cycle(s)
                done.update(c)
                cycles.append(c)
            cycles.sort(key=len, reverse=True)
            for c in cycles:
                for k, v in enumerate(c):
                    pi[v] = nxt + k
                nxt += len(c)
            img = (norm([(pi[a], pi[b]) for a, b in M]),
                   norm([(pi[a], pi[b]) for a, b in N]))
            assert img == lay[key], (key, img, lay[key])
    print("S5 q=%d: %d configurations, %d cases realised of %d listed"
          % (q, count, len(seen), len(cases)))
    return len(seen) == len(cases)


if __name__ == "__main__":
    ok = True
    for q in map(int, sys.argv[1:] or ["5", "7", "9", "11"]):
        ok &= check_two(q)
        ok &= check_skel(q)
    sys.exit(0 if ok else 1)
