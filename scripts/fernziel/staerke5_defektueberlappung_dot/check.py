#!/usr/bin/env python3
"""Read-only follow-up: normalize genuine holes, count joint defect endpoints,
and test the forced full-map overlaps. No Andre or spread enumeration."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import base as b
from itertools import product,combinations
from collections import Counter
import random

plus,sub,neg,scale,det,mm,inv,col=b.plus,b.sub,b.neg,b.scale,b.det,b.mm,b.inv,b.col
rankmod=b.rankmod
edge_data=b.edge_data
def setfield(p0):
    global p,q,N,F,I,O,Z,J0,Kmat,W
    p=b.p=p0;q=p*p
    N=b.N=next(x for x in range(2,p)if pow(x,(p-1)//2,p)==p-1)
    F=b.F=list(product(range(p),repeat=2));Z=b.Z=(0,0);J0=b.J0=(1,0)
    Kmat=b.Kmat={b.field(x)for x in F};I=b.I=b.field(J0);O=b.Zmat=b.field(Z)
    W=[(1,x)for x in range(p)]+[(0,1)]
def model():
    # Prior check.py's two genuine families and deliberately dependent third.
    X=[x for x in F if x!=Z]
    S=[b.field(x)for x in X]
    C=[[b.field(b.fm(x,x))for x in X],[b.field(b.fi(x))for x in X],
       [scale(2,b.field(b.fm(x,x)))for x in X]]
    return S,C
def roots(ch,i):
    A=[x for x in ch[i]if x is not None]
    return b.missing_pair(A)
def normalize(S,C,o=0):
    assert o==0
    S1=[mm(s,inv(S[0]))for s in S]
    C1=[[mm(sub(c,c0[0]),inv(S[0]))for c in c0]for c0 in C]
    D,V=edge_data(S1,C1);CC=[]
    for r in range(len(C1)):
        L,M=sorted(roots(D[r],0));P=inv(sub(M,L))
        CC.append([mm(P,plus(c,mm(L,sub(s,I))))for s,c in zip(S1,C1[r])])
    D2,V2=edge_data(S1,CC)
    assert S1[0]==I and all(c[0]==O for c in CC)
    for r in range(len(C1)):
        assert roots(D2[r],0)==roots(V2[r],0)=={O,I}
        for i in range(1,len(S1)):
            assert det(D2[r][0][i]) and det(sub(D2[r][0][i],I))
    return S1,CC,D2,V2
def canon(w):
    t=next(x for x in w if x);return scale(pow(t,-1,p),w)
def match(ch,L,w):
    n=len(ch)
    E={(i,j)for i,j in combinations(range(n),2)if col(sub(ch[i][j],L),w)==Z}
    v=[x for e in E for x in e]
    assert len(v)==len(set(v))
    return E,set(v)
def comps(E):
    H={}
    for i,j in E:H.setdefault(i,set()).add(j);H.setdefault(j,set()).add(i)
    done=set();L=[]
    for i in sorted(H):
        if i in done:continue
        S={i};st=[i]
        while st:
            for j in H[st.pop()]:
                if j not in S:S.add(j);st.append(j)
        done|=S;L.append((len(S),sum(len(H[j])for j in S)//2))
    return sorted(L,reverse=True)
def count_overlap(S,C,D,V):
    n=len(S);m=n-1
    Ddup=[0]*3
    # exact count of exceptional matrices, verify the proof's individual cap
    for r in range(3):
        zeros=(sum(c==I for c in C[r][1:]),
               sum(plus(c,s)==O for c,s in zip(C[r][1:],S[1:])))
        assert max(zeros)<=2
    stat=Counter();Nbad=Counter();Ndir=Counter()
    for i in range(n):
        for r in range(3):
            hx,hy=roots(D[r],i),roots(V[r],i)
            Nbad[r]+=4-len(hx&{O,I})-len(hy&{O,I})
    assert all(v>=2*n-6 for v in Nbad.values())
    for i in range(1,n):
        for w in W:
            v=col(inv(S[i]),w)
            present=[]
            for r in range(3):
                targets=[Z,w,col(neg(C[r][i]),v),col(sub(I,C[r][i]),v)]
                assert targets[0]!=targets[2] and targets[1]!=targets[3]
                d=int(targets[0]==targets[3])+int(targets[1]==targets[2]);Ddup[r]+=d
                vals={col(A,w):j for j,A in enumerate(D[r][i])if j!=i}
                assert len(vals)==q-2
                P=[int(x in vals)for x in targets]
                assert sum(P)>=2-d
                vv={col(A,v)for A in V[r][i]if A is not None}
                assert bool(P[2])==(Z in vv) and bool(P[3])==(v in vv)
                present.append(P)
            now=0
            for r,s in combinations(range(3),2):
                for axis in (0,1):
                    for a,c in product(range(2),repeat=2):
                        if present[r][2*axis+a] and present[s][2*axis+c]:
                            stat[r,s,axis,a,c]+=1;now+=1
            d=sum(
                int(Z==col(sub(I,C[r][i]),v))+int(w==col(neg(C[r][i]),v))
                for r in range(3))
            assert now>=4-2*d
    assert all(d<=2*m+4*p for d in Ddup)
    lower=4*m*(p-2)-24*p
    assert sum(stat.values())>=lower
    # Audit via independently formed matching endpoints at the actual w in each axis.
    external=Counter()
    for r,s in combinations(range(3),2):
        for axis,charts in [(0,D),(1,V)]:
            for a,c in product(range(2),repeat=2):
                for w in W:
                    Er,Ar=match(charts[r],(O,I)[a],w)
                    Es,As=match(charts[s],(O,I)[c],w)
                    external[r,s,axis,a,c]+=len(Ar&As)
    assert external==stat
    print('normalized three-family relaxation: bad vertex counts',sorted(Nbad.items()),'cross coincidences',Ddup)
    print('forced directional endpoint incidence',sum(stat.values()),'bound',lower,'max cell',max(stat.values()),'generic lower/cell',(lower+23)//24)
    # Genuine r=0,s=1 pair: MR2 holds. Strongest overlap of two actual failed candidates.
    records=[]
    for axis,charts in [(0,D),(1,V)]:
        for a,c in product(range(2),repeat=2):
            h=shared=largest=0;z=0;fail=[False,False]
            for w in W:
                Er,Ar=match(charts[0],(O,I)[a],w)
                Es,As=match(charts[1],(O,I)[c],w)
                assert len(Er&Es)<=1
                h+=len(Ar&As);shared+=len(Er&Es)
                fail[0]|=bool(Er);fail[1]|=bool(Es)
                cs=comps(Er^Es);largest=max(largest,cs[0][0]if cs else 0)
                z=max(z,len(Ar&As)-2*len(Er&Es))
            if all(fail):records.append((h,shared,largest,z,axis,a,c))
    assert records
    best=max(records);assert best[0]>2*best[1] and best[2]>3
    print('genuine two-family failed candidates: endpoints/shared-edge-incidences/largest-alternating-component/max-divergence/axis/roots',best)
    no=[v for v in records if v[1]==0]
    assert no and max(no)[0]>0
    print('genuine failed pair with ZERO common defect edges',max(no))
    # At most 1 shared exact edge, finite test on all directed w. MR2 is not
    # true for the dependent third family: demonstrate on a literal quadruple.
    assert b.check_rank(D,(0,1),(0,1,2,3))
    assert not b.check_rank(D,(0,2),(0,1,2,3))
    print('third-family control: common transport, mixed MR2 fails for duplicate')

def kernel(A):
    A=[list(v)for v in A];rs=0;piv=[]
    for j in range(len(A[0])):
        k=next((k for k in range(rs,len(A))if A[k][j]),None)
        if k is None:continue
        A[k],A[rs]=A[rs],A[k];d=pow(A[rs][j],-1,p);A[rs]=[d*x%p for x in A[rs]]
        for k in range(len(A)):
            if k!=rs and A[k][j]:
                d=A[k][j];A[k]=[(x-d*y)%p for x,y in zip(A[k],A[rs])]
        piv.append(j);rs+=1
        if rs==len(A):break
    B=[]
    for j in range(len(A[0])):
        if j in piv:continue
        x=[0]*len(A[0]);x[j]=1
        for k,l in enumerate(piv):x[l]=-A[k][j]%p
        B.append(tuple(x))
    return B
def blockrows(H):
    return [sum((list(x[2*k:2*k+2])for x in row),[])for row in H for k in range(2)]
def span(B,d):
    for t in product(range(p),repeat=len(B)):
        yield tuple(sum(c*v[j]for c,v in zip(t,B))%p for j in range(d))
def site(S,z):
    y,x=z[:2],z[2:]
    if y==Z:return -1
    if x==Z:return -2
    ck=[k for k,s in enumerate(S)if col(s,y)==x]
    assert len(ck)==1
    return ck[0]
def fullmap_overlap(S,C,D,V):
    n=len(S);m=n-1;H=[];allpoints=0;allhidden=0;countby=Counter();dup=0
    # In the neighboring genuine q-point shortening, use projection through
    # j of (I,X^r,X^s) with two anchors; missing pairs complete the spread.
    # Count projected candidate direction hits independently of kernel solve.
    X=[D[0][0][i]for i in range(n)];Y=[D[1][0][i]for i in range(n)]
    for i in range(1,n):
        Q=[mm(sub(Y[j],Y[i]),inv(sub(X[j],X[i])))for j in range(1,n)if j!=i]
        assert len(Q)==q-3
        M=b.missing_pair([O]+Q)
        RR={(a,c):mm(sub((O,I)[c],Y[i]),inv(sub((O,I)[a],X[i])))for a,c in product(range(2),repeat=2)}
        assert (RR[0,0]==RR[1,1])==(Y[i]==X[i])
        assert (RR[0,1]==RR[1,0])==(Y[i]==sub(I,X[i]))
        for w in W:
            vals={col(A,w)for A in Q};miss={col(A,w)for A in M}
            assert len(vals)==q-3 and len(miss)==2 and not vals&miss
            d=int(col(RR[0,0],w)==col(RR[1,1],w))+int(col(RR[0,1],w)==col(RR[1,0],w));dup+=d
            hits=0
            for ac,A in RR.items():
                if col(A,w) in vals:countby[ac]+=1;hits+=1
            assert hits>=2-d
    assert sum(Y[i]==X[i]for i in range(1,n))<=2
    assert sum(Y[i]==sub(I,X[i])for i in range(1,n))<=2
    assert dup<=2*m+4*p
    for a,c in product(range(2),repeat=2):
        # Same root in x and y at the common anchor. Full maps on both axes.
        L,M=(O,I)[a],(O,I)[c]
        A=[plus(C[0][i],mm(L,sub(S[i],I)))for i in range(n)]
        B=[plus(C[1][i],mm(M,sub(S[i],I)))for i in range(n)]
        assert A[0]==B[0]==O and all(det(x)for x in A[1:]+B[1:])
        cnt=Counter();seen=set();xyz=Counter();witness=None
        for i,j in combinations(range(1,n),2):
            # Kernel of residual matrix [A_i,A_j;B_i,B_j] in column variables.
            K=kernel(blockrows([[A[i],A[j]],[B[i],B[j]]]))
            cnt[len(K)]+=1
            if not K:continue
            local=set()
            for v in span(K,4):
                if not any(v):continue
                x,y=v[:2],v[2:]
                z=plus(x,y)+plus(col(S[i],x),col(S[j],y))
                assert any(z);z=canon(z)
                local.add(z)
                assert site(S,z) not in (0,i,j)
                # Independent check on full base evaluation:
                u,t=z[:2],z[2:]
                assert plus(col(sub(V[0][i][j],L),u),col(sub(L,D[0][i][j]),t))==Z
                assert plus(col(sub(V[1][i][j],M),u),col(sub(M,D[1][i][j]),t))==Z
            assert not local&seen;seen|=local
            sites=Counter(site(S,z)for z in local)
            for k,v in sites.items():xyz['hidden x'if k==-1 else 'hidden y'if k==-2 else 'visible other']+=v
            if not sites.keys()&{-1,-2} and witness is None:witness=(i,j,sorted(sites.items()))
        success=not (cnt[1]+cnt[2]+cnt[3]+cnt[4])
        H.append(success)
        assert countby[a,c]==2*len(seen)
        allpoints+=len(seen);allhidden+=xyz['hidden x']+xyz['hidden y']
        print('full-map choices',a,c,'kernel dims',sorted(cnt.items()),'shared directions',dict(sorted(xyz.items())),'off-axis witness',witness,'E of new shortening',success)
    assert sum(H)==1
    assert allpoints>=p*(q-4) and allhidden<=8*(p+1)
    print('forced full-map directional overlaps',allpoints,'lower',p*(q-4),'off-axis',allpoints-allhidden,'off-axis lower',p*(q-4)-8*(p+1),'duplicate count',dup)
def cross_anchor_identity(S,C,D,V):
    # The original genuine models are field-linear. Use all anchors here,
    # scalar arithmetic to re-count the off-axis incidence independently.
    # This is not a new search; n=24/48 given columns.
    assert all(x in Kmat for x in S)
    fs=lambda a:a[:2]
    SX=list(map(fs,S));CF=[list(map(fs,c))for c in C[:2]]
    U=[[[None if x is None else fs(x)for x in row]for row in d]for d in D[:2]]
    H=[[[None if x is None else fs(x)for x in row]for row in d]for d in V[:2]]
    n=len(S);J=range(n);E=list(combinations(J,2))
    R=[[set(F)-{U[r][o][j]for j in J if j!=o}for o in J]for r in range(2)]
    assert all(len(v)==2 for row in R for v in row)
    # First count by reference anchor o, choices L_r,L_s and real edge ij.
    axes=0;off=0;counts=[]
    for o in J:
        aa=vv=0
        for L,M in product(sorted(R[0][o]),sorted(R[1][o])):
            Ma=plus(CF[0][o],b.fm(L,SX[o]));Mb=plus(CF[1][o],b.fm(M,SX[o]))
            for i,j in E:
                if o in (i,j):continue
                ar=sub(H[0][i][j],Ma);br=sub(L,U[0][i][j])
                as_=sub(H[1][i][j],Mb);bs=sub(M,U[1][i][j])
                if b.fm(ar,bs)!=b.fm(as_,br):continue
                assert (ar,br)!=(Z,Z) and (as_,bs)!=(Z,Z)
                if (ar==as_==Z) or (br==bs==Z):
                    aa+=1
                else:
                    # base direction is a visible scalar slope; check label.
                    slope=b.fd(neg(ar),br)
                    assert slope in SX and SX.index(slope) not in (o,i,j)
                    vv+=1
        counts.append((aa,vv));axes+=aa;off+=vv
    # Second count by visible k. For field matrices, projective w only
    # rescales all values by a common bijection; scalar w=1 suffices.
    cells=[]
    for k in J:
        colors={};missing=[{},{}];occ=set()
        for i,j in E:
            if k in (i,j):continue
            u=tuple(sub(H[r][i][j],b.fm(U[r][i][j],SX[k]))for r in range(2))
            assert all(u[r]!=CF[r][k]for r in range(2))
            assert u not in occ
            occ.add(u);colors[i,j]=colors[j,i]=u
        t=0
        for o in J:
            if o==k:continue
            sets=[]
            for r in range(2):
                cv={colors[o,j][r]for j in J if j not in (k,o)}
                assert len(cv)==q-3
                mis=set(F)-cv-{CF[r][k]}
                assert len(mis)==2
                # Actual transported tangent values from star o.
                assert mis=={plus(CF[r][o],b.fm(l,sub(SX[o],SX[k])))for l in R[r][o]}
                sets.append(mis)
            t+=sum((a,c)in occ for a,c in product(*sets))
        cells.append(t)
    assert sum(cells)==off
    assert off*(p+1)>=n*(p*(q-4)-8*(p+1))
    print('all-anchor off-axis identity:',off*(p+1),'=',sum(cells)*(p+1),
          'axis directions',axes*(p+1),'k,w cells min/max',min(cells),max(cells),
          'uniform lower',n*(p*(q-4)-8*(p+1)))

def check_gauge(S,C):
    # Common right/left bases and independent family left changes with
    # translations. Transformed regular models need not look like scalar
    # matrices. Use genuine holes (moment reconstruction), not field membership.
    rng=random.Random(44+p)
    gl=[x for x in product(range(p),repeat=4)if det(x)]
    P,Q=rng.sample(gl,2)
    S1=[mm(mm(P,s),Q)for s in S]
    C1=[]
    for r,c in enumerate(C):
        R=rng.choice(gl);alpha=rng.choice(gl);beta=rng.choice(gl)
        C1.append([plus(plus(mm(mm(R,v),Q),mm(alpha,s)),beta)for s,v in zip(S1,c)])
    S2,C2,D,V=normalize(S1,C1)
    # Count matches of same actual q-2 spread at o even for nonscalar gauge.
    assert all(roots(D[r],0)=={O,I}for r in range(3))
    print('noncommuting gauge: all root pairs normalized')
    # Repeat only genuine mixed tests and overlap count.
    count_overlap(S2,C2,D,V)
def shorter_three_family():
    # Prior check.py's genuine extended RS(q+1,5), shortened at T=(0,1,infty).
    # All three families coexist and MR3 holds, but its local stars have THREE holes.
    S,C,_=b.rs_model();D,V=edge_data(S,C);n=len(S)
    rng=random.Random(301+p)
    for k in (1,2,3):
        for _ in range(120):
            L=tuple(rng.sample(range(n),k+2))
            for R in combinations(range(3),k):assert b.check_rank(D,R,L)
    rec=[]
    for axis,charts in [(0,D),(1,V)]:
        holes=[Kmat-{v for v in x[0]if v is not None}for x in charts]
        assert all(len(h)==3 for h in holes)
        for r,s in combinations(range(3),2):
            for L,M in product(sorted(holes[r]),sorted(holes[s])):
                h=share=large=0;fr=fs=False
                for w in W:
                    Er,Ar=match(charts[r],L,w);Es,As=match(charts[s],M,w)
                    h+=len(Ar&As);share+=len(Er&Es)
                    fr|=bool(Er);fs|=bool(Es)
                    cs=comps(Er^Es);large=max(large,cs[0][0]if cs else 0)
                if fr and fs and not share:
                    rec.append((h,large,axis,r,s,L,M))
    assert rec and max(rec)[0]>0
    print('genuine 3-family RS length q+1 (TH + MR3, THREE holes): zero-edge-overlap best',max(rec))

def mini_scan():
    # Derive exact combinatorial minimum for three vectors a,b in {0,1,2}².
    for d in product(range(3),repeat=3):
        opts=[[(a,b)for a,b in product(range(3),repeat=2)if a+b>=2-e]for e in d]
        l=min(sum(x[i]*y[i]for x,y in combinations(z,2)for i in range(2))for z in product(*opts))
        assert l>=4-2*sum(d)
    print('27 endpoint-count cases verified')

mini_scan()
for pp in (5,7):
    setfield(pp)
    print('p',p,'q',q)
    S,C=model();S1,C1,D,V=normalize(S,C)
    count_overlap(S1,C1,D,V)
    fullmap_overlap(S1,C1,D,V)
    cross_anchor_identity(S1,C1,D,V)
    check_gauge(S,C)
    shorter_three_family()
