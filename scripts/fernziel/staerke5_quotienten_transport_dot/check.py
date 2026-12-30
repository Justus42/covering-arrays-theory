#!/usr/bin/env python3
"""Exact type-independent adjacent-cut coupling tests, p=5,7."""
from itertools import product, combinations
from collections import Counter
import random

def plus(a,b):return tuple((x+y)%p for x,y in zip(a,b))
def sub(a,b):return tuple((x-y)%p for x,y in zip(a,b))
def scale(t,a):return tuple(t*x%p for x in a)
def det(a):return (a[0]*a[3]-a[1]*a[2])%p
def mm(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%p for i in range(2) for j in range(2))
def inv(a):
    d=pow(det(a),-1,p)
    return scale(d,(a[3],-a[1],-a[2],a[0]))
def col(a,w):return tuple(sum(a[2*i+k]*w[k] for k in range(2))%p for i in range(2))
def row(v,a):return tuple(sum(v[k]*a[2*k+j] for k in range(2))%p for j in range(2))
def field(x):return (x[0],x[1],N*x[1]%p,x[0])
def norm(x):return (x[0]*x[0]-N*x[1]*x[1])%p
def finv(x):
    d=pow(norm(x),-1,p);return (d*x[0]%p,-d*x[1]%p)
def andre(x,sw):return mm(F,field(x)) if norm(x) in sw else field(x)
def spread(A):return len(A)==p*p and all(det(sub(a,b)) for a,b in combinations(A,2))
def dd(a,b,c):
    # Literal adjacent-chart 4x4 determinant via modular elimination.
    U,V=sub(b[0],a[0]),sub(c[0],a[0]);X,Y=sub(b[1],a[1]),sub(c[1],a[1])
    D=[list(U[:2]+V[:2]),list(U[2:]+V[2:]),list(X[:2]+Y[:2]),list(X[2:]+Y[2:])]
    for i in range(4):
        k=next((k for k in range(i,4) if D[k][i]),None)
        if k is None:return False
        D[i],D[k]=D[k],D[i];f=pow(D[i][i],-1,p)
        for k in range(i+1,4):
            t=D[k][i]*f%p
            D[k]=[(a-t*b)%p for a,b in zip(D[k],D[i])]
    return True
def dd_schur(a,b,c):
    U,V=sub(b[0],a[0]),sub(c[0],a[0]);X,Y=sub(b[1],a[1]),sub(c[1],a[1])
    return bool(det(sub(mm(Y,inv(V)),mm(X,inv(U)))))
def canonical_direction(v):
    a=next(x for x in v if x);return scale(pow(a,-1,p),v)
def cap_bad(points):
    # for each centre count projective directions of other points.
    for i,a in enumerate(points):
        seen={}
        for j,b in enumerate(points):
            if i==j:continue
            if a==b:return i,j,j
            d=canonical_direction(sub(b,a))
            if d in seen:return i,seen[d],j
            seen[d]=j
    return None
def project(P,w):return [col(a,w)+col(b,w) for a,b in P]
def bad_dd(P):
    return next((t for t in combinations(range(len(P)),3) if not dd(*(P[i] for i in t))),None)
def lies_line(x,y,z):
    return ((y[0]-x[0])*(z[1]-x[1])-(y[1]-x[1])*(z[0]-x[0]))%p==0
def verify_spread_partial(A):
    return all(det(sub(a,b)) for a,b in combinations(A,2))
def line_records(P,w):
    H=Counter();sat=[]
    vals=[(col(a,w),col(b,w)) for a,b in P]
    lines=[(d,r) for d in range(p+1) for r in range(p)]
    def membership(x,d,r):return (x[1]-d*x[0])%p==r if d<p else x[0]==r
    for d,r in lines:
        X=[(x,y) for x,y in vals if membership(x,d,r)]
        if len(X)==p:
            assert cap_bad([x+y for x,y in X]) is None
            assert not all(lies_line(X[0][1],X[1][1],y) for x,y in X[2:])
        H['complete_input_line']+=len(X)==p
        for e,s in lines:
            S=[(x,y) for x,y in X if membership(y,e,s)]
            if S:H['aligned_max']=max(H['aligned_max'],len(S))
            if len(S)==p-1:
                u=lambda v,d:v[0] if d<p else v[1]
                xv={u(x,d) for x,y in S};yv={u(y,e) for x,y in S}
                c=next(iter(set(range(p))-xv));a=next(iter(set(range(p))-yv))
                const={(u(x,d)-c)*(u(y,e)-a)%p for x,y in S}
                assert len(const)==1 and 0 not in const
                H['p-1_hyperbola']+=1
                sat.append((d,r,e,s,c,a))
    return H,sat
