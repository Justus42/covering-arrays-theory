#!/usr/bin/env python3
"""A targeted extra-coordinate test for the twisted small countermodel."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from local import F
from itertools import combinations
for p in (5,7):
    K=F(p);q=K.q
    A=[t for t in range(1,q) if pow(K.norm[t],(p-1)//2,p)==1]
    eta=next(t for t in range(1,q) if pow(K.norm[t],(p-1)//2,p)==p-1)
    constraints=set()
    for R in combinations(A,4):
        prod=1;sum_=0
        for t in R:prod=K.mul[prod][t];sum_=K.add[sum_][t]
        constraints.add((K.inv[prod],K.mul[eta][sum_]))
    good=[]
    for u in range(q):
        for v in range(q):
            if all(K.norm[K.add[a][u]]!=K.norm[K.sub[v][b]] for a,b in constraints):good.append((u,v))
    print("extra c4+u*c0+v*c0^p",p,"candidate",q*q,"distinct constraints",len(constraints),"survivors",len(good),good[:4])
