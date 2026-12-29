#!/usr/bin/env python3
from itertools import product,combinations
from collections import Counter
from fractions import Fraction
from math import comb,isqrt,ceil,sqrt
import random


def add(a,b,p):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
def sub(a,b,p):return ((a[0]-b[0])%p,(a[1]-b[1])%p)
def dif(A,p):return Counter(sub(a,b,p) for a,b in product(A,repeat=2) if a!=b)
def conv(A,B,p):return Counter(add(a,b,p) for a,b in product(A,B))
def line(p,a):return {(x,a*x%p) for x in range(p)}
def isline(A,p):
    if len(A)<3:return True
    u,v,*rest=sorted(A);dx,dy=sub(v,u,p)
    return all((dx*(w[1]-u[1])-dy*(w[0]-u[0]))%p==0 for w in rest)
def polygraph(p,coeff,mat=(1,0,0,1),offset=(0,0)):
    a,b,c,d=mat;assert (a*d-b*c)%p
    return {((a*x+b*sum(v*pow(x,k,p) for k,v in enumerate(coeff))+offset[0])%p,(c*x+d*sum(v*pow(x,k,p) for k,v in enumerate(coeff))+offset[1])%p) for x in range(p)}

def check_family(sets,p,t):
    m=len(sets);D=[dif(A,p) for A in sets];N0=min(len(A)*(len(A)-1) for A in sets);cap=max(max(d.values(),default=0) for d in D)
    L={};E={};rich={};W=[0]*m;pair_intr={};lo=hi=0
    for i,j in combinations(range(m),2):
        c=conv(sets[i],sets[j],p);loss=p*p-len(c);L[i,j]=loss
        e=sum(comb(k,2) for k in c.values());E[i,j]=e
        assert 2*e==sum(a*D[j].get(z,0) for z,a in D[i].items())
        lo+=sum(comb(k,2) for k in c.values() if k<t);hi+=sum(comb(k,2) for k in c.values() if k>=t)
        W[i]+=sum(k for k in c.values() if k>=t);W[j]+=sum(k for k in c.values() if k>=t)
        rich[i,j]=[(z,k) for z,k in c.items() if k>=t]
        # independently count intersections of all translates for a sample; overlap loss by disjoint swaps
        cross=max(len(sets[i]&{add(b,z,p) for b in sets[j]}) for z in product(range(p),repeat=2)) if p<=17 else 0
        if cross: assert comb(cross,2)<=loss
    es=sum(E.values());ls=sum(L.values());assert es==lo+hi
    # Cauchy bound in exact rational form (n_i(d)=0 for d=0).
    lower=(Fraction(m*m*N0*N0,p*p-1)-m*cap*p*(p-1))/4
    assert es>=lower
    assert 2*lo<=t*ls
    assert 4*hi<=(p-1)*sum(W)
    # rich-subset aggregate: compute exact intersection sums for p<=17 and compare with formula
    # integer upper bound mu is floor of positive root, use isqrt.
    U=sum((1+isqrt(1+8*l))//2 for l in L.values())
    if cap*p<t*t:
        q=Fraction(cap*p,t*t);a=Fraction(p,t)/(1-q)
        for i in range(m):
            sr=[];Nj=Counter()
            for j in range(m):
                if j==i:continue
                rr=rich[min(i,j),max(i,j)];Nj[j]=len(rr)
                w_ij=sum(k for _,k in rr); assert w_ij<=Fraction(p)/(1-q)
                if p<=17:
                    for z,k in rr:
                        S=sets[i]&{sub(z,b,p) for b in sets[j]};assert len(S)==k;sr.append((j,S))
            if p<=17:
                C=0
                for (j,A),(k,B) in combinations(sr,2):
                    overlap=len(A&B);C+=2*overlap
                    if j==k: assert overlap<=cap
                    else: assert comb(overlap,2)<=L[min(j,k),max(j,k)]
                assert W[i]**2<=p*(W[i]+C)
                assert C<=a*a*((m-1)*cap+2*U)
            # verify quadratic form of aggregate inequality, no floats
            assert W[i]**2<=p*(W[i]+a*a*((m-1)*cap+2*U))
    return cap,ls,es,lo,hi,sum(W),str(lower)


def main():
    # One near-tiling pair, both highly nonlinear. Not an admissible whole model.
    for p in (7,11,17,31,61):
        A=polygraph(p,(0,0,1));B={sub((0,0),x,p) for x in A};c=conv(A,B,p)
        assert len(c)==p*p-p+1 and c[0,0]==p and all(v==1 for z,v in c.items() if z!=(0,0))
        assert not isline(A,p) and not isline(B,p)
        print('opposite parabolas',p,'holes',p*p-len(c),'energy',sum(comb(v,2) for v in c.values()),'translate cap',max(dif(A,p).values()))
    rng=random.Random(292026)
    for p,D,m in ((7,2,3),(11,3,7),(17,4,8),(31,3,16),(61,4,24),(101,5,30)):
        sets=[]
        while len(sets)<m:
            mat=tuple(rng.randrange(p) for _ in range(4))
            if (mat[0]*mat[3]-mat[1]*mat[2])%p==0:continue
            coeff=[rng.randrange(p) for _ in range(D)]+[rng.randrange(1,p)]
            if not sets or len(sets)%4!=1:
                A=polygraph(p,coeff,mat,(rng.randrange(p),rng.randrange(p)))
            else: A={sub((1,2),x,p) for x in sets[-1]}
            assert not isline(A,p) and max(dif(A,p).values())<=D-1
            # partial graph case, deliberate duplicate image represented by removing a point
            if len(sets)%5==3:A.remove(min(A))
            sets.append(A)
        t=max(2,isqrt((D-1)*p)+1)
        print('family',p,D,m,'threshold',t,check_family(sets,p,t))
    # near-parabolas show exact matching property of full opposite translates.
    p=17;A=polygraph(p,(0,0,1));B={sub((0,0),x,p) for x in A};C={add(x,(3,6),p) for x in B}
    assert len(conv(B,C,p))<=p*(p+1)//2
    print('two opposite neighbors',p,'pair loss',p*p-len(conv(B,C,p)),'lower',p*(p-1)//2)

if __name__=='__main__':main()