def outer(v):return (v[0]*v[0]%p,v[0]*v[1]%p,v[1]*v[0]%p,v[1]*v[1]%p)
def vsum(V,d=4):
    return tuple(sum(v[i] for v in V)%p for i in range(d))
def missing(A):
    assert len(A)==p*p-2 and verify_spread_partial(A)
    S=scale(-1,vsum(A))
    def moment(w):
        return sub(scale(-2,vsum([outer(col(a,w)) for a in A])),outer(col(S,w)))
    us=[(1,0),(0,1),(1,1)]
    T=[moment(w) for w in us]
    roots=[[x for x in product(range(p),repeat=2) if outer(x)==t]for t in T[:2]]
    assert all(len(rr)==2 for rr in roots)
    H=set()
    for x,y in product(*roots):
        D=(x[0],y[0],x[1],y[1])
        if not det(D) or outer(plus(x,y))!=T[2]:continue
        X,Y=scale(pow(2,-1,p),plus(S,D)),scale(pow(2,-1,p),sub(S,D))
        if spread(A+[X,Y]):H.add(tuple(sorted((X,Y))))
    assert len(H)==1
    return next(iter(H))

def edge(a,b):
    return scale(-1,mm(sub(b[0],a[0]),inv(sub(b[1],a[1]))))
def reconstruct_stars(Q0,Q1):
    # Q0[0] and Q1[1] are None; two valid stars, base pair fixed.
    assert Q0[1]==Q1[0]
    A=[Z,scale(-1,Q0[1])];B=[Z,I]
    for j in range(2,len(Q0)):
        D=sub(Q0[j],Q1[j]);E=sub(Q0[1],Q1[j])
        if not det(D) or not det(E):return None
        b=mm(inv(D),E);B.append(b);A.append(scale(-1,mm(Q0[j],b)))
    return list(zip(A,B))
def holonomy(Q):
    P=reconstruct_stars(Q[0],Q[1])
    if P is None:return (None,(-1,-1))
    for i,j in combinations(range(len(P)),2):
        a,b=P[i];c,d=P[j]
        if plus(sub(c,a),mm(Q[i][j],sub(d,b)))!=Z:
            return P,(i,j)
    assert verify_spread_partial([a for a,b in P]) and verify_spread_partial([b for a,b in P])
    return P,None
def missing_graph(H,w):
    # H: one pair per vertex of K_(q-2), vertices of deficiency graph are
    # nonzero evaluations; parallel edges are counted.
    E=[tuple(sorted(col(a,w)for a in M))for M in H]
    V=list(product(range(p),repeat=2))[1:]
    degree=Counter(x for e in E for x in e)
    assert set(degree)==set(V) and all(v%2 for v in degree.values())
    assert sum(v==1 for v in degree.values())>=(p*p+1)//2
    P={v:v for v in V}
    def f(i):
        while P[i]!=i:i=P[i]
        return i
    for a,b in E:P[f(a)]=f(b)
    nv=Counter(f(v)for v in V);ne=Counter(f(a)for a,b in E)
    excess=sorted((nv[k],ne[k])for k in nv)
    return sum(v==1 for v in degree.values()),excess
def coloring_mutant(n):
    # A proper coloring of K_n with n+1 colors, made by deterministic
    # Kempe switching of two colors; find a nonpseudoforest loss graph.
    rng=random.Random(3)
    G=[[(-1 if i==j else (i+j)%n)for j in range(n)]for i in range(n)]
    colors=list(product(range(p),repeat=2))[1:]
    for k in range(1000):
        a,b=rng.sample(range(n+1),2);i=rng.randrange(n);S={i};st=[i]
        while st:
            u=st.pop()
            for v,c in enumerate(G[u]):
                if c in (a,b) and v not in S:st.append(v);S.add(v)
        for u in S:
            for v in S:
                if G[u][v] in (a,b):G[u][v]=b if G[u][v]==a else a
        Q=[[None if i==j else field(colors[c]) for j,c in enumerate(line)]for i,line in enumerate(G)]
        H=[tuple(field(colors[c])for c in sorted(set(range(n+1))-set(line)))for line in G]
        l,ex=missing_graph(H,(1,0))
        if any(e>v for v,e in ex):
            assert all(len(set(line))==n for line in G) and all(G[i][j]==G[j][i] for i,j in combinations(range(n),2))
            assert all(missing([Z]+[v for v in q if v is not None])==tuple(sorted(h))for q,h in zip(Q,H))
            P,wrong=holonomy(Q);assert wrong is not None
            assert all(any(e>v for v,e in missing_graph(H,w)[1])for w in [(1,x)for x in range(p)]+[(0,1)])
            print('locally valid symmetric charts; parity passes, Hall fails',k,'components',ex,'holonomy first failure',wrong)
            return
    raise AssertionError('no counterprobe')
