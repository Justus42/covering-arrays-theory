#!/usr/bin/env python3
# Reproducible small test of the block transport inequalities at every edge of a path.
from gauge import base_sheet,Sheet,dist,gauge,check_pair
from itertools import product,combinations
from functools import lru_cache
from fractions import Fraction
import random


def main():
    p=7;N=6;rng=random.Random(38491);base=base_sheet(p,N,rng)
    blocks=((0,1),(2,3),(4,5));ref=(2,0,1,0,3,4)
    # Context-dependent relabeling of one input: exact on most restrictions, not a global relabeling.
    shifted=base.perturb(0,0,1)
    def f(x):return (shifted if x[2]==1 else base).value(x)
    def fixed(S,z):return {i:z[i] for i in range(N) if i not in S}
    @lru_cache(None)
    def model(S,context):
        z=dict(zip((i for i in range(N) if i not in S),context))
        return (shifted if z.get(2)==1 else base).restrict(z)
    def get(S,z):return model(tuple(S),tuple(z[i] for i in range(N) if i not in S))
    def localerror(P,z):
        n=0
        for x in product(range(p),repeat=len(P.inputs)):
            y=list(z)
            for i,t in zip(P.inputs,x):y[i]=t
            n+=P.value(x)!=f(tuple(y))
        return n
    # Complete counts of errors for all contexts of the three blocks and their unions.
    E={};Q=p**N
    for S in list(blocks)+[tuple(sorted(a+b)) for a,b in combinations(blocks,2)]:
        err=0
        for z0 in product(range(p),repeat=N-len(S)):
            z=[0]*N
            for i,t in zip([i for i in range(N) if i not in S],z0):z[i]=t
            err+=localerror(get(S,z),tuple(z))
        E[S]=err
    print('block and union exact approximation errors of',Q,sorted(E.items()))
    glob={}
    for B in blocks:
        P=get(B,ref);glob.update({i:P.labs[i] for i in B})
    glob.update({i:get(blocks[0],ref).labs[i] for i in (N,N+1)})
    # Check realized path triangle costs and new model distance on a deterministic sample.
    seen=0;worst=0
    for _ in range(60):
        z=tuple(rng.randrange(p) for _ in range(N));i=rng.randrange(3);B=blocks[i];w=list(ref);start=get(B,ref);P=start;cost=0
        for j,C in enumerate(blocks):
            if i==j:continue
            U=tuple(sorted(B+C));J=get(U,w)
            q0=J.restrict({k:w[k] for k in C});check_pair(P,q0)
            for k in C:w[k]=z[k]
            Q0=get(B,w);q1=J.restrict({k:w[k] for k in C});check_pair(Q0,q1)
            cost+=gauge(P,q0)+gauge(Q0,q1);P=Q0
        seen+=1;assert gauge(start,P)<=min(p,cost)
        H,D=P.rename(glob);change=dist(P,H);assert change*p<=D*p**len(B);worst=max(worst,D)
    print('transported block paths',seen,'maximum name distance numerator',worst)
    # exact global error with chosen names and true affine coefficient system after alignment
    H,_=base.rename(glob);err=sum(H.value(x)!=f(x) for x in product(range(p),repeat=N));print('global candidate error',err,'of',Q)

if __name__=='__main__':main()
