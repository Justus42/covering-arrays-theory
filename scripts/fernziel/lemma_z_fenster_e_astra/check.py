"""Finite checks for the local inequality and rank-five quotients."""
from collections import Counter
from itertools import combinations, permutations, product


def one_star():
    # F4^2 with coordinatewise XOR, as in PR 867.
    cols = [[4*x for x in range(4)]+[1]]
    for mul in ((0,1,2,3), (0,2,3,1), (0,3,1,2)):
        cols.append([4*x+y for x,y in enumerate(mul)]+[1])
    cols.append([0,1,2,3,4])
    for row in product(range(5), repeat=5):
        a,b,c,d,e = (col[x] for col,x in zip(cols,row))
        if a ^ b ^ c ^ d ^ e == 0:
            yield row


def local(rows, q):
    axes = range(q)
    def key(x, free):
        return tuple(v if i not in free else None for i,v in enumerate(x))

    def face(x, *free):
        return counts[key(x, free)]

    counts = Counter(key(x, p) for x in rows for p in combinations(axes, 2))
    assert len(counts) == q**(q-2)*q*(q-1)//2
    for i in axes:
        assert len({key(x, (i,)) for x in rows}) == len(rows)

    sigma = {}
    for i,k,l in permutations(axes, 3):
        spread = Counter(key(z, (i,k,l)) for z,v in counts.items()
                         if v > 1 and z[k] is z[l] is None)
        sigma[i,k,l] = max(spread.values(), default=0)

    trials = 0
    for i,j in permutations(axes, 2):
        m, x = max(((v-1,z) for z,v in counts.items() if z[i] is z[j] is None),
                   key=lambda a: a[0])
        others = [a for a in axes if a not in (i,j)]
        A, U = {}, {}
        for k in others:
            for b in axes:
                z = list(x)
                z[j] = b
                A[k,b] = face(z,i,k)-1
                choices = [y[i] for y in rows if key(y,(i,k)) == key(z,(i,k))
                           and y[k] != x[k]]
                U[k,b] = set(choices[:A[k,b]])
                assert len(U[k,b]) == A[k,b]
        for l in others:
            b = max(axes, key=lambda a: A[l,a])
            tail = sum(A[l,a] for a in axes if a != b)
            rem = [k for k in others if k != l]
            for k in rem:
                excess = sum(key(y,(i,j,k,l)) == key(x,(i,j,k,l))
                             for y in rows)-q*q
                assert A[k,b] >= m-tail-(excess-m)
                trials += 1
            for k,h in combinations(rem,2):
                assert len(U[k,b] & U[h,b]) <= sigma[i,k,h]
            total = sum(len(U[k,b]) for k in rem)
            assert total**2 <= q*(total+sum(sigma[i,k,h] for k,h in permutations(rem,2)))
    print("local", q, "rows", len(rows), "P2", sum(v*(v-1)//2 for v in counts.values()),
          "ordered quadruples", trials)


def lift(q):
    # W contains the transversal w0=w1=0. All rows have w0=0.
    # An added partial line produces a large 01-fibre.
    axes = range(q)
    V = [tuple(pow(i,j,q) for j in range(5)) for i in axes]
    W = [(0,0)+w for w in product(axes, repeat=3)]
    W += [(0,t,t,t,t) for t in range(1,q)]
    D = len(W)-q**3

    def quotient(i,j,w):
        # Remove first two components along V[i],V[j].
        b = (w[1]-i*w[0])*pow(j-i,-1,q) % q
        a = w[0]-b
        return tuple((w[t]-a*V[i][t]-b*V[j][t]) % q for t in (2,3,4))

    def mod_line(x,v):
        k = next(k for k,a in enumerate(v) if a)
        u = x[k]*pow(v[k],-1,q)
        return tuple((a-u*b) % q for a,b in zip(x,v))

    def det(a,b,c):
        return sum(a[i]*(b[i-2]*c[i-1]-b[i-1]*c[i-2]) for i in range(3)) % q

    peak = support = tail = p2 = 0
    for i,j in combinations(axes,2):
        fibres = Counter(quotient(i,j,w) for w in W)
        assert len(fibres) == q**3
        p2 += sum(t*(t-1)//2 for t in fibres.values())
        e = {z:t-1 for z,t in fibres.items() if t>1}
        assert sum(e.values()) == D
        z = max(e,key=e.get)
        peak = max(peak,e[z]+1)
        directions = [quotient(i,j,V[k]) for k in axes if k not in (i,j)]
        assert all(det(a,b,c) for a,b,c in combinations(directions,3))
        sp = ta = 0
        for v in directions:
            lines = {}
            for y,t in e.items():
                lines.setdefault(mod_line(y,v),[]).append(t)
            s = max(map(len,lines.values()))
            r = max(sum(u)-max(u) for u in lines.values())
            sp += s*(s-1)
            ta += r*r
            support,tail = max(support,s),max(tail,r)
        assert sp <= D*(D-1) and ta <= D*D
        residual = 0
        for y,t in e.items():
            if y != z:
                diff = tuple((a-b)%q for a,b in zip(y,z))
                n = sum(not det(u,v,diff) for u,v in permutations(directions,2))
                assert n <= 2*(q-3)
                residual += t*n
        assert residual <= 2*(q-3)*D
    print("lift", q, "W", len(W), "delta", D, "max fibre", peak,
          "max support", support, "max tail", tail, "P2(T)", p2*q**(q-5))


local(list(one_star()), 5)
for p in (5,7):
    lift(p)