def sample_two_stars(types,V,GL,rng):
    # Match two given chart stars by a random-order augmenting-path procedure.
    # This samples label transports without assuming an affine parameter map.
    def star(S):
        # nonzero finite spread minus TWO fixed holes; normalize a third to I
        X=[x for x in V if x!=(0,0)]
        a=X[0];holes=set(X[1:3])
        L=inv(andre(a,S));Q=[mm(L,andre(x,S))for x in X if x not in holes and x!=a]
        assert len(Q)==p*p-4 and all(det(sub(q,I)) for q in Q)
        return Q
    H=Counter()
    for S,T in product(types,repeat=2):
        A,B=star(S),star(T);n=len(A)
        for _ in range(3):
            edges=[]
            for a in A:
                e=[j for j,b in enumerate(B)if det(sub(a,b))];rng.shuffle(e);edges.append(e)
            P={}
            def aug(i,seen):
                for j in edges[i]:
                    if j in seen:continue
                    seen.add(j)
                    if j not in P or aug(P[j],seen):P[j]=i;return True
                return False
            if not all(aug(i,set())for i in range(n)):H['no matching']+=1;continue
            R={i:j for j,i in P.items()}
            Q0=[None,I]+A;Q1=[I,None]+[B[R[i]]for i in range(n)]
            assert all(det(sub(a,b))for a,b in zip(Q0[2:],Q1[2:]))
            D=reconstruct_stars(Q0,Q1);assert D is not None
            if not verify_spread_partial([x for x,y in D]) or not verify_spread_partial([y for x,y in D]):
                H['reconstructed anchor spread fails']+=1
                continue
            t=bad_dd(D)
            H['other chart DD fails' if t else 'survives']+=1
    print('two-star arbitrary matching sample',dict(sorted(H.items())))

def test_normalizer_spill(V):
    # Take A_u=B_u=F, common-field clique candidates (x,1/bar(x)).
    # Non-K normalizer edge exactly x F when norm(x) != 1.
    U=(F,F);D={};rejected=0
    for x in V:
        if x==(0,0):continue
        y=finv((x[0],-x[1]%p));a,b=field(x),field(y)
        if norm(x)==1:
            assert not det(sub(a,F)) and not det(sub(b,F));rejected+=1;continue
        assert det(sub(a,F)) and det(sub(b,F))
        assert edge(U,(a,b))==mm(a,F)
        D.setdefault(norm(x),[]).append((a,b))
    assert len(D)==p-2 and set(map(len,D.values()))=={p+1}
    bad=0
    for L in D.values():
        for T in combinations(L,3):
            assert not dd(*T);bad+=1
    # Construct one small legitimate local partial, no optimization.
    P=[]
    for z in [a for L in D.values() for a in L]:
        if all(dd(U,z,a)for a in P) and all(dd(z,a,b)for a,b in combinations(P,2)):
            P.append(z)
    assert len(P)<=2*(p-2) and all(dd(*T)for T in combinations(P+[U],3))
    print('normalizer spill: forbidden norm points',rejected,'same-norm bad triples',bad,'DD partial clique plus outsider',len(P),'+1; upper',2*(p-2))

