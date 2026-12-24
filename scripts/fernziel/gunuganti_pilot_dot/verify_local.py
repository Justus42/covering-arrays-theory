"""Independent integer and array controls for the new inequalities."""
from itertools import product,combinations
from random import Random
from fractions import Fraction as F
from collections import Counter
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import sdp3_core as C
from pilot import cuts,plus,star
from single import selected

def pol(x,r):return (x-r)*(x-r-1)
def line_id(v,r):
    q=len(v); a=r//2; Y=sum(v)-q*a
    if r%2: rhs=(q-2)*sum(pol(x,a) for x in v)+(Y-q)*(Y-q+1)
    else: rhs=(q-2)*sum(pol(x,a) for x in v)+Y*(Y-1)
    assert sum(pol(x+y,r) for x,y in combinations(v,2))==rhs
    assert rhs>=0
cnt=0
for q in range(2,8):
    for v in product(range(4),repeat=q):
        for r in range(-2,9):
            line_id(v,r);cnt+=1
print('integer line identities',cnt)

def check(q,seed):
    n=q+2; X=list(product(range(q),repeat=n)); B=q**(n-2)
    S={x for x in X if sum(x)%q==0}
    # Greedy remove from a genuinely line-simple cover, preserve every projection.
    rng=Random(seed); order=sorted(S);rng.shuffle(order)
    dirs=list(combinations(range(n),2))
    def fkey(x,i,j):return tuple(t for a,t in enumerate(x) if a not in (i,j))
    fs=[Counter(fkey(x,i,j) for x in S) for i,j in dirs]
    for x in order:
        keys=[fkey(x,i,j) for i,j in dirs]
        if all(Fs[k]>1 for Fs,k in zip(fs,keys)):
            S.remove(x)
            for Fs,k in zip(fs,keys): Fs[k]-=1
    assert C.covers(n,q,S)
    L=[Counter(x[:i]+x[i+1:] for x in S) for i in range(n)]
    assert max(max(l.values()) for l in L)==1
    g={x:2*(x in S)+sum(L[i][x[:i]+x[i+1:]]-(x in S) for i in range(n)) for x in X}
    # note L is line count and line-simple, independent of star code
    ctr=Counter(); empt=0; checkcnt=0
    for i in range(n):
        for x in X:
            if x[i]!=0:continue
            line=[x[:i]+(a,)+x[i+1:] for a in range(q)]
            vals=[g[z] for z in line]
            face_sum=sum(fs[k][fkey(x,a,b)] for k,(a,b) in enumerate(dirs) if i in (a,b))
            assert sum(vals)==face_sum and face_sum>=q+1
            if not any(z in S for z in line):
                empt+=1
                for z in vals:ctr[z]+=1
            checkcnt+=1
    raw=sum(ctr[c]*pol(c,1) for c in ctr)
    V=len(X)-len(S)
    cdist=Counter(g[x] for x in X if x not in S)
    T1,T2,T3=[sum(m*__import__('math').comb(c,k) for c,m in cdist.items()) for k in (1,2,3)]
    assert raw==sum(m*(n-c)*pol(c,1) for c,m in cdist.items())==2*n*(T2-T1+V)-6*T3
    Y=C.moments_of_set(n,q,S)
    P=selected(q,1)
    cut=next(f for f,l in P.lin if l=='Int g r=1 empty-line')
    assert C.evalform(cut,Y)==F(raw,len(X)*n)
    for f,lab in cuts(n,q,'extended',empty=True):
        assert C.evalform(f,Y)>=0,lab
    print('CA',q,n,len(S),'empty lines',empt,'line ids',checkcnt,'moment',str(F(raw,len(X)*n)),'all cut forms nonnegative')
    # Negative control: the point cut is valid for simple sets but not generically
    # multiplying by 1-l if l>1. A full grid has 1-l<0, g very large.
    G=2+n*(q-1)
    assert (1-q)*pol(G,1)<0
    print('non-simple control',q,(1-q)*pol(G,1))
for q,s in [(2,42),(3,43)]:
    check(q,s)
