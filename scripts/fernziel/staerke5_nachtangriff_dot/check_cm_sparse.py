#!/usr/bin/env python3
"""CM dual trace coefficient certificate; all integer arithmetic."""
from collections import Counter, defaultdict
from itertools import product, combinations

def data(t,r):
    n=3*t+r;k=2*t+1
    if r==1:
        terms=[((0,0,t+1,2*t+1),3**(2*t+1)+3**(t+1)+1,-1),
               ((0,2*t),-3**(2*t)+3**t+1,-1),
               ((0,0),-3**(2*t+1)+3**(t+1)+1,1)]
    else:
        terms=[((0,2*t+2),3**(2*t+2)-3**(t+1)+3,-1),
               ((0,t+1,2*t+1,2*t+1),3**(2*t+2)+3**(t+1)+1,-1),
               ((0,0),-3**(2*t+2)+3**(t+1)+3,1)]
    assert all((sum(3**j for j in js)-a*((3**k+1)//2))%(3**n-1)==0 for js,a,s in terms)
    return n,k,terms

class Certificate:
    def __init__(self,t,r):
        self.n,self.k,self.terms=data(t,r);self.m=3**self.n-1
        self.p=[3**i for i in range(self.n)]
        self.cache={}
    def orbit(self,e):
        if e not in self.cache:
            orb=[e*z%self.m for z in self.p]
            if len(set(orb))!=self.n or min(orb)==1:
                for x in orb:self.cache[x]=None
            else:
                v=min(orb);j0=orb.index(v)
                for j,x in enumerate(orb):self.cache[x]=(v,(j0-j)%self.n)
        return self.cache[e]
    def check(self,S):
        groups=defaultdict(Counter)
        n=self.n; m=self.m; p=self.p
        for js,a,sgn in self.terms:
            for inds in product(S,repeat=len(js)):
                e=(sum(p[(i+h)%n] for i,h in zip(inds,js))-a)%m
                o=self.orbit(e)
                if o is None:continue
                v,rot=o; mon=Counter()
                for i,h in zip(inds,js):mon[i]+=p[(h+rot)%n]
                key=tuple(sorted((i,1+(u-1)%m) for i,u in mon.items()))
                groups[v][key]+=sgn
        return any(sum(b%3!=0 for b in g.values())==1 for g in groups.values())
if __name__=='__main__':
    count=0
    for t in range(1,6):
        for r in (1,2):
            C=Certificate(t,r); n=C.n
            stats=[];details=[]
            for j in range(1,min(5,n)+1):
                rest=[s for s in combinations(range(n),j) if not C.check(s)]
                from math import comb
                total=comb(n,j);count+=total
                stats.append(f'{total-len(rest)}/{total}')
                if rest:details.append((j,len(rest),rest[:1]))
            print(f'n={n} k={C.k}: singleton exclusions by size 1..5: '+', '.join(stats)+f'; open (size,count,first): {details}')
    print(f'tested supports: {count}')
    for t in range(1,6):
        for r in (1,2):
            C=Certificate(t,r); assert not C.check(tuple(range(C.n)))
    print('full-support controls: no one-monomial coefficient for all ten dimensions')