def aligned_two_stars(V,rng):
    # Fixed common K and anchor Q01=I. Independent full Andre stars.
    K={field(x) for x in V}
    types=[{1,2},{1,3},{3,4}]
    low=p*p-2;H=Counter()
    for S,T in product(types,repeat=2):
        a=next(x for x in V if norm(x) and norm(x) not in S|T)
        X=[x for x in V if x!=(0,0) and x!=a][2:]
        Q0=[mm(inv(field(a)),andre(x,S)) for x in X]
        Q1=[mm(inv(field(a)),andre(x,T)) for x in X]
        for _ in range(4):
            E=[]
            for x in Q0:
                e=[j for j,y in enumerate(Q1)if det(sub(x,y))];rng.shuffle(e);E.append(e)
            R={}
            def aug(i,seen):
                for j in E[i]:
                    if j in seen:continue
                    seen.add(j)
                    if j not in R or aug(R[j],seen):R[j]=i;return True
                return False
            assert all(aug(i,set())for i in range(len(X)))
            Tmap={i:j for j,i in R.items()}
            a0=[None,I]+Q0;a1=[I,None]+[Q1[Tmap[i]]for i in range(len(X))]
            S0=[0,1]+[i for i in range(2,len(a0))if a0[i] in K and a1[i] in K]
            assert len(S0)>=p*p-2-4*(p+1);low=min(low,len(S0))
            P=reconstruct_stars(a0,a1);assert P is not None
            assert all(P[i][0] in K and P[i][1] in K for i in S0)
            for i,j in combinations(S0,2):
                if det(sub(P[i][1],P[j][1])):
                    assert edge(P[i],P[j]) in K
            if not verify_spread_partial([a for a,b in P]) or not verify_spread_partial([b for a,b in P]):
                H['anchor spread fails']+=1
            else:
                H['DD fails' if bad_dd(P) else 'survives']+=1
    print('aligned two-star sample',dict(sorted(H.items())),'min common field clique candidates',low)

def qchart(P,i,j):
    return scale(-1,mm(sub(P[j][0],P[i][0]),inv(sub(P[j][1],P[i][1]))))

