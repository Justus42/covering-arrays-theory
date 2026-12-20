"""Finite column restrictions of L4. Run with Python 3 and SciPy."""
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random

import numpy as np
from scipy.optimize import linprog


def drop(x, ij):
    return tuple(a for i, a in enumerate(x) if i not in ij)


def pool(q):
    r = range(q)
    yield {(a,a,b,b) for a,b in product(r, repeat=2)} | {
        (a,b,a,b) for a,b in product(r, repeat=2)}
    yield {(a,b,c,(-a-b-c) % q) for a,b,c in product(r, repeat=3)}
    rng = Random(226)
    if q == 6:
        # Cover pairs inside the cyclic Latin hypercube.
        candidates = [(a,b,c,(-a-b-c) % q) for a,b,c in product(r, repeat=3)]
        pairs = list(combinations(range(4), 2))
        labels = {x: {(ij, drop(x, ij)) for ij in pairs} for x in candidates}
        for _ in range(24):
            missing = set.union(*labels.values())
            rows = set()
            while missing:
                rng.shuffle(candidates)
                x = max(candidates, key=lambda x: len(labels[x] & missing))
                rows.add(x)
                missing -= labels[x]
            yield rows
        return
    if q == 4:
        base = {(a,b,a^b,a^[0,2,3,1][b]) for a,b in product(r, repeat=2)}
    else:
        base = {(a,b,(a+b)%q,(a+2*b)%q) for a,b in product(r, repeat=2)}
    yield base
    for _ in range(16):
        perms = [rng.sample(r,q) for _ in range(4)]
        extra = sorted(tuple(p[a] for a,p in zip(x,perms)) for x in base)
        extra = [x for x in extra if all(sum(a!=b for a,b in zip(x,y))>=2 for y in base)]
        yield base.union(extra)


def flat(q, rows):
    # V0,...,V4, served triples, unserved triples with 1,2,3 marks
    # (all summed over triples except V), rows, matching capacity.
    lines = [{drop(x,[i]) for x in rows} for i in range(4)]
    assert all(len(s)==len(rows) for s in lines)
    faces = {ij: Counter(drop(x,ij) for x in rows)
             for ij in combinations(range(4),2)}
    assert all(len(c)==q*q for c in faces.values())
    counts = [0]*11
    counts[9] = len(rows)
    counts[10] = sum(m//2 for c in faces.values() for m in c.values())
    for x in product(range(q),repeat=4):
        if x in rows:
            continue
        occ = {i for i in range(4) if drop(x,[i]) in lines[i]}
        counts[len(occ)] += 1
        blind = {ij for ij,c in faces.items() if not occ.intersection(ij)
                 and 2 <= c[drop(x,ij)] < q}
        counts[5] += len(occ)*len(blind)
        for tri in combinations(sorted(set(range(4))-occ),3):
            j = sum(ij in blind for ij in combinations(tri,2))
            if j:
                counts[5+j] += 1
    return counts


def graphs(m):
    # Only marks on triples matter, hence use a smaller explicit library.
    for a in range(m+1):
        yield set(combinations(range(a),2))
        yield {(i,j) for i in range(a) for j in range(a,m)}
        yield {(i,i+1) for i in range(0,a-1,2)}
        yield {(0,i) for i in range(1,a)}


def stars(n):
    for t in range(n+1):
        m = n-t
        v = [comb(t,j)*comb(m,4-j) for j in range(5)]
        seen = set()
        for g in graphs(m):
            h = Counter(sum(e in g for e in combinations(tri,2))
                        for tri in combinations(range(m),3))
            key = t*len(g), h[1], h[2], h[3]
            if key not in seen:
                yield v + list(key)
                seen.add(key)


def solve(q):
    n = q+2
    f = np.array([flat(q,s) for s in pool(q)]).T
    p = np.array(list(stars(n))).T
    # Flat probabilities, outside densities (per ambient point), h/B, M/B.
    a,b = f.shape[1],p.shape[1]
    eq = np.zeros((10,a+b+2))
    eq[:9,:a] = f[:9]/q**4
    eq[5:9,:a] /= 4
    eq[:5,a:a+b] = -p[:5]/comb(n,4)
    eq[5:9,a:a+b] = -p[5:]/comb(n,3)
    eq[9,:a] = 1
    obj = np.zeros(a+b+2)
    obj[:a] = f[9]/q**2-1
    ub = np.zeros((5,len(obj)))
    ub[0] = -2*q*q*obj
    ub[0,-2] = 1-q*q
    ub[1,-2:] = [1,-2]
    ub[2,-2:] = [-1,1]
    ub[3,-1] = 2
    ub[4,-1] = 1
    ub[4,:a] = -comb(q,2)*f[10]/(6*q*q)
    rhs = np.array([1-q,0,0,1,0])
    h = 1-1/q**2  # one red row per four-flat
    result = linprog(obj,ub,rhs,eq,[0]*9+[1],bounds=[(0,None)]*(a+b)+[(h,h),(h/2,h/2)],method='highs')
    assert result.success, result.message
    x = result.x
    assert max(abs(eq@x-([0]*9+[1]))) < 1e-8
    assert max(ub@x-rhs)<1e-8 and min(x)>-1e-8
    print(q,a,b,f'{q*q*result.fun:.8f}',f'{q**q*result.fun:.6f}')


if __name__ == '__main__':
    print('q flats stars d/Q d')
    for q in range(4,8):
        solve(q)

    # Compare independently enumerated columns with the formulas in witness.py.
    for q in (5,7,9,11):
        r = range(q)
        a = {(i,j,(i+j)%q,(i+2*j)%q) for i,j in product(r,repeat=2)}
        b = {(i,j,(k+1)%q,(l+3)%q) for i,j,k,l in a}
        f = flat(q,a|b)
        assert f[5:9] == [4*q*6*q*(q-3),0,0,4*q*(q**3-6*q*q+10*q)]
        g = flat(q,next(pool(q)))
        assert g[5:9] == [0,4*q*(q-1)*(q-2)**2,0,0]
        assert g[3:5] == [4*q*(q-1),0]
        assert g[2]+3*g[3] == 4*q*(q-1)*(q+1)
        assert f[2:5] == [12*q*q,0,0]
    print('M and two OA: column checks passed')
