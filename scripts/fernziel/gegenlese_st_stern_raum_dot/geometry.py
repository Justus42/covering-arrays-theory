"""Independent PG(2,p), affine layers and exact graph checks. Python stdlib only."""
from itertools import combinations
from functools import reduce
from operator import xor
from math import comb
from random import Random

def add(a,b,p):return tuple((x+y)%p for x,y in zip(a,b))
def sub(a,b,p):return tuple((x-y)%p for x,y in zip(a,b))
def scale(a,c,p):return tuple(x*c%p for x in a)
def dot(a,b,p):return sum(x*y for x,y in zip(a,b))%p
def cross(a,b,p):return ((a[1]*b[2]-a[2]*b[1])%p,(a[2]*b[0]-a[0]*b[2])%p,(a[0]*b[1]-a[1]*b[0])%p)
def norm(a,p):
    a=tuple(x%p for x in a)
    return scale(a,pow(next(x for x in a if x),-1,p),p) if any(a) else None
def points(p):
    return [(1,a,b) for a in range(p) for b in range(p)]+[(0,1,a) for a in range(p)]+[(0,0,1)]
def secants(K,p):return sorted({norm(cross(a,b,p),p) for a,b in combinations(K,2)})
def tangcnt(P,L,p):return sum(dot(P,l,p)==0 for l in L)

def make(p,d,j,C):
    assert len(set(C))==j
    # In affine chart z=1, exceptional columns (0,0) and (1,-1).
    # The two unblocked affine directions are read by intersecting the only
    # two remaining unblocked lines through each of these columns.
    A=(0,0,1); X=[(0,0,1),(1,p-1,1)]
    K=[(1,t,0) for t in range(p-2)]+X
    L=secants(K,p); Z=[z for z in points(p) if not tangcnt(z,L,p)]
    assert len(Z)==2
    z=norm((0,1,1),p);assert z in Z
    g=[scale(z,c,p) for c in range(p)]
    inside=[g[c] for c in range(p) if c not in C]
    # independent construction: direct backtracking over field values for
    # the second family; no code or forbidden-direction formula from Opus.
    if j==1:
        assert d==2
        y=g[C[0]]
        cand=[add(y,x,p) for x in X+[K[0]]]
        return K,L,Z,inside,cand
    assert j==d
    cand=[]
    perm=C[1:]+C[:1]
    for c,cp in zip(C,perm):
        lam=(cp-c)%p # z and x1 have last coord 1
        cand.append(add(g[c],scale(X[0],lam,p),p))
    SK=set(K)
    for c in C:
        for lam in range(1,p):
            w=add(g[c],scale(X[1],lam,p),p)
            if w not in cand and all(norm(sub(w,x,p),p) not in SK for x in cand):
                cand.append(w);break
        else:raise AssertionError('no lambda')
    return K,L,Z,inside,cand

def exact(p,d,j,C,verbose=False):
    K,L,Z,g,R=make(p,d,j,C);W=g+R
    assert len(W)==len(set(W))==p+d
    assert len(K)==p and len(L)==2*p-2 # 1+2(p-2)+1
    assert all(len({dot(w,l,p) for w in W})==p for l in L)
    assert all(norm(sub(x,y,p),p) not in K for x,y in combinations(W,2))
    def conflict(x,y):return any(dot(sub(x,y,p),l,p)==0 for l in L)
    assert not any(conflict(x,y) for x,y in combinations(g,2))
    # enumerate independent subsets of the off-line set; all compatible
    # on-line points may be added, hence genuine global independence optimum.
    Rbad=[sum(1<<j for j,y in enumerate(R) if i!=j and conflict(x,y)) for i,x in enumerate(R)]
    Gbad=[sum(1<<j for j,y in enumerate(g) if conflict(x,y)) for x in R]
    best=0;nodes=0
    def visit(i,sel,forbidden):
        nonlocal best,nodes
        nodes+=1
        best=max(best,sel.bit_count()+len(g)-forbidden.bit_count())
        for k in range(i,len(R)):
            if not (sel&Rbad[k]):visit(k+1,sel|1<<k,forbidden|Gbad[k])
    visit(0,0,0)
    # independent augmenting path matcher between R and g
    match=[-1]*len(g)
    def aug(i,seen):
        for j in range(len(g)):
            if Gbad[i]>>j&1 and j not in seen:
                seen.add(j)
                if match[j]<0 or aug(match[j],seen):match[j]=i;return True
        return False
    m=sum(aug(i,set()) for i in range(len(R)))
    tau=len(W)-best
    assert m==tau==d+j
    assert all(tangcnt(x,L,p)==p-1 for x in K[-2:])
    assert all(2*tangcnt(x,L,p)>=p+2*d for x in K[-2:])
    if verbose:print('explicit W',p,d,j,W)
    print('layer',p,d,j,'missing',C,'sec',len(L),'Z',len(Z),'alpha',best,'tau',tau,'M',m,'search_nodes',nodes)
    return K,L,W

if __name__=='__main__':
    rng=Random(311)
    for p,d in [(7,2),(11,2),(11,3),(13,4),(17,5),(19,6),(23,7),(31,10)]:
        exact(p,d,d,list(range(d)),verbose=(p==7))
        exact(p,d,d,rng.sample(range(p),d))
    for p in (7,11,13,31):exact(p,2,1,[3],verbose=(p==7))
    print('all layer checks passed')
