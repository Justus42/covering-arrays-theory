"""Lokale und globale Konten. Alle Rechnungen ganzzahlig oder mit Fraction."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from random import Random


def check(q, h, cols=None):
    axes = range(q+2)
    if cols is None:
        path = Path(__file__).resolve().parents[1] / "nachopt464/out/CA_328_4_6_4_start_c0.txt"
        S = {tuple(map(int, row.split())) for row in path.read_text().splitlines()}
        space = list(product(range(q), repeat=q+2))

        def shift(x, i, a):
            return x[:i] + ((x[i]+a) % q,) + x[i+1:]
    else:
        space = list(product(range(q), repeat=3))
        S = {(a,b,z) for a,b,z in space if z == 0 and
             (a*b == 0 or a == b < q-h or (a+b == q and a <= q//2))}

        def shift(x, i, a):
            return tuple((u+a*v) % q for u,v in zip(x, cols[i]))

        if h == 0:  # MF2, four-0
            S = {(a,b,0) for a,b,z in space if z == 0 and
                 (a*b == 0 or (a+b)%q == 1 or (a-b)%q == 3)}
        assert len({shift(shift(shift((0,0,0),0,a),1,b),q,c)
                    for a,b,c in space}) == q**3

    lines = {(x,i): (i,min(shift(x,i,a) for a in range(q))) for x in space for i in axes}
    maxima = {u:max(Counter(lines[z,u] for z in S).values()) for u in axes}
    faces = {}
    points = {}
    heavy = set()
    for i,j in combinations(axes,2):
        for x in space:
            if (x,i,j) in faces:
                continue
            grid = {shift(shift(x,i,a),j,b) for a,b in product(range(q), repeat=2)}
            assert len(grid) == q*q
            F = (min(grid),i,j)
            for y in grid:
                faces[y,i,j] = faces[y,j,i] = F
            pts = points[F] = S & grid
            assert pts
            if min(len({lines[y,u] for y in pts}) for u in (i,j)) >= q-h:
                heavy.add(F)

    D = Counter()
    for F in heavy:
        D.update({lines[z,u] for z in points[F] for u in F[1:]})
    budget = sum(len({lines[z,u] for z in pts for u in F[1:]})*(len(pts)-1)
                 for F,pts in points.items() if F not in heavy)
    total = Fraction()
    stats = Counter()
    for F in sorted(heavy):
        x,i,j = F
        occ = {lines[z,u] for z in points[F] for u in (i,j)}
        e = Counter()
        free = []
        dense = []
        P = Fraction()
        pairs = []
        for c in axes:
            if c in (i,j):
                continue
            cuts = {lines[shift(x,v,a),u]: faces[shift(x,v,a),u,c]
                    for u,v in ((i,j),(j,i)) for a in range(q)}
            P += sum(Fraction(len(points[G])-1,D[g]) for g,G in cuts.items()
                     if g in occ and G not in heavy)
            cross = [g for g,G in cuts.items() if G in heavy]
            if cols and len({faces[shift(x,c,a),i,j] for a in range(q)}) == 1:
                assert len(cross) == 2*q
            if max(sum(g[0]==u for g in cross) for u in (i,j))*2 >= q:
                dense.append(c)
            elif cross:
                e.update(cross)
                pairs.extend((c,g,cuts[g]) for g in cross)
            else:
                free.append(c)
        total += P
        E = sum(e.values())
        k = len(dense)
        assert all(D[g] <= 1+k+e[g] for g in occ)
        paid = Counter()
        for c,g,G in pairs:
            v = j if g[0] == i else i
            usable = set()
            for a in range(q):
                y = shift(x,g[0],a)
                other = lines[y,v]
                H = faces[y,v,c]
                if other in occ and H not in heavy and (points[G]-points[F]) & points[H]:
                    usable.add(other)
                    paid[other,H] += 1
            assert len(usable) >= q-2*h-len(points[G] & points[F])-q//2
        assert all(n <= len(points[G])-1 for (_,G),n in paid.items())
        assert sum(Fraction(n,D[g]) for (g,G),n in paid.items()) <= P
        stats['cross'] += E
        for c in free:
            counts = Counter()
            single = Counter()
            both = Counter()
            zero = 0
            for a in range(1,q):
                for z in points[faces[shift(x,c,a),i,j]]:
                    y = shift(z,c,-a)
                    possible = [lines[y,u] for u in (i,j) if lines[y,u] in occ]
                    stats[len(possible)] += 1
                    if len(possible)==2:
                        both.update(possible)
                        g = min(possible,key=lambda l:e[l])
                        counts[g,faces[y,g[0],c]] += 1
                    elif possible:
                        single.update(possible)
                    else:
                        zero += 1
            M = maxima[c]
            assert zero <= h*h*M
            for g,n in single.items():
                assert n <= h*M
                G = faces[g[1],g[0],c]
                inside = sum(lines[z,g[0]] == g for z in points[F])
                assert n+both[g] == len(points[G])-inside
                if n > both[g]:
                    assert len(points[G]) <= (2*h+1)*M
            for (g,G),n in counts.items():
                r = max(Counter(lines[z,c] for z in points[G]).values())
                assert n <= len(points[G])-1
                assert n*e[g] <= r*(E-e[g])
                stats['shared'] += n*(e[g]>0)
    assert total <= budget
    if h == 0:
        assert stats["shared"] > 0
    print(q,h,len(heavy), sorted(set(map(len,points.values()))), total,budget,
          *(stats[t] for t in ('cross',0,1,2,'shared')))


check(4,1)
for q in (7,11,17):
    check(q,2,[(a,0,1) for a in range(q)]+[(0,1,1),(1,3,1)])
check(11,2,[(a,a*a%11,1) for a in range(11)]+[(0,1,1),(1,3,1)])


check(11,0,Random(42).sample([(a,b,1) for a,b in product(range(11),repeat=2)],13))

def star(s):
    q = s*s+1
    F = {(a,a) for a in range(s,q)}
    outside = {(t%s,t//s,t+1) for t in range(q-1)}
    assert len({z for _,_,z in outside}) == q-1
    assert len({(a,b) for a,b,_ in outside}) == q-1
    for u in (0,1):
        m = Counter(p[u] for p in F) + Counter(p[u] for p in outside)
        assert len(m)==q and max(m.values())==s
        assert all(p[u] < s for p in outside)
    print("star", q,s,len(outside))


for s in (3,4,8):
    star(s)
