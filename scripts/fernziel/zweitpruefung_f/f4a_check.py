#!/usr/bin/env python3
"""Independent witness checker for F4-A (q=3, n=5). Std-lib only, no solver.
For a point set S in [3]^5 it checks (L),(F),(Z) literally and reports the W2 profile:
  heavy faces per orientation (H'), face sizes, types n0,n1,n2 of empty points,
  3-cube sizes, cross cubes with (tau,o), and for every i the kernel in [3]^4
  (b-line g is in the kernel iff the {i,b}-face over g holds >= 2 points), with Q1/Q2.
Usage: f4a_check.py words FILE | f4a_check.py model FILE | f4a_check.py catools FILE"""
import sys
from itertools import product, combinations
from collections import Counter

Q, n = 3, 5
P = list(product(range(Q), repeat=n))

def line(p, c):
    return [p[:c] + (a,) + p[c + 1:] for a in range(Q)]

def face(p, i, j):
    return [p[:i] + (a,) + p[i + 1:j] + (b,) + p[j + 1:] for a in range(Q) for b in range(Q)]

def analyse(S):
    S = set(S)
    r = {}
    r['N'] = len(S)
    occ = lambda p, c: any(y in S for y in line(p, c))
    r['line_viol'] = sum(1 for c in range(n) for p in P if p[c] == 0 and sum(y in S for y in line(p, c)) > 1)
    fsz = Counter(); heavy = Counter(); holes = 0; cellv = 0; tri = 0
    for i, j in combinations(range(n), 2):
        for p0 in P:
            if p0[i] or p0[j]:
                continue
            F = [x for x in face(p0, i, j) if x in S]
            fsz[len(F)] += 1
            holes += (len(F) == 0)
            tri += (len(F) >= 3)
            heavy[i, j] += (len(F) >= 2)
            for p, pp in combinations(F, 2):
                if p[i] == pp[i] or p[j] == pp[j]:
                    continue
                for x in (p[:j] + (pp[j],) + p[j + 1:], pp[:j] + (p[j],) + pp[j + 1:]):
                    for c in range(n):
                        if c not in (i, j) and occ(x, c):
                            cellv += 1
    r['holes'] = holes; r['three_point_faces'] = tri; r['cell_viol'] = cellv
    r['face_sizes'] = dict(sorted(fsz.items()))
    r['Hprime_per_orientation'] = sorted(set(heavy.values())) if len(heavy) == 10 else heavy
    r['H'] = sum(heavy.values())
    typ = Counter(sum(occ(p, c) for c in range(n)) for p in P if p not in S)
    r['types_empty'] = dict(sorted(typ.items()))
    # 3-cubes and cross cubes
    csz = Counter(); cross = Counter()
    for T in combinations(range(n), 3):
        fixedc = [c for c in range(n) if c not in T]
        for vals in product(range(Q), repeat=2):
            cube = [p for p in P if all(p[c] == v for c, v in zip(fixedc, vals))]
            pts = [p for p in cube if p in S]
            csz[len(pts)] += 1
            # heavy face of orientation T\{c} sits at value z with >= 2 points having p[c]==z
            z = {}
            for c in T:
                hv = [v for v in range(Q) if sum(p[c] == v for p in pts) >= 2]
                if hv:
                    z[c] = hv
            if z:
                if len(z) != 3 or any(len(v) != 1 for v in z.values()):
                    cross['irregular'] += 1
                    continue
                u = list(cube[0]); [u.__setitem__(c, z[c][0]) for c in T]; u = tuple(u)
                tau = int(u in S)
                o = sum(occ(u, c) for c in T)  # centre line in direction c = intersection of the two heavy faces containing c
                cross[(tau, o, len(pts))] += 1
    r['cube_sizes'] = dict(sorted(csz.items()))
    r['cross_cubes(tau,o,size)'] = dict(sorted(cross.items(), key=str))
    # kernels
    kern = []
    for i in range(n):
        rest = [c for c in range(n) if c != i]
        L = set()
        for bi, b in enumerate(rest):
            for p in P:
                if p[i] or p[b]:
                    continue
                if sum(x in S for x in face(p, min(i, b), max(i, b))) >= 2:
                    g = tuple(p[c] for c in rest if c != b)
                    L.add((bi, g))
        deg = Counter()
        for bi, g in L:
            for a in range(Q):
                deg[g[:bi] + (a,) + g[bi:]] += 1
        hist = Counter(deg[x] for x in product(range(Q), repeat=4))
        q1 = set(hist) <= {0, 2}
        q2 = all(sum(u != v for u, v in zip(f, g)) >= 2 for (b1, f), (b2, g) in combinations(sorted(L), 2) if b1 == b2)
        kern.append(([sum(1 for b, g in L if b == bi) for bi in range(4)], dict(sorted(hist.items())), q1, q2))
    r['kernels(Hprime_per_dir,deg_hist,Q1,Q2)'] = kern
    r['in_class'] = r['line_viol'] == 0 and holes == 0 and cellv == 0
    return r

def load(kind, path):
    if kind == 'words':
        return [tuple(map(int, w)) for w in open(path).read().split()]
    if kind == 'model':
        t = set()
        for ln in open(path):
            if ln.startswith('v '):
                t.update(int(x) for x in ln.split()[1:] if int(x) > 0)
        return [p for k, p in enumerate(P, 1) if k in t]
    raise SystemExit('kind?')

if __name__ == '__main__':
    kind, path = sys.argv[1], sys.argv[2]
    if kind == 'catools':
        rows = [tuple(map(int, l.split())) for l in open(path) if l.strip()]
        ok = True
        for col in range(len(rows[0])):
            proj = [r[:col] + r[col + 1:] for r in rows]
            S = set(proj)
            res = analyse(S)
            print('omit column', col, 'duplicates', len(proj) - len(S))
            for k, v in res.items():
                print('  ', k, v)
            ok &= res['in_class']
        sys.exit(0 if ok else 1)
    S = load(kind, path)
    assert len(S) == len(set(S))
    print('words', ' '.join(''.join(map(str, p)) for p in sorted(S)))
    res = analyse(S)
    for k, v in res.items():
        print('  ', k, v)
    sys.exit(0 if res['in_class'] else 1)
