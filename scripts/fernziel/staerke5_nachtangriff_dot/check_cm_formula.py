#!/usr/bin/env python3
"""Verify the three-term dual phase in F81 and F243 by exact scalar histograms."""
from itertools import product
from collections import Counter

def check(n,mod,r):
    q=3**n;m=q-1;k=3;d=14;t=1;X=list(product(range(3),repeat=n));z=(0,)*n;one=(1,)+(0,)*(n-1)
    def add(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
    def mul(x,y):
        a=[0]*(2*n-1)
        for i in range(n):
            for j in range(n):a[i+j]+=x[i]*y[j]
        for i in range(2*n-2,n-1,-1):
            for j,b in enumerate(mod):a[i-n+j]-=a[i]*b
        return tuple(v%3 for v in a[:n])
    def power(x,e):
        if x==z:
            assert e>0
            return z
        e%=m;out=one
        while e:
            if e&1:out=mul(out,x)
            x=mul(x,x);e//=2
        return out
    assert all(power(x,m)==one for x in X[1:])
    # Verify the field property without the reduced-power shortcut.
    I={x:i for i,x in enumerate(X)}
    M=[[I[mul(x,y)] for y in X] for x in X]
    assert all(len(set(row))==q for row in M[1:])
    def tr(x):
        a=z
        for _ in range(n):a=add(a,x);x=mul(mul(x,x),x)
        assert all(b==0 for b in a[1:])
        return a[0]
    T=[tr(x) for x in X]; Tr=[[T[i] for i in row] for row in M]
    F=[I[power(x,d)] for x in X]
    # b chosen to include all basis elements and their negatives and sums, v arbitrary.
    B=[b for b in X[1:] if sum(u!=0 for u in b)<=2]
    if r==1:terms=[(3**3+3**2+2,3**3+3**2+1,-1),(3**2+1,-3**2+3+1,-1),(2,-3**3+3**2+1,1)]
    else:terms=[(3**4+1,3**4-3**2+3,-1),(2*3**3+3**2+1,3**4+3**2+1,-1),(2,-3**4+3**2+3,1)]
    powers={e:[I[power(x,e)] for x in X] for e,a,s in terms}
    nb=0
    for b in B:
        bi=I[b];f=[Tr[bi][j] for j in F]
        C0=Counter(f);coeff=[I[power(b,-a)] for e,a,s in terms]
        for vi in range(q):
            g=sum(s*Tr[c][powers[e][vi]] for c,(e,a,s) in zip(coeff,terms))%3
            C=Counter((x+y)%3 for x,y in zip(f,Tr[vi]))
            assert all(C[h]==C0[(h-g)%3] for h in range(3)),(n,b,vi,g,C,C0)
            nb+=1
    print(f'q={q}: {nb} direct scalar distribution checks, all agree')
if __name__=='__main__':
    check(4,[2,1,0,0],1)
    check(5,[1,2,0,0,0],2)
