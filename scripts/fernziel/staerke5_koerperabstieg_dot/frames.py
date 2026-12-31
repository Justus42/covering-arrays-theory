#!/usr/bin/env python3
"""Exhaustive 2x2 centralizers, 5-coordinate equality partitions."""
from itertools import product,combinations
from math import comb
from collections import Counter
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from geometry import rref
def mul(A,B,p):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)
def delta(A,B,p):return tuple((a-b)%p for a,b in zip(A,B))
def irred(A,p):
    a,b,c,d=A;t=(a+d)%p;n=(a*d-b*c)%p
    return all((x*x-t*x+n)%p for x in range(p))
def scalar(A):return A[1]==A[2]==0 and A[0]==A[3]
for p in (5,7):
    I=(1,0,0,1);basis=[tuple(int(i==j) for i in range(4)) for j in range(4)]
    fields=set();ns=0
    for A in product(range(p),repeat=4):
        M=[delta(mul(A,J,p),mul(J,A,p),p) for J in basis]
        rank=len(rref(list(zip(*M)),p)[1])
        assert rank==(0 if scalar(A) else 2)
        if scalar(A):continue
        ns+=1
        if irred(A,p):
            K=frozenset(tuple((x*a+y*b)%p for a,b in zip(I,A)) for x in range(p) for y in range(p))
            assert len(K)==p*p
            fields.add(K)
    assert len(fields)==p*(p-1)//2
    print("centralizers",p,"nonscalar",ns,"irreducible field algebras",len(fields))
partset=set()
# Generate all partitions of 5 using restricted growth strings, independent enumeration.
for ar in product(range(5),repeat=5):
    if ar[0]!=0 or any(ar[i]>1+max(ar[:i]) for i in range(1,5)):continue
    partset.add(ar)
assert len(partset)==52
C=Counter()
for ar in partset:
    n=tuple(sorted(Counter(ar).values(),reverse=True))
    x=sum(comb(a,2) for a in n)
    y=sum(comb(a,3) for a in n)
    assert 3*x<=2*y+10
    C[(n,x,y)]+=1
print("partitions",len(partset))
for (n,x,y),m in sorted(C.items(),reverse=True):print(" ",n,"pair",x,"triple",y,"multiplicity",m)
assert (2*210+10*45)//3==290
assert (290+30)//10==32
print("bound: total pair visible <=320, one <=32")
