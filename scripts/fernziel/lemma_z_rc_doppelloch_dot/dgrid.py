#!/usr/bin/env python3
from itertools import combinations,product
from collections import Counter,defaultdict
from math import isqrt

PAIRS=list(combinations(range(4),2))

def base(q,k,l):return ((k+l)%q,(k+2*l)%q,k,l)

def split(vals,m,first):
    assert first in vals
    A=[first]+[x for x in sorted(vals) if x!=first][:m-1];B=sorted(set(vals)-set(A))
    assert len(A)==len(B)==m
    return A,B

def match(A,B,make,occupied,forced=None):
    """Previous cubes' projected triples exclude fewer than |A| matchings.
    Forced pair omitted from the cyclic shift; checked separately."""
    out=[]
    A=list(A);B=list(B)
    if forced is not None:
        a,b=forced;A.remove(a);B.remove(b);w=make(a,b)
        # A forced shared row is already present in the current cube, exempted from occupied.
        assert w not in occupied
        out.append(w)
    for r in range(len(A)):
        rows=[make(x,B[(j+r)%len(B)]) for j,x in enumerate(A)]
        if all(x not in occupied for x in rows):return out+rows
    raise AssertionError('no matching')

def construct(q,t):
    assert q%2 and t%2==0 and 4*t<q and q>2
    m=(q-t+1)//2;K=set(range(t));L=K
    # same protected rows and columns: shared diagonal ab matchings
    H={};anchorsR={};anchorsC={};usedAR=set();usedBR=set();usedAC=set();usedBC=set()
    for i in range(t):
        rw=[base(q,k,i) for k in K if k!=i];cw=[base(q,i,l) for l in L if l!=i]
        banA={x[0] for x in rw+cw};banB={x[1] for x in rw+cw}
        A=sorted(set(range(q))-banA);B=sorted(set(range(q))-banB)
        # Choose enough matching rows with unused anchor values in both families.
        U=[a for a in A if a not in usedAR|usedAC];V=[b for b in B if b not in usedBR|usedBC]
        assert len(U)>=4 and len(V)>=4 and len(A)>=m+1 and len(B)>=m+1
        A=U[:4]+[a for a in A if a not in U[:4]][:m-3]
        B=V[:4]+[b for b in B if b not in V[:4]][:m-3]
        rows=list(zip(A,B));assert len(rows)==m+1
        H[i]=rows
        # row extra e_R=rows[0], row a*=rows[1][0]. col extra=e_C=rows[2], col a*=rows[3][0]
        anchorsR[i]=(A[1],B[0],rows[0]);anchorsC[i]=(A[3],B[2],rows[2]);usedAR.add(A[1]);usedBR.add(B[0]);usedAC.add(A[3]);usedBC.add(B[2])
    # build prescribed row cubes, then independent column cubes in swapped (k,l)
    def side(transpose,anchors):
        old=set();allrows=set();which={}
        for i in range(t):
            rw=[base(q,i,x) if transpose else base(q,x,i) for x in sorted(K-{i})]
            # use 3-tuples in chart (a,b,z) with z varying k (or l)
            residual=[(a,b,l if transpose else k) for a,b,k,l in rw]
            gapA={x[0] for x in residual};gapB={x[1] for x in residual};gapZ=K-{i}
            assert len(gapA)==len(gapB)==len(gapZ)==t-1
            astar,bstar,extra=anchors[i];main=[r for r in H[i] if r!=extra]
            A0={a for a,b in main};B0={b for a,b in main};A1=sorted(set(range(q))-gapA-A0);B1=sorted(set(range(q))-gapB-B0)
            assert len(A1)==len(B1)==m and astar in A0 and bstar in B1
            Z0,Z1=split(set(range(q))-gapZ,m,i)
            shared=[(a,b,i) for a,b in H[i]]
            assert not (set(shared+residual)&old)
            assert not (set(shared+residual)&(allrows-set()))
            # cross-cube matching avoidance (old=all previous protected 3-tuples)
            r1=match(A1,Z0,lambda a,z:(a,bstar,z),old,forced=(extra[0],i))
            r2=match(B1,Z1,lambda b,z:(astar,b,z),old)
            chart=set(shared+residual+r1+r2)
            assert len(chart)==q+m and not old&chart
            assert all(len({x[j] for x in chart})==q for j in range(3))
            for j in range(3):assert len({tuple(x[k] for k in range(3) if k!=j) for x in chart})==len(chart)
            old.update(chart);allrows.update(chart)
            actual={(a,b,i,z) if transpose else (a,b,z,i) for a,b,z in chart};which[i]=actual
        return set.union(*which.values()),which
    R,rows=side(False,anchorsR);C,cols=side(True,anchorsC)
    prot=R|C
    assert R&C=={base(q,k,l) for k in K for l in L if k!=l}|{(a,b,i,i) for i in K for a,b in H[i]}
    # line-simple across protected rows and columns
    def line(w,i):return tuple(w[k] for k in range(4) if k!=i)
    occ=[set() for _ in range(4)];face={ij:set() for ij in PAIRS};S=set()
    def add(x):
        assert x not in S and all(line(x,i) not in occ[i] for i in range(4)),x
        S.add(x)
        for i in range(4):occ[i].add(line(x,i))
        for ij in PAIRS:face[ij].add(tuple(x[k] for k in ij)) # these are fixed indices
    for x in sorted(prot):add(x)
    # add untouched background unless it conflicts with the protected rows
    kept=0
    for k in range(t,q):
        for l in range(t,q):
            x=base(q,k,l)
            if all(line(x,i) not in occ[i] for i in range(4)):add(x);kept+=1
    removed=q*q-kept
    pre=len(S);missing=[]
    for ij in PAIRS:
        for v in product(range(q),repeat=2):
            if v not in face[ij]:missing.append((ij,v))
    assert len(missing)<=6*removed
    repair=0
    for ij,v in missing:
        if v in face[ij]:continue
        free=[i for i in range(4) if i not in ij];possible=[range(t,q) if i in (2,3) else range(q) for i in free]
        y=[None]*4
        for i,a in zip(ij,v):y[i]=a
        assert all(y[i] is None or y[i]>=t for i in (2,3))
        for vals in product(*possible):
            for i,a in zip(free,vals):y[i]=a
            x=tuple(y)
            if all(line(x,i) not in occ[i] for i in range(4)):add(x);repair+=1;break
        else:raise AssertionError(('repair failed',ij,v))
    assert all(len(v)==q*q for v in face.values());assert all(len(x)==len(S) for x in occ)
    # independent verification of protected cubes and D crosses from final S
    rfaces=defaultdict(list);cfaces=defaultdict(list)
    for x in S:
        if x[3] in L:rfaces[x[3]].append(x)
        if x[2] in K:cfaces[x[2]].append(x)
    def cube_stats(X,free):
        group={i:defaultdict(list) for i in free}
        for x in X:
            for i in free:group[i][x[i]].append(x)
        H={}
        for i in free:
            big=[(v,Y) for v,Y in group[i].items() if len(Y)>2]
            assert len(big)==1 and len(big[0][1])==m+1
            H[i]=big[0]
        assert len(X)==q+m and all(len(g)==q for g in group.values())
        return H
    rs={i:cube_stats(rfaces[i],(0,1,2)) for i in L};cs={i:cube_stats(cfaces[i],(0,1,3)) for i in K}
    D=0
    for k,l in product(sorted(K),sorted(L)):
        if k==l:
            assert rs[l][2][0]==k and cs[k][3][0]==l
            assert rs[l][0][0]!=cs[k][0][0] and rs[l][1][0]!=cs[k][1][0]
            continue
        assert all(w[2]!=k for i in (0,1) for w in rs[l][i][1]);assert all(w[3]!=l for i in (0,1) for w in cs[k][i][1]);D+=1
    eps=len(S)-q*q
    print('q',q,'t',t,'rows',len(S),'eps',eps,'protected',len(prot),'baseline kept',kept,'repair',repair,'double holes',D,'q*D/eps',f'{q*D/eps:.5f}')
    return S

if __name__=='__main__':
    for q,t in ((31,2),(61,4),(101,6),(211,10),(401,14),(809,24)):
        construct(q,t)
