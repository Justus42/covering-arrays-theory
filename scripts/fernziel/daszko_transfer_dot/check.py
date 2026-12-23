from itertools import product,combinations
from collections import Counter
from math import comb
from fractions import Fraction

def det(a,b,q):return (a[0]*b[1]-a[1]*b[0])%q

def witness(q):
    H=((1,0),(0,1),(1,1),(1,2))
    assert all(det(a,b,q) for a,b in combinations(H,2))
    C={( (-a-b)%q,(-a-2*b)%q,a,b) for a,b in product(range(q),repeat=2)}
    extras=set()
    for i,j in combinations(range(4),2):
        c=next(c for c in range(1,q) if all(det(((H[i][0]+c*H[j][0])%q,(H[i][1]+c*H[j][1])%q),h,q) for h in H))
        for a in range(1,q):
            v=[0]*4;v[i]=a;v[j]=a*c%q;extras.add(tuple(v))
    S=C|extras
    assert len(S)==q*q+6*(q-1)
    assert all(len({tuple(x[i] for i in J) for x in S})==q*q for J in combinations(range(4),2))
    assert all(len({tuple(x[i] for i in J) for x in S})==len(S) for J in combinations(range(4),3))
    assert all(sum(x[i]==x[j]==0 for x in S)==q for i,j in combinations(range(4),2))
    counts=[Counter(x[i] for x in S) for i in range(4)]
    # Verify exact row packing, column moment, and coupled integer CS lower bound.
    plus=0; max_slack=-10**9; sum_cs=Fraction(0); overlaps=0
    pair_counts={J:Counter(tuple(x[i] for i in J) for x in S) for J in combinations(range(4),2)}
    for x in S:
        T=[i for i in range(4) if counts[i][x[i]]==q]
        L=[i for i in range(4) if i not in T]
        U=len(S)-1-len(T)*(q-1)
        V=sum(counts[i][x[i]]-1 for i in L)
        assert U>=0
        # tight neighbors can't intersect any other coordinate class
        assert all(pair_counts[tuple(sorted((i,j)))][tuple(x[k] for k in sorted((i,j)))]==1 for i in T for j in range(4) if j!=i)
        actual=sum(pair_counts[i,j][x[i],x[j]]-1 for i,j in combinations(L,2))
        lower=Fraction(V*(V-U),2*U) if U else Fraction(0)
        assert actual>=max(0,lower)
        plus+=V>U;max_slack=max(max_slack,V-U);sum_cs+=max(0,lower);overlaps+=actual
    e=len(S)-q*q
    assert overlaps==sum(m*(m-1) for c in pair_counts.values() for m in c.values())
    print(q,len(S),e,'6x',q,'active rows',plus,'max V-U',max_slack,'pairs',overlaps//2,'CS lower',sum_cs)

print('q N excess central heavy faces forced-row counts, exact pair totals')
for q in (5,7,11,13,23,31):witness(q)

# Global version: actual geradeneinfach arrays, trimmed parity code,
# solely to test the identity, not to give window counterexamples.
from collections import defaultdict
from random import Random

def global_check(q):
    n=q+2; P=list(combinations(range(n),2)); T=list(combinations(range(n),3))
    def key(x,J): return tuple(x[i] for i in range(n) if i not in J)
    S=[x+((-sum(x))%q,) for x in product(range(q),repeat=n-1)]
    cnt={J:Counter(key(x,J) for x in S) for J in P}
    Random(23).shuffle(S); keep=[]
    for x in S:
        if all(cnt[J][key(x,J)]>1 for J in P):
            for J in P:cnt[J][key(x,J)]-=1
        else:keep.append(x)
    assert all(len(c)==q**q and min(c.values())>=1 for c in cnt.values())
    assert all(len({key(x,(i,)) for x in keep})==len(keep) for i in range(n))
    fibers={J:defaultdict(list) for J in T}
    for idx,x in enumerate(keep):
        for J in T:fibers[J][key(x,J)].append(idx)
    tight=loose=nonzero=0
    for idx,x in enumerate(keep):
        degrees=Counter(); Sx=0; u=0
        for J in T:
            y=fibers[J][key(x,J)]; m=len(y); assert m>=q
            if m==q:
                tight+=1
                assert all(sum(a!=b for a,b in zip(x,keep[j]))==3 for j in y if j!=idx)
            else:
                loose+=1; u+=1;Sx+=m-q
                degrees.update(j for j in y if j!=idx)
        A=sum(v==q for v in degrees.values()); B=sum(v==1 for v in degrees.values())
        assert len(degrees)==A+B
        assert all(sum(a!=b for a,b in zip(x,keep[j]))==(2 if v==q else 3) for j,v in degrees.items())
        assert sum(degrees.values())==q*A+B==u*(q-1)+Sx
        assert sum(v*v for v in degrees.values())==q*q*A+B
        assert (A+B)*(q*q*A+B)-(q*A+B)**2==A*B*(q-1)**2
        nonzero+=bool(A and B)
    print('global',q,len(keep),'tight',tight,'loose',loose,'nonzero slack rows',nonzero)

for q in (3,4): global_check(q)