def test(p0):
    global p,N,I,Z,F
    p=p0;N=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1)
    I=(1,0,0,1);Z=(0,)*4;F=(1,0,0,p-1)
    V=list(product(range(p),repeat=2));wlist=[(1,r)for r in range(p)]+[(0,1)]
    GL=[a for a in product(range(p),repeat=4) if det(a)]
    print('p',p,'N',N,'GL2',len(GL))
    # Enumerate four conjugacy classes, not the spreads.
    Rs=[I,(1,0,0,2),(1,1,0,1),field((0,1))]
    H=[]
    for R in Rs:
        orbit={mm(mm(a,R),inv(a)) for a in GL}
        if R in Rs[:3]:
            # Every member has a fixed eigenline for eigenvalue 1.
            C=Counter(next(w for w in wlist if col(a,w)==w) for a in orbit)
            assert all(not det(sub(a,b)) for a,b in combinations(orbit,2) if any(col(a,w)==w==col(b,w) for w in wlist))
            H.append((len(orbit),len(C)))
        else:
            assert len(orbit)==p*p-p and verify_spread_partial(sorted(orbit))
            # Independently enumerate the singular K-directions in M2(Fp).
            Rk={field(v) for v in V if v!=(0,0)}
            Msing={a for a in product(range(p),repeat=4) if a!=Z and not det(a)}
            count=0
            while Msing:
                a=min(Msing);S={mm(a,b) for b in Rk}
                assert len(S)==p*p-1 and S<=Msing
                Msing-=S;count+=1
            assert count==p+1
            H.append((len(orbit),count))
    print('conjugacy/line counts',H)
    test_normalizer_spill(V)
    # Construct every switched-norm spread at small p (not search).
    # At p=7 include all 64 choices, including all six named representatives.
    switches=[frozenset(i+1 for i in range(p-1) if m>>i&1)for m in range(1<<(p-1))]
    for S in switches:assert spread([andre(x,S)for x in V])
    print('canonical switched-norm spread constructions',len(switches))
    samples=0
    for S in switches:
        A=[andre(x,S)for x in V]
        for i,j in [(0,1),(2,5),(3,len(A)-1)]:
            assert missing([a for k,a in enumerate(A) if k not in (i,j)])==tuple(sorted((A[i],A[j])))
            samples+=1
    print('hidden-pair reconstruction on switched spreads',samples)
    gaps=Counter()
    for S in (frozenset(),frozenset({1,2}),frozenset({1,3}),frozenset({3,4}),frozenset({1,2,3}),frozenset({1,3,4}),frozenset(x for x in range(1,p) if pow(x,(p-1)//2,p)==p-1)):
        A=[andre(x,S) for x in V[2:]]
        for i,R in enumerate(Rs):
            B=[plus(mm(mm(F,a),R),(1,2,3,4%p)) for a in A]
            assert verify_spread_partial(B)
            P=list(zip(A,B));t=bad_dd(P);assert t is not None
            assert not dd_schur(*(P[j] for j in t))
            gaps[i]+=1
    print('affinely matched identical-spread pairs, rejected by literal DD',sorted(gaps.items()))
    # Affine parameter maps between six Andre families. One small deterministic
    # sample, each has fully checked spread and explicit shared-plane triple.
    types=[{1,2},{1,3},{3,4},{1,2,3},{1,3,4},{x for x in range(1,p)if pow(x,(p-1)//2,p)==p-1}]
    rng=random.Random(3012+p)
    cc=Counter()
    for S,T in product(types,repeat=2):
        for k in range(6):
            R=rng.choice(GL);d=rng.choice(V)
            P=[];bins={}
            for x in V[2:]:
                y=plus(row(x,R),d);a=andre(x,S);b=andre(y,T)
                bins.setdefault((norm(x) in S,norm(y) in T),[]).append((x,len(P)))
                P.append((a,b))
            assert verify_spread_partial([a for a,b in P]) and verify_spread_partial([b for a,b in P])
            t=None
            for L in bins.values():
                t0=cap_bad([x for x,j in L])
                if t0 is not None:
                    t=tuple(L[i][1] for i in t0);break
            if p==7:assert max(map(len,bins.values()))>=12 and t is not None
            if t:
                assert not dd(*(P[j] for j in t))
                assert all(cap_bad(project([P[j] for j in t],w)) is not None for w in wlist)
                cc['sheet_witness']+=1
            else:
                d0=bad_dd(P);cc['other_DD' if d0 else 'survives']+=1
    print('affine norm-parameter transports',dict(sorted(cc.items())))
    sample_two_stars(types,V,GL,rng)
    if p==7:aligned_two_stars(V,rng)
    # Positive local model: inverse graph, a shortened Desarguesian conic.
    a=(1,0)
    X=[x for x in V if x not in ((0,0),a)]
    P=[(field(x),field(finv(x))) for x in X]
    assert verify_spread_partial([x for x,y in P]) and verify_spread_partial([y for x,y in P])
    assert all(dd(*T) and dd_schur(*T) for T in combinations(P,3))
    assert all(cap_bad(project(P,w)) is None for w in wlist)
    H=Counter()
    for w in wlist:
        h,sat=line_records(P,w)
        assert h['complete_input_line']==p*p-p-1;H.update(h)
    print('inverse conic: points',len(P),'DD triples',len(list(combinations(P,3))),'covectors',len(wlist))
    print('line audit per covector: complete',p*p-p-1,'max aligned',H['aligned_max']//(p+1),'p-1 reciprocal total',H['p-1_hyperbola'])
    a0=list(missing([a for a,b in P]));b0=list(missing([b for a,b in P]))
    assert a0==[Z,I] and b0==[Z,I]
    Q=[[None if i==j else qchart(P,i,j)for j in range(len(P))]for i in range(len(P))]
    assert all(Q[i][j]==Q[j][i]for i,j in combinations(range(len(P)),2))
    P1,wrong=holonomy(Q);assert wrong is None
    # Normalization of the two reconstructed anchor charts is common right multiplication.
    a,b=P[0];u,v=P[1];R=inv(sub(v,b))
    assert P1==[(mm(sub(x,a),R),mm(sub(y,b),R))for x,y in P]
    M=[missing([Z]+[v for v in q if v is not None])for q in Q]
    graphs=[missing_graph(M,w)for w in wlist];assert all(all(e<=v for v,e in ex)for l,ex in graphs)
    print('exact two-star reconstruction, loss graph',graphs[0])
    coloring_mutant(len(P))
    h=[]
    for a,b in product(a0,b0):
        Q=P+[(a,b)]
        ca=all(cap_bad(project(Q,w)) is None for w in wlist)
        d=all(dd(P[i],P[j],(a,b)) for i,j in combinations(range(len(P)),2))
        pass_transport=all(qchart(Q,i,len(P)) in M[i] for i in range(len(P)))
        assert pass_transport==d
        h.append((a==I,b==I,ca,d,pass_transport))
        assert not d or ca
    assert sum(v[3] for v in h)==1 and h[-1][-1]
    print('hidden pair candidates (nonzero a,b,cap,DD,transport)',h)
    # Deliberate weakening: independent caps for each covector do not imply DD.
    P=[(Z,Z),(I,I),(Rs[-1],Rs[-1])]
    assert all(cap_bad(project(P,w)) is None for w in wlist) and not dd(*P)
    print('mutant cap-only accepts a DD-singular triple')
for p in (5,7):test(p)
