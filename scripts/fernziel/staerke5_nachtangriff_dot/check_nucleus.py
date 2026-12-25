#!/usr/bin/env python3
"""Independent linear-equation count of self-adjoint maps vs middle nucleus."""
from itertools import product
from collections import Counter

def count(p,n,mod,k):
    V=list(product(range(p),repeat=n));z=(0,)*n;e=(1,)+(0,)*(n-1)
    E=[tuple(int(i==j) for i in range(n)) for j in range(n)]
    def add(a,b):return tuple((x+y)%p for x,y in zip(a,b))
    def mul(x,y):
        a=[0]*(2*n-1)
        for i in range(n):
            for j in range(n):a[i+j]+=x[i]*y[j]
        for i in range(2*n-2,n-1,-1):
            for j,b in enumerate(mod):a[i-n+j]-=a[i]*b
        return tuple(v%p for v in a[:n])
    def pw(x,h):
        a=e
        while h:
            if h&1:a=mul(a,x)
            x=mul(x,x);h//=2
        return a
    q=p**n
    assert all(pw(x,q-1)==e for x in V[1:])
    F={x:pw(x,p**k) for x in V}
    def B(a,b):return add(mul(F[a],b),mul(a,F[b]))
    assert all(len({B(a,b) for b in V})==q for a in V[1:])
    # Solve the full symmetry equations directly for arbitrary matrix tau.
    rows=[]
    for i,j in product(range(n),repeat=2):
        L=[]
        for h,l in product(range(n),repeat=2):
            v=B(E[i],E[h]) if l==j else z
            u=B(E[j],E[h]) if l==i else z
            L.append(tuple((a-b)%p for a,b in zip(v,u)))
        rows.extend(map(list,zip(*L)))
    rank=0
    for col in range(n*n):
        r=next((r for r in range(rank,len(rows)) if rows[r][col]),None)
        if r is None:continue
        rows[rank],rows[r]=rows[r],rows[rank]
        inv=pow(rows[rank][col],-1,p);rows[rank]=[v*inv%p for v in rows[rank]]
        for r in range(rank+1,len(rows)):
            c=rows[r][col]
            if c:rows[r]=[(a-c*b)%p for a,b in zip(rows[r],rows[rank])]
        rank+=1
    dim=n*n-rank
    S={x:B(x,e) for x in V};Sinv={v:x for x,v in S.items()}
    assert len(Sinv)==q
    unit=S[e]
    def star(a,b):return B(Sinv[a],Sinv[b])
    assert all(star(x,unit)==x for x in V)
    N=[a for a in V if all(star(star(x,a),y)==star(x,star(a,y)) for x,y in product(E,repeat=2))]
    assert len(N)==p**dim
    print(f'p={p} n={n} k={k}: self-adjoint dimension {dim}, middle nucleus {len(N)}, symmetric parabolas {len(N)-1}')
    # Direct fibers for a complete canonical spread and its transpose in small samples.
    if q<=27:
        def neg(a):return tuple(-v%p for v in a)
        Q={x:mul(F[x],x) for x in V}
        hist=Counter(Q.values()); y={}; roots={}
        for c in V:
            G={x:add(Q[x],B(c,x)) for x in V}
            h=Counter(G.values());y[c]=next(b for b,v in h.items() if v==1)
            roots[c]=next(x for x in V if G[x]==y[c])
            assert h==Counter(add(v,y[c]) for v in Q.values())
        assert all(roots[add(a,b)]==add(roots[a],roots[b]) for a,b in product(V,repeat=2))
        for x in V:
            h=Counter(add(neg(y[c]),B(c,x)) for c in V)
            assert h==Counter(add(v,neg(Q[x])) for v in Q.values())
        print(f'  direct common and transposed spread: {2*q} histograms, singleton map linear')

if __name__=='__main__':
    count(3,2,[1,0],0)
    count(3,3,[2,2,0],1)
    count(3,5,[1,2,0,0,0],1)
    count(3,5,[1,2,0,0,0],2)
    count(5,2,[2,0],0)
