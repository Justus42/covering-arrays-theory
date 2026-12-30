#!/usr/bin/env python3
"""Exact cross-family transport tests. The negative slates are explicitly
relaxations, not codes of length q+2 or nonextendable q-point pseudo-arcs."""
from itertools import product, combinations
from collections import Counter
from functools import lru_cache
import random

def plus(a,b):return tuple((x+y)%p for x,y in zip(a,b))
def sub(a,b):return tuple((x-y)%p for x,y in zip(a,b))
def neg(a):return tuple(-x%p for x in a)
def scale(t,a):return tuple(t*x%p for x in a)
def det(a):return (a[0]*a[3]-a[1]*a[2])%p
def mm(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%p for i in range(2) for j in range(2))
def inv(a):return scale(pow(det(a),-1,p),(a[3],-a[1],-a[2],a[0]))
def col(a,w):return tuple(sum(a[2*i+k]*w[k] for k in range(2))%p for i in range(2))
def fm(x,y):return ((x[0]*y[0]+N*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
def fi(x):
    d=pow((x[0]*x[0]-N*x[1]*x[1])%p,-1,p)
    return (d*x[0]%p,-d*x[1]%p)
def fd(x,y):return fm(x,fi(y))
def field(x):return (x[0],x[1],N*x[1]%p,x[0])
def outer(v):return (v[0]*v[0]%p,v[0]*v[1]%p,v[1]*v[0]%p,v[1]*v[1]%p)
def vsum(V,d=4):return tuple(sum(v[i] for v in V)%p for i in range(d))

def rankmod(H):
    A=[list(v) for v in H];r=0
    for j in range(len(A[0])):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k];i=pow(A[r][j],-1,p)
        A[r]=[i*x%p for x in A[r]]
        for k in range(r+1,len(A)):
            c=A[k][j];A[k]=[(x-c*y)%p for x,y in zip(A[k],A[r])]
        r+=1
        if r==len(A):break
    return r

def blockrank(H):
    return rankmod([sum((list(x[(2*k):(2*k+2)])for x in row),[])for row in H for k in range(2)])

def missing_pair(A):
    return set(_missing_pair(p,tuple(sorted(A))))

@lru_cache(None)
def _missing_pair(_p,At):
    A=list(At)
    assert len(A)==p*p-2 and len(set(A))==len(A)
    assert all(det(sub(a,b)) for a,b in combinations(A,2))
    S=neg(vsum(A))
    def moment(w):
        return sub(scale(-2,vsum([outer(col(a,w))for a in A])),outer(col(S,w)))
    us=[(1,0),(0,1),(1,1)]
    T=[moment(w)for w in us]
    roots=[[x for x in F if outer(x)==t]for t in T[:2]]
    assert all(len(rr)==2 for rr in roots)
    H=set()
    for x,y in product(*roots):
        D=(x[0],y[0],x[1],y[1])
        if not det(D) or outer(plus(x,y))!=T[2]:continue
        M,L=scale(pow(2,-1,p),plus(S,D)),scale(pow(2,-1,p),sub(S,D))
        if all(det(sub(a,b))for a,b in combinations(A+[M,L],2)):H.add(tuple(sorted((M,L))))
    assert len(H)==1
    return next(iter(H))

def missing_set(A):
    # All positive controls are regular field charts. Negative near-complete
    # pair tables below are also regular. For the actual q-2 count, use the
    # exact moment reconstruction independently of set subtraction.
    assert len(A)==len(set(A)) and set(A)<=Kmat
    H=Kmat-set(A)
    if len(A)==p*p-2:assert H==missing_pair(list(A))
    return H

def edge_data(S,C):
    n=len(S);D=[];B=[]
    for c in C:
        d=[[None]*n for _ in range(n)];b=[[None]*n for _ in range(n)]
        for i,j in combinations(range(n),2):
            d[i][j]=d[j][i]=mm(sub(c[i],c[j]),inv(sub(S[j],S[i])))
            h=plus(c[i],mm(d[i][j],S[i]))
            assert h==plus(c[j],mm(d[i][j],S[j]))
            b[i][j]=b[j][i]=h
        D.append(d);B.append(b)
    return D,B

def exact_common_transport(S,C,D,B):
    n=len(S);count=0
    for s,charts in [(S,D),([inv(a)for a in S],B)]:
        for i,j in combinations(range(1,n),2):
            target=mm(sub(s[j],s[0]),inv(sub(s[i],s[0])))
            for d in charts:
                r=mm(inv(sub(d[0][j],d[i][j])),sub(d[0][i],d[i][j]))
                assert r==target;count+=1
        # exact (TH) on all edges to reconstruct from 0,1 is equivalent to above.
    return count

def check_rank(D,R,L):
    # k active families, k+2 visible columns; literal Fp block rank.
    i,j0,*right=L
    H=[[sub(D[r][i][j],D[r][i][j0])for j in right]for r in R]
    return blockrank(H)==2*len(R)

def check_pivots(S,C,D):
    # Change common visible anchor pair (i,k) to (i,j).
    # Read ratios via independently rebuilt residuals in the second chart.
    n=len(S);cnt=0
    i,k=0,1
    def residual(i,k,l,r):
        return sub(sub(C[r][l],C[r][i]),mm(mm(sub(C[r][k],C[r][i]),inv(sub(S[k],S[i]))),sub(S[l],S[i])))
    R=[[residual(i,k,l,r)for l in range(n)]for r in range(len(C))]
    for j in range(2,n):
        for l in range(2,n):
            if l==j:continue
            R2=[residual(i,j,l,r)for r in range(len(C))]
            E=mm(inv(sub(S[j],S[i])),sub(S[l],S[i]))
            for r in range(len(C)):
                assert R2[r]==sub(R[r][l],mm(R[r][j],E))
            for s in range(len(C)):
                z=mm(mm(R[s][j],E),inv(R2[s]))
                for r in range(len(C)):
                    if r==s:continue
                    a=mm(R[r][l],inv(R[s][l]));b=mm(R[r][j],inv(R[s][j]))
                    c=mm(R2[r],inv(R2[s]))
                    assert c==plus(a,mm(sub(a,b),z))
                    assert mm(inv(sub(a,b)),sub(c,a))==z
                    assert det(z) and det(plus(I,z))
                    cnt+=1
    return cnt

def extension(D,B,i0=0):
    DD=[missing_set([v for v in r if v is not None])for r in D]
    BB=[missing_set([v for v in r if v is not None])for r in B]
    X=set.intersection(*DD);Y=set.intersection(*BB)
    return DD,BB,X,Y

def linearized(D):
    # All stars have q-2 finite matrices (actual deficiency 2).
    # Solve (diff S)w * (Lw)^t+(Lw)*(diff S)w^t
    # = outer(S_j w)-outer(S_0 w)-(M_j(w)-M_0(w)).
    n=len(D);A=[[x for x in row if x is not None]for row in D]
    S=[neg(vsum(row))for row in A]
    ws=[(1,0),(0,1),(1,1)]
    unit=[tuple(int(i==j) for i in range(4)) for j in range(4)]
    def sym(a,b):
        return tuple((a[i]*b[j]+b[i]*a[j])%p for i in range(2)for j in range(2))
    eq=[]
    for i in range(1,n):
        for w in ws:
            d=col(sub(S[i],S[0]),w)
            rhs=plus(sub(outer(col(S[i],w)),outer(col(S[0],w))),
                     sub(vsum([outer(col(a,w))for a in A[i]]),vsum([outer(col(a,w))for a in A[0]])))
            cols=[sym(d,col(u,w))for u in unit]
            for k in range(4):eq.append([c[k]for c in cols]+[rhs[k]])
    rk=rankmod([r[:4]for r in eq]);ra=rankmod(eq)
    if rk!=ra:return ('inconsistent',rk,ra,set())
    # Reduced here by exact four-coordinate evaluation; tiny (625 or 2401);
    # stop if first failed equation; compare with direct actual holes.
    # Usually the rank is 4, obtain the unique L by row elimination instead.
    H=[r[:]for r in eq];pivot=[];r=0
    for j in range(4):
        k=next((k for k in range(r,len(H)) if H[k][j]),None)
        if k is None:continue
        H[r],H[k]=H[k],H[r];z=pow(H[r][j],-1,p);H[r]=[z*x%p for x in H[r]]
        for k in range(len(H)):
            if k!=r and H[k][j]:
                z=H[k][j];H[k]=[(x-z*y)%p for x,y in zip(H[k],H[r])]
        pivot.append(j);r+=1
    free=[j for j in range(4)if j not in pivot];surv=set()
    for t in product(range(p),repeat=len(free)):
        a=[0]*4
        for j,c in zip(free,t):a[j]=c
        for k,j in enumerate(pivot):a[j]=(H[k][4]-sum(H[k][u]*a[u]for u in free))%p
        L=tuple(a)
        # One original quadratic outer-product equation at base star (3 w).
        if all(plus(outer(col(L,w)),outer(col(sub(S[0],L),w)))==
               neg(vsum([outer(col(x,w))for x in A[0]]))for w in ws):
            surv.add(L)
    return ('consistent',rk,ra,surv)

def defect_amplification(D,L):
    # Deficiency 2. A full represented matrix makes an exact matching edge;
    # all other bad vertices have at least p-1 singular-difference neighbors
    # among vertices of the same (partial) type.
    n=len(D);holes=[missing_set([v for v in row if v is not None])for row in D]
    full={i for i in range(n)if L in D[i]}
    good={i for i in range(n)if L in holes[i]}
    partial=set(range(n))-full-good
    assert not full&good
    exact={tuple(sorted((i,j)))for i,j in combinations(range(n),2)if D[i][j]==L}
    assert sorted(x for e in exact for x in e)==sorted(full)
    E={(i,j)for i,j in combinations(range(n),2)if D[i][j]!=L and not det(sub(D[i][j],L))}
    assert all(i in partial and j in partial for i,j in E)
    if partial:
        deg=Counter(v for ij in E for v in ij)
        assert set(deg)==partial and min(deg.values())>=p-1 and len(partial)>=p
    return exact,partial,min((sum(i in e for e in E)for i in partial),default=0)

def projected_shared(chart0,chart1,L0,L1,w):
    n=len(chart0)
    return {(i,j)for i,j in combinations(range(n),2)
            if col(sub(chart0[i][j],L0),w)==(0,0) and col(sub(chart1[i][j],L1),w)==(0,0)}

def matching_relaxation():
    # A full-size symmetric edge coloring at each of three colors, each local
    # star a valid deficiency-2 spread. Six selected missing colors at common
    # vertex fail via disjoint matching sets, for every common covector.
    n=p*p-1
    rounds=[]
    for c in range(n-1):
        m=[tuple(sorted((n-1,c)))]+[tuple(sorted(((c+t)%(n-1),(c-t)%(n-1))))for t in range(1,n//2)]
        assert len({v for e in m for v in e})==n
        rounds.append(m)
    base=[[None]*n for _ in range(n)]
    for c,m in enumerate(rounds):
        for i,j in m:
            assert base[i][j] is None
            base[i][j]=base[j][i]=c
    A=list(map(field,F));charts=[];root=[]
    for r in range(3):
        colrs=(2*r,2*r+1)
        G=[row[:]for row in base]
        for c,h in zip(colrs,(n-1,n)):
            j=next(j for j in range(1,n)if G[0][j]==c)
            G[0][j]=G[j][0]=h
        D=[[None if c is None else A[c] for c in row]for row in G]
        h=[missing_set([v for v in row if v is not None])for row in D]
        assert h[0]=={A[x]for x in colrs}
        assert not set.intersection(*h)
        root.append(tuple(sorted(h[0])));charts.append(D)
    counts=[]
    for r in range(3):
        for L in root[r]:
            e,b,d=defect_amplification(charts[r],L)
            assert len(e)==n//2-1 and not b
            counts.append(len(e))
    for r,s in combinations(range(3),2):
        for L,M in product(root[r],root[s]):
            for w in [(1,x)for x in range(p)]+[(0,1)]:
                assert not projected_shared(charts[r],charts[s],L,M,w)
    # This is NOT a common denominator model: exhibit failure of (TH) or
    # unequal T across the three charts, not merely a lack of a full code.
    failures=[]
    for r,D in enumerate(charts):
        T=lambda i,j:mm(inv(sub(D[0][j],D[i][j])),sub(D[0][i],D[i][j]))
        w=next(((i,j)for i,j in combinations(range(2,n),2)if mm(T(i,j),T(1,i))!=T(1,j)),None)
        failures.append(w)
    assert any(v is not None for v in failures)
    print('full-size matching-only relaxation:',counts,'no shared projected defects, local TH failures',failures)

def defects_two_families(D,B):
    tests=[];common=[]
    for charts in (D,B):
        cand=[]
        for r in range(2):
            h=missing_set([v for v in charts[r][0]if v is not None])
            vals=[defect_amplification(charts[r],v)for v in sorted(h)]
            tests.extend((len(e),len(b),d)for e,b,d in vals)
            cand.append(vals)
        HH=[sorted(missing_set([v for v in charts[r][0]if v is not None]))for r in range(2)]
        for L,M in product(*HH):
            for w in [(1,x)for x in range(p)]+[(0,1)]:
                assert len(projected_shared(charts[0],charts[1],L,M,w))<=1
        for a,b in product(*cand):
            assert len(a[0]&b[0])<=1
            common.append(len(a[0]&b[0]))
    # Non-field test matrices, fixed small deterministic sample.
    R=[a for a in product(range(p),repeat=4)if a not in Kmat]
    rng=random.Random(222+p)
    samples0=rng.sample(R,8);samples1=rng.sample(R,8)
    stat=[defect_amplification(D[0],a)for a in samples0]
    assert all(len(b)>=p for e,b,d in stat)
    max_edges=0;max_comp=0;max_degree=0
    for L,M in zip(samples0,samples1):
        a,b,d=defect_amplification(D[0],L);x,y,z=defect_amplification(D[1],M)
        E=set()
        for w in [(1,x)for x in range(p)]+[(0,1)]:
            W=projected_shared(D[0],D[1],L,M,w);assert len(W)<=1;E|=W
        adj={}
        for i,j in E:
            adj.setdefault(i,set()).add(j);adj.setdefault(j,set()).add(i)
        deg=max(map(len,adj.values()),default=0);assert deg<=2
        seen=set();cs=[]
        for i in adj:
            if i in seen:continue
            u={i};st=[i]
            while st:
                for v in adj[st.pop()]:
                    if v not in u:u.add(v);st.append(v)
            seen|=u;cs.append(len(u))
        assert not cs or max(cs)<=3
        t=len(b&y)
        if t:assert t<=len(b)+len(y)-2*p+3
        max_edges=max(max_edges,len(E));max_comp=max(max_comp,max(cs,default=0));max_degree=max(max_degree,deg)
    print('candidate failure exact/partial/min-partial-degree',tests,'max shared exact edges',max(common))
    print('nonfield shift probes: min partial vertices',min(len(b)for e,b,d in stat),'min degree',min(d for e,b,d in stat))
    print('sampled common-defect graph max edges/component/degree',max_edges,max_comp,max_degree)

def two_family_positive():
    # q-1 visible parameters, two true families; add a duplicate-scaled third
    # which passes all separate and common holonomy checks, not mixed ranks.
    S=[field(x)for x in F if x!=Z]
    C=[[field(fm(x,x))for x in F if x!=Z],
       [field(fi(x))for x in F if x!=Z],
       [scale(2,field(fm(x,x)))for x in F if x!=Z]]
    D,B=edge_data(S,C)
    n=len(S);count=exact_common_transport(S,C,D,B)
    for r in range(3):
        DD,BB,X,Y=extension(D[r],B[r])
        L1=linearized(D[r]);L2=linearized(B[r])
        assert L1[3]==X and L2[3]==Y
        assert (len(X),len(Y))==((1,0)if r==1 else (0,1))
        print('two-family plus duplicate: family',r,'x/y common',len(X),len(Y),'linearized',L1[:3],L2[:3])
    # Explicit all field-side pair differences have nonzero DD by Vandermonde;
    # audit a deterministic small subset of 4-column rank choices literally.
    A=list(combinations(range(n),4));rng=random.Random(p)
    for L in rng.sample(A,min(1000,len(A))):
        assert check_rank(D,(0,1),L)
        assert not check_rank(D,(0,2),L)
    piv=check_pivots(S,C[:2],D[:2])
    print('common holonomy comparisons',count,'two genuine-family pivot identities',piv,'duplicate mixed failure on all 1000 sampled quadruples')
    defects_two_families(D[:2],B[:2])

def rs_model(remove=None):
    # 5-dimensional extended RS over F_(p^2), T=(0,1,infty);
    # f(s)=s(s-1)(-y+xs)+t0(1-s)+t1 s+tinf(s^4-s).
    V=[x for x in F if x not in (Z,J0,remove)]
    S=[field(x)for x in V]
    C=[[field(neg(fi(x)))for x in V],
       [field(fi(sub(x,J0)))for x in V],
       [field(plus(plus(fm(x,x),x),J0))for x in V]]
    return S,C,V

def full_rank_controls():
    S,C,V=rs_model();n=len(S);D,B=edge_data(S,C)
    ct=exact_common_transport(S,C,D,B);pv=check_pivots(S,C,D)
    rng=random.Random(44+p)
    H=Counter()
    for k in (1,2,3):
        Rlist=list(combinations(range(3),k))
        for _ in range(500):
            L=tuple(rng.sample(range(n),k+2))
            for R in Rlist:assert check_rank(D,R,L);H[k]+=1
    print('RS q+1 three-family control: common transport',ct,'pivot identities',pv,'mixed literal ranks',sorted(H.items()))
    # Shorten by deleting one extra visible point, then counterfeit a pair
    # of the FOUR available holes. Tests all local mixed minors on witness set.
    S,C,V=rs_model((2,0));D,B=edge_data(S,C);all_vertices={0}
    bad=[]
    for r in range(3):
        Dx,By,X,Y=extension(D[r],B[r])
        assert len(Dx[0])==4 and len(By[0])==4
        # Choose exactly two of four unused D_0 holes, excluding every
        # genuine global common candidate on EITHER hidden axis.
        banned=X|{mm(sub(y,C[r][0]),inv(S[0]))for y in Y}
        fake=sorted(Dx[0]-banned)[:2]
        assert len(fake)==2;fakeY=[plus(C[r][0],mm(v,S[0])) for v in fake]
        assert set(fakeY)<=By[0] and set(fake).isdisjoint(X) and set(fakeY).isdisjoint(Y)
        assert all(det(sub(a,b))for a,b in combinations([v for v in D[r][0]if v is not None]+fake,2))
        failure=[]
        for W,chart in [(fake,D[r]),(fakeY,B[r])]:
            for a in W:
                # A noncandidate conflicts with one actual visible matrix.
                i,j=next((i,j)for i,j in combinations(range(len(S)),2)if a==chart[i][j])
                all_vertices.update([i,j]);failure.append((i,j))
        bad.append((r,len(X),len(Y),failure))
    # Strong check: every mixed minor on the finite witness subconfiguration.
    H2=Counter()
    for k in (1,2,3):
        for L in combinations(sorted(all_vertices),k+2):
            for R in combinations(range(3),k):
                assert check_rank(D,R,L);H2[k]+=1
    print('RS q shorter fake two-hole slates:',bad)
    print('  all mixed minors on witnesses:',len(all_vertices),'vertices',sorted(H2.items()))
    print('  scope: fictitious pairs from four holes, not true deficiency 2')

def old_graph_holonomy():
    # Genuine q-point Fastebene, inverse-conic model of Nachtrag 379.
    T=[x for x in F if x not in (Z,J0)]
    n=len(T)
    P=[(field(x),field(fi(x)))for x in T]
    QQ=[[None if i==j else field(fm(x,y))for j,y in enumerate(T)]for i,x in enumerate(T)]
    holes=[missing_pair([Zmat]+[v for v in q if v is not None])for q in QQ]
    for i,x in enumerate(T):assert holes[i]=={field(x),field(fm(x,x))}
    # Check Baum + unicyclic for every w.
    comps=None
    for w in [(1,x)for x in range(p)]+[(0,1)]:
        V={v for v in F if v!=Z};parent={v:v for v in V}
        def f(v):
            while parent[v]!=v:v=parent[v]
            return v
        E=[tuple(sorted(col(a,w)for a in M))for M in holes]
        for a,b in E:parent[f(a)]=f(b)
        nn=Counter(f(v)for v in V);ee=Counter(f(a)for a,b in E)
        d=sorted((nn[k],ee[k])for k in nn);assert sum(e==v-1 for v,e in d)==1 and all(e in (v-1,v)for v,e in d)
        assert comps is None or comps==d;comps=d
    # Symbolically reconstruct a candidate given the two base edges.
    # Choose indices 0,1 neither the modified (-1) vertex.
    u=T.index(neg(J0));assert u not in (0,1)
    good=[field(x)for x in T];bad=good[:];bad[u]=I
    ans=[]
    for H in (good,bad):
        assert all(v in M for v,M in zip(H,holes))
        assert all(det(sub(a,b))for a,b in combinations(H,2))
        # Inverse of previous transport; recover A*,B* from anchor rows 0,1.
        # A_j-A_0 = -Q_0j(B_j-B_0); preserve old unnormalized gauges.
        a0,b0=P[0];a1,b1=P[1]
        Bs=plus(b0,mm(mm(inv(sub(H[0],H[1])),sub(QQ[0][1],H[1])),sub(b1,b0)))
        As=sub(a0,mm(H[0],sub(Bs,b0)))
        valid=all(plus(sub(As,a),mm(h,sub(Bs,b)))==Zmat for h,(a,b) in zip(H,P))
        ans.append(valid)
    assert ans==[True,False]
    print('genuine previous Lochgraph:',comps,'two globally injective hole selections; extended TH',ans)

def near_transversal():
    # Construct explicit maximal cyclic partial transversal n-2.
    # This corresponds to three base-row ratios Q_ab, Q_bc, Q_ac.
    n=p*p-1;m=n//2
    P=[(i,i if i<m else i+1)for i in range(n-1)][:-1]
    rng=random.Random(23*n)
    for k in range(5000):
        A=set(range(n))-{x for x,y in P};B=set(range(n))-{y for x,y in P};C=set(range(n))-{(x+y)%n for x,y in P}
        if not any((x+y)%n in C for x in A for y in B):break
        i=rng.randrange(n-2);x,y=P[i];aa=list(A|{x});bb=list(B|{y});cc=C|{(x+y)%n}
        opts=[(u,v)for u in aa for v in bb if (u+v)%n in cc];P[i]=rng.choice(opts)
    else:raise AssertionError
    # Primitive field element; exponent table exact.
    for g in F[1:]:
        powers=[J0]
        for j in range(n-1):powers.append(fm(powers[-1],g))
        if len(set(powers))==n:break
    else:raise AssertionError
    assert fm(powers[-1],g)==J0
    R=[[field(powers[(a+b)%n]),field(powers[b]),I]for a,b in P]
    holes={}
    for i,j in combinations(range(3),2):
        Q=[mm(t[i],inv(t[j]))for t in R]
        assert len(set(Q))==n-2 and all(det(sub(a,b))for a,b in combinations(Q,2))
        # add 0 -> q-2 finite; two missing matrices.
        M=missing_pair([Zmat]+Q);holes[i,j]=M
        assert not M&set(Q)
        assert len(M)==2
    assert not any(mm(a,b)in holes[0,2]for a,b in product(holes[0,1],holes[1,2]))
    # Wilson determinant product identity across the three pairs, still true
    ds={k:det(tuple(sorted(v)[0]))*det(tuple(sorted(v)[1]))%p for k,v in holes.items()}
    assert ds[0,1]*ds[1,2]%p==ds[0,2]
    # No hidden triangle even at individual nonzero covectors, because field
    # multipliers have invertible differences unless equal.
    for w in [(1,x)for x in range(p)]+[(0,1)]:
        assert all(col(mm(a,b),w)!=col(c,w)for a,b,c in product(holes[0,1],holes[1,2],holes[0,2]))
    # All G triples need full rank; count exact failures at order q.
    bad=[]
    for t in combinations(range(len(R)),3):
        H=[[R[j][r]for j in t]for r in range(3)]
        if blockrank(H)!=6:bad.append(t)
    assert bad
    print('pair/H-only negative control: cyclic partial transversal',k,'holes',sorted(A),sorted(B),sorted(C),'G failures',len(bad),'/',len(list(combinations(range(len(R)),3))),'first',bad[0])

for pp in (5,7):
    p=pp;N=next(x for x in range(2,p)if pow(x,(p-1)//2,p)==p-1)
    F=list(product(range(p),repeat=2));Z=(0,0);J0=(1,0);Kmat={field(x)for x in F};I=field(J0);Zmat=field(Z)
    print('p',p,'q',p*p,'nonsquare',N)
    two_family_positive()
    full_rank_controls()
    near_transversal()
    matching_relaxation()
    old_graph_holonomy()
