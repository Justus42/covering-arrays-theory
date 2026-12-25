#!/usr/bin/env python3
"""Exact local cycle certificate (no solver)."""
from itertools import combinations
from fractions import Fraction as F

def witness(p,A):
    A=set(A); degree=dict.fromkeys(A,2)
    def rec(left):
        if not left:return [] if not any(degree.values()) else None
        a,*l=left
        for d in range(1,(p+1)//2):
            x,y=(a-d)%p,(a+d)%p
            if not degree.get(x) or not degree.get(y):continue
            degree[x]-=1;degree[y]-=1
            ans=rec(l)
            degree[x]+=1;degree[y]+=1
            if ans is not None:return [(a,d,x,y)]+ans
        return None
    return rec(sorted(A))

for p,m in ((3,3),(5,4),(7,5)):
    counts=[]
    for a in range(1,m+1):
        count=sum(witness(p,A) is not None for A in combinations(range(p),a))
        counts.append(count)
    assert counts[-1]>0 and not any(counts[:-1])
    print(f'p={p}: possible active subsets for sizes 1..{m}: {counts}')
    # all q=p^n,n>=2 if linear inequality holds at q=p^2 and slope positive
    slope=F(m-1,2)*F(p-1,2*p)-F(p-1,8)
    if p!=3:assert slope>0 and slope*p*p>F(3*(p-1),8)
    else:assert slope>0 and slope*27>F(3*(p-1),8)
A=(0,1,2,4,7);edges=[(0,4,7,4),(1,1,0,2),(2,2,0,4),(4,3,1,7),(7,5,2,1)]
assert {a for a,d,x,y in edges}==set(A)
assert sorted(d for a,d,x,y in edges)==list(range(1,6))
assert all(x==(a-d)%11 and y==(a+d)%11 for a,d,x,y in edges)
assert sorted([x for a,d,x,y in edges]+[y for a,d,x,y in edges])==sorted(list(A)*2)
assert all(sum((a+d)%11 in A for a in A)==2 for d in range(1,6))
w=F(11,12);v=1-w
assert w*5+v*11==F(11,2) and w*2+v*11==F(11,4)
print('p=11: exact relaxed coset witness, active 5 and size 5 or 11, weights 11/12 and 1/12, each direction used once')
