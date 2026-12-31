#!/usr/bin/env python3
"""Actual projected line overlays; dimension q+1, an omitted color e."""
from itertools import permutations, combinations
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import factorial, comb, log1p, exp
import random

def make(q,K,seed,all_same=False):
    rng=random.Random(seed)
    P=[q**j for j in range(q)]
    B=q**q
    total=Counter(); slice_hits=Counter(); union=set(); I=Iproj=0; raw=0; cp4=Counter()
    for c in range(K):
        a=0 if all_same else rng.randrange(q)
        sh=[rng.randrange(q) for _ in range(q)]
        local=Counter()
        for j in range(q):
            for vals in permutations(range(q-1)):
                w=sum(((v+sh[k])%q)*P[k] for k,v in zip((k for k in range(q) if k!=j),vals))
                raw+=1; union.add((a,j,w))
                for t in range(q): local[w+t*P[j]]+=1
        assert max(local.values())<=2
        for w,d in local.items():
            Iproj+=total[w]*d; I+=slice_hits[a,w]*d
            total[w]+=d;slice_hits[a,w]+=d
        # The exact C4 hit set of the truncated component: no forbidden letter,
        # q-2 distinct ordinary letters with exactly two pairs. Generate each word uniquely.
        for miss in range(q-1):
            rem=[v for v in range(q-1) if v!=miss]
            for u,v in combinations(rem,2):
                counts=Counter(rem);counts[u]+=1;counts[v]+=1
                def rec(k,w):
                    if k==q:
                        cp4[a,w]+=1;return
                    for t in rem:
                        if counts[t]:
                            counts[t]-=1
                            rec(k+1,w+((t+sh[k])%q)*P[k])
                            counts[t]+=1
                rec(0,0)
    N=len(union)
    assert raw-N<=I//q
    # actual line intersections/regular ordinary 2-cubes, independent of generating components
    line_deg=Counter()
    cube=defaultdict(list)
    for a,j,w in sorted(union):
        for t in range(q):line_deg[a,w+t*P[j]]+=1
        for k in range(q):
            if k==j: continue
            t=w//P[k]%q
            cube[a,min(j,k),max(j,k),w-t*P[k]].append((j,t,w))
    E=0
    for (a,j,k,w),L in cube.items():
        if len(L)==2 and L[0][0]!=L[1][0]:
            jj,t1,_=L[0];kk,t2,_=L[1]
            word=w+t1*P[kk]+t2*P[jj]
            if line_deg[a,word]==2:E+=1
    Delta=q*N-2*E
    assert Delta>=N # no e-lines at all
    # a cross line-point collision marks at most four original edge pairs,
    # and identical lines can be discarded charging all their q slots.
    # Loose 12 I budget, convenient across multiple coincidences.
    assert Delta<=raw+12*I
    H=sum(d*d for d in line_deg.values() if d>=3)
    assert H<=5*I  # raw same-slice cross-pair count dominates in actual space
    # Potential e-line sees at most one retained regular neighbor at each symbol a.
    levels=Counter(w for a,w in line_deg)
    J=sum(comb(k,2) for k in levels.values())
    assert J<=Iproj
    dmin=0
    # d >= N - sqrt(2 d J), necessary for distance d to any full port system
    while dmin<N and (N-dmin)**2>2*dmin*J:dmin+=1
    if all_same:assert J==0 and dmin==N
    p=F((q-1)*comb(q-2,2)*factorial(q),4*q*B)
    assert sum(cp4.values())==K*p*q*B
    hist=Counter(cp4.values());hist[0]=q*B-len(cp4)
    return raw,N,I,Iproj,Delta,H,J,dmin,dict(sorted(hist.items())),p

def main():
    for q in (4,5,6):
        K=max(1,8*q**q//(q*q*factorial(q)))
        for same in (True,False):
            a=make(q,K,123+q,same)
            print("PACK",q,K,"one-slice" if same else "mixed",*a)
    # exact single component hit fraction and binomial probabilities;
    # expected rather than claimed outcome of optimizing a packing.
    for q in (5,7,11,23,49,101):
        B=q**q
        K=8*B//(q*q*factorial(q))
        p=F((q-1)*comb(q-2,2)*factorial(q),4*q*B)
        x=float(p);mu=float(K*p);p0=exp(K*log1p(-x));p1=mu*p0/(1-x)
        print("BINOM",q,"mean_C4",f"{mu:.9f}","zero",f"{p0:.9f}","one",f"{p1:.9f}")
    # Exact C4 probability for full (nontruncated) permutation components at fixed i.
    # A limit in which ~8 B/(q^3 q!) components are present gives expectation one.
    for q in (5,7,11,23,49,101):
        B=q**q;n=q+2
        K=max(1,4*B//(q*comb(n,2)*factorial(q)))
        p=F(q*comb(q-1,2)*factorial(q+1),4*q*B)
        print("FULL",q,"components",K,"mean_C4",f"{float(K*p):.9f}")

if __name__=="__main__":main()
