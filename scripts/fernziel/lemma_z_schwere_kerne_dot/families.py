#!/usr/bin/env python3
"""Quartic radial families: exact class-sum table and projective kernel."""
from itertools import combinations
from collections import Counter

def norm(v,p):
    a=next(x%p for x in v if x%p)
    return tuple(x*pow(a,-1,p)%p for x in v)
def cross(a,b,p):
    return norm((a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]),p)
class PG:
    def __init__(self,p):
        self.p=p;self.P=[(1,x,y) for x in range(p) for y in range(p)]+[(0,1,x) for x in range(p)]+[(0,0,1)]
        self.I={v:i for i,v in enumerate(self.P)};self.L=[]
        for a,b,c in self.P:
            if c:Q=[(1,x,(-a-b*x)*pow(c,-1,p)%p) for x in range(p)]+[norm((0,c,-b),p)]
            elif b:Q=[(1,(-a)*pow(b,-1,p),y) for y in range(p)]+[(0,0,1)] # fix mod below
            else:Q=[(0,1,x) for x in range(p)]+[(0,0,1)]
            self.L.append(sum(1<<self.I[tuple(v%p for v in x)] for x in Q))
        self.all=(1<<len(self.P))-1
        self.aff=(1<<(p*p))-1
    def Z(self,K):
        sec={self.I[cross(x,y,self.p)] for x,y in combinations(K,2)}
        union=0
        for i in sec:union|=self.L[i]
        return self.all&~union
def main():
    for p in (5,13,17,29,37,41,53,61,73,89,97,101,109,113,137):
        j=(p-1)//4
        c={x:pow(x,j,p) for x in range(1,p)};roots=sorted(set(c.values()))
        tab={(a,b):0 for a in roots for b in roots}
        for u in range(2,p):tab[c[u],c[1-u+p]]+=1
        assert sum(tab.values())==p-2 and all(tab[a,b]==tab[b,a] for a,b in tab)
        # Compare with explicit Cartesian enumeration of inverse coset sums.
        for a,b in tab:
            assert tab[a,b]==sum((x+y)%p==1 for x in c for y in c if c[x]==a and c[y]==b)
        print("quartic table",p,"min",min(tab.values()),"zero",sum(v==0 for v in tab.values()),"counts",sorted(Counter(tab.values()).items()))
        if p>=61: assert min(tab.values())>0 and (p-11)**2>36*p
        if p>61:continue
        P=PG(p);hist=Counter();examples=[]
        for a in range(p):
            K=[(1,x,(pow(x,3*j+1,p)+a*pow(x,j+1,p))%p) for x in range(p)]
            # m=j+1, 3j+1=m+(p-1)/2; exact four-ray description.
            assert all(y==(x*c[x]*(c[x]*c[x]+a))%p for _,x,y in K if x)
            slopes={r*(r*r+a)%p for r in roots}
            if len(slopes)<2:continue
            Z=P.Z(K); aff=(Z&P.aff).bit_count();hist[aff]+=1
            if aff:examples.append(a)
            if min(tab.values()) and j>=2: assert aff==0
        print("four-ray graphs",p,"affine Z",sorted(hist.items()),"nonempty c",examples)
        if p==17:assert 6 in examples and hist[8]==2
if __name__=="__main__":main()
