#!/usr/bin/env python3
from itertools import permutations, product
from collections import Counter
from math import factorial
from fractions import Fraction as F
from random import Random

def residual_num(q, counts, cache):
    key=tuple(sorted(counts))
    if key not in cache:
        e=[1]+[0]*q
        for m in key:
            for k in range(q,0,-1):e[k]+=m*e[k-1]
        cache[key]=q**q*(key==(1,)*q)-sum(e[k]*(-1)**(q-k)*factorial(q-k)*q**k for k in range(q+1))
    return cache[key]

def cross(q,passes,cache):
    r=len(passes)
    e=0
    for a in permutations(range(q),r):
        c=[1]*q
        for j,x in enumerate(a):c[x]-=1;c[passes[j][x]]+=1
        e+=residual_num(q,c,cache)
    return F(e*factorial(q-r),q**q)

def main():
    for q in (2,3,4):
        p=list(permutations(range(q)));id=tuple(range(q));c={}
        res=[cross(q,tail,c) for tail in product(p,repeat=q-1)]
        assert min(res)>=0
        print('complete q',q,'pairs',len(res),'min',min(res))
    for q in (5,7,9):
        c={};P=tuple(tuple((i+j)%q for j in range(q)) for i in range(1,q))
        a=cross(q,P,c);rho=a*F(q**q,factorial(q)**2)
        print('cyclic q',q,'cross',a,'normalized by random intersection',rho)
        if q in (5,7):assert a<0
        if q==5:
            # independent direct full pair kernel (different from multiplicity polynomial)
            X=list(permutations(range(q)));Y=[tuple((v+i)%q for i,v in enumerate(x)) for x in X]
            k=sum((q-1)**(q-d)*(-1)**d for x in X for y in Y for d in [sum(u!=v for u,v in zip(x,y))])
            assert a==len(set(X)&set(Y))-F(k,q**q)
            print('  direct pair check passed')
    for q in (6,8,10,12,16):
        c={};rng=Random(1700+q);best=None;tests=0
        for r in (1,2,3,4):
            if r>q:continue
            for p in [tuple(tuple((i+1)%q for i in range(q)) for _ in range(r))]+[tuple(tuple(rng.sample(range(q),q)) for _ in range(r)) for _ in range(8 if q<=10 else 3)]:
                a=cross(q,p,c);best=a if best is None else min(best,a);tests+=1
        print('sparse changes q',q,'tests',tests,'min',best,'negative?',best<0)

if __name__=='__main__':main()
