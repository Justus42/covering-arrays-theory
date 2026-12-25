#!/usr/bin/env python3
"""Independent exact check: scalar parity condition vs direct fibers.
Field examples are controls, not enumeration of all planar Q."""
from itertools import product
from collections import Counter

def check(p, n, modulus, power):
    q=p**n
    X=list(product(range(p),repeat=n))
    zero=(0,)*n
    def add(x,y): return tuple((a+b)%p for a,b in zip(x,y))
    def sub(x,y): return tuple((a-b)%p for a,b in zip(x,y))
    def mul(x,y):
        a=[0]*(2*n-1)
        for i in range(n):
            for j in range(n):
                a[i+j]+=x[i]*y[j]
        for j in range(2*n-2,n-1,-1):
            for i,b in enumerate(modulus): a[j-n+i]-=a[j]*b
        return tuple(v%p for v in a[:n])
    def powr(x,k):
        r=(1,)+(0,)*(n-1)
        while k:
            if k%2:r=mul(r,x)
            x=mul(x,x); k//=2
        return r
    def dot(b,x): return sum(a*c for a,c in zip(b,x))%p
    def scalar(a,x): return tuple(a*v%p for v in x)
    Q={x:powr(x,power) for x in X}
    B={d:{x:sub(sub(Q[add(x,d)],Q[x]),Q[d]) for x in X} for d in X}
    # Planarity and the independent linearity checks.
    for d in X:
        if d!=zero: assert len(set(B[d].values()))==q
    basis=[tuple(int(i==j) for i in range(n)) for j in range(n)]
    def linear(cols,x):
        return tuple(sum(cols[i][j]*x[i] for i in range(n))%p for j in range(n))
    spread={tuple(B[c][e] for e in basis) for c in X}
    for c in X:
        assert all(B[c][x]==linear(tuple(B[c][e] for e in basis),x) for x in X)
    # Calculate critical scalar values by direct completion using the table B.
    # This avoids matrix inversion and does not use direct vector fibers.
    directions=[b for b in X if b!=zero and next(t for t in b if t)!=0 and next(t for t in b if t)==1]
    tab={}
    for b in directions:
        dic={}
        for c in X:
            ell=tuple(-dot(b,B[c][e])%p for e in basis)
            assert ell not in dic
            dic[ell]=(c,-dot(b,Q[c])%p)
        assert len(dic)==q
        tab[b]=dic
    cnt=Counter()
    for cols in product(X,repeat=n):
        hist=Counter(add(Q[x],linear(cols,x)) for x in X)
        direct=max(hist.values())<=2
        v0=tuple(tab[e][tuple(dot(e,c) for c in cols)][1] for e in basis)
        parity=True
        for b in directions:
            _,critical=tab[b][tuple(dot(b,c) for c in cols)]
            if critical!=dot(b,v0):
                parity=False
                break
        assert direct==parity
        assert direct==(cols in spread)
        if direct:
            assert hist[v0]==1
        cnt["tested"]+=1
        cnt["2-to-1"]+=direct
        cnt["parity"]+=parity
    print(f"p={p} n={n} Q=x^{power} maps={cnt['tested']} 2-to-1={cnt['2-to-1']} parity={cnt['parity']} spread={len(spread)}")
if __name__=="__main__":
    check(3,1,[0],2)
    check(3,2,[1,0],2)
    check(5,2,[2,0],2)
    check(7,2,[1,0],2)
    check(3,3,[2,2,0],2)
    check(3,3,[2,2,0],4)
    print("OK")
