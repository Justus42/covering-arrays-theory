#!/usr/bin/env python3
"""Exponent-only exact certificate for W for planar monomials in characteristic 3.
No finite field coefficient enumeration; isolated trace orbit forces coeff zero.
"""
from collections import defaultdict
from math import gcd

def certificate(p,n,k):
    q=p**n; mod=q-1; P=[p**i for i in range(n)]; g=gcd(n,k); h=n//g
    assert h%2==1
    exp=[(1-P[-i%n]-P[(k-i)%n])%mod for i in range(n)]
    cache={}
    def orbit(x):
        x%=mod
        if x not in cache:
            O={x*a%mod for a in P}; v=(min(O),len(O))
            for a in O:cache[a]=v
        return cache[x]
    targets={i:orbit(2*exp[i]) for i in range(n)}
    rhs=orbit(-1-P[k]); S=set(range(n))-{k}
    groups=defaultdict(list)
    for i in S:
        for j in S:
            for s in range(0,n,g):
                groups[orbit(exp[i]+P[s]*exp[j])].append((i,j,s))
    initial=len(S); steps=0
    while True:
        K={i for i in S if targets[i]!=rhs and targets[i][1]==n and [t for t in groups[targets[i]] if t[0] in S and t[1] in S]==[(i,i,0)]}
        if not K:break
        S-=K;steps+=1
    used_pair=False
    if len(S)==1:
        i=next(iter(S))
        for key,terms in groups.items():
            if key==rhs or key[1]!=n:continue
            ts=[s for a,b,s in terms if a==i and b==i]
            if len(ts)==2 and ts[0]!=0 and (ts[0]+ts[1])%n==0:
                S.clear();used_pair=True;break
    return initial-len(S),steps,used_pair,S

# n<=3 follows from 01-W independently. The p=3 finite certificates below
# include every nonzero k with relative degree odd and n up to 40.
for p,limit in [(3,40),(5,12),(7,12)]:
    pairs=coeffs=late=0; rest=[]; most_steps=0; pair_uses=[]
    for n in range(2,limit+1):
        for k in range(1,n):
            if (n//gcd(n,k))%2==0:continue
            r,steps,used,S=certificate(p,n,k)
            pairs+=1;coeffs+=r;most_steps=max(most_steps,steps)
            if used:pair_uses.append((n,k))
            if S:rest.append((n,k,sorted(S)))
    expected=[(3,1,[0,2]),(3,2,[0,1])] if p==3 else []
    assert rest==expected,(p,rest)
    print(f'p={p} n<= {limit}: {pairs} monomials, {coeffs} isolated coefficients, max rounds {most_steps}, pair orbits {pair_uses}, rests {rest}')
print('n=3 rests covered by 01-W; exponent certificates OK')
