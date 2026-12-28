#!/usr/bin/env python3
"""Exakte Cyclotomie-Kontrolle und Momenten-Gegenproben."""
from itertools import product
from functools import lru_cache

def trim(a):
    while a and a[-1]==0:a.pop()
    return a
def divmod_poly(a,b):
    a=trim(list(a));q=[0]*max(0,len(a)-len(b)+1)
    assert b and b[-1]==1
    while len(a)>=len(b):
        k=len(a)-len(b);v=a[-1];q[k]=v
        for j,c in enumerate(b):a[k+j]-=v*c
        trim(a)
    return trim(q),a
@lru_cache(None)
def cyclo(n):
    f=[-1]+[0]*(n-1)+[1]
    for k in range(1,n):
        if n%k==0:
            f,r=divmod_poly(f,cyclo(k));assert not r
    return tuple(f)

def phases():
    for h in (4,5,6,7,8,9,10,12,15):
        C=cyclo(h);checked=degenerate=0
        # Three rows (1,1,1),(1,z^a,z^b),(1,z^c,z^d).
        for a,b,c,d in product(range(1,h),repeat=4):
            if a==c or b==d:continue
            co=[0]*(2*h-1)
            for e,v in [(a+d,1),(a,-1),(d,-1),(c+b,-1),(c,1),(b,1)]:co[e]+=v
            zero=not divmod_poly(co,C)[1]
            # With all three coefficients nonzero, a third distinct phase is impossible.
            # b=a,d=c is the excluded zero-first-coefficient kernel.
            assert zero==(a==b and c==d)
            checked+=1;degenerate+=zero
        print("phase triangle order",h,"triples",checked,"degenerate zero-first",degenerate)
def dot(a,b,p):return sum(x*y for x,y in zip(a,b))%p
def powers(W,u,t,p):
    out=[0]*(t+1)
    for x in W:
        c=dot(x,u,p);v=1
        for j in range(t+1):
            out[j]=(out[j]+v)%p;v=v*c%p
    return out
def monomial_top(W,u,d,p):
    coeff=[1]+[0]*d
    for w in W:
        v=dot(w,u,p)
        for k in range(d,0,-1):coeff[k]=(coeff[k]-v*coeff[k-1])%p
    return coeff
def moments():
    for p in (13,19,31,61):
        H=sorted(x for x in range(1,p) if pow(x,(p-1)//3,p)==1)
        assert len(H)==(p-1)//3
        W0={(0,0,0)}|{tuple(x if i==j else 0 for i in range(3)) for x in H for j in range(3)}
        # Inputs are moment examples, not asserted W layers for any K.
        extras={(1,1,0),(0,1,1)};W=W0|extras
        assert len(W0)==p and len(W)==p+2
        t=len(H)-1
        # All directions at small p, deterministic projective directions at p=61.
        U=[(1,x,y) for x in range(p) for y in range(p)]+[(0,1,x) for x in range(p)]+[(0,0,1)]
        for u in U:
            assert powers(W,u,t,p)==powers(extras,u,t,p)
            assert monomial_top(W,u,2,p)==monomial_top(extras,u,2,p)
        assert powers(W,(1,0,0),t+1,p)!=powers(extras,(1,0,0),t+1,p)
        print("three-ray M example",p,"directions",len(U),"t",t,"next degree fails; 2 outside factors")
    p=11;W={(x,0,0) for x in range(9)}|{(0,1,1),(1,1,0),(1,0,1)};d=1
    assert len(W)==p+d
    w=tuple(sum(x[i] for x in W)%p for i in range(3))
    assert all(powers(W,u,1,p)==powers([w],u,1,p) for u in product(range(p),repeat=3))
    assert 3>d
    print("short-window control t=1: 3 outliers, d=1; peeling inequality not valid")
if __name__=="__main__":phases();moments()
