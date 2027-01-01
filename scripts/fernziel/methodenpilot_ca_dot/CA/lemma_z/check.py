from itertools import combinations, product
from collections import Counter, defaultdict
from fractions import Fraction

def fm(a,b,r):
    pol={4:7,8:11,16:19,32:37}[r]; z=0
    while b:
        if b&1:z^=a
        b>>=1; a<<=1
        if a&r:a^=pol
    return z

def oa(r,t):
    for x,y in product(range(r*t),repeat=2):
        a,u=divmod(x,t);b,v=divmod(y,t)
        yield x,y,(a^b)*t+(u+v)%t,(a^fm(2,b,r))*t+(u+2*v)%t

def gk(r):
    # construction from LEMMA_Z_RC_DOPPELLOCH_DOT.md §3,
    # independent generation in the present file.
    q=r*r; m=(q-r)//2
    S=list(oa(r,1))+[tuple(x+r for x in z) for z in oa(r,r-1)]
    for i,j in combinations(range(4),2):
        k,l=(a for a in range(4) if a not in (i,j))
        for s in range(r):
            t=s^1
            halves=[]
            for a in (i,j):
                cyc=[b for b in range(4) if b!=a]
                halves.append((s if cyc[(cyc.index(k)+1)%3]==l else t)%2)
            for u in range(m):
                row=[0]*4
                row[k]=s; row[l]=t
                row[i]=r+halves[0]*m+u;row[j]=r+halves[1]*m+u
                S.append(tuple(row))
    return q,S

def data(S,n,q,cover=True):
    assert len(set(S))==len(S)
    for i in range(n):
        assert len({z[:i]+z[i+1:] for z in S})==len(S)
    I=list(combinations(range(n),2)); R=len(S); groups={}; ds={}; key={}
    for pair in I:
        keys=[tuple(z[j] for j in range(n) if j not in pair) for z in S]
        d=defaultdict(list)
        for k,t in enumerate(keys):d[t].append(k)
        if cover:assert len(d)==q**(n-2)
        groups[pair]=d;key[pair]=keys;ds[pair]=[len(d[t]) for t in keys]
    return I,groups,ds,key

def union_rank(R,gs):
    parent=list(range(R));size=[1]*R;cc=R
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]];x=parent[x]
        return x
    for g in gs:
        for verts in g.values():
            if len(verts)<=1:continue
            u=find(verts[0])
            for w in verts[1:]:
                v=find(w)
                if v==u:continue
                if size[v]>size[u]:u,v=v,u
                parent[v]=u;size[u]+=size[v];cc-=1
    return R-cc

def trace2(A,B):
    return sum((n*Fraction((a-1)*(b-1),a*b) for (a,b),n in Counter(zip(A,B)).items()),Fraction())

def trace3(pairs,groups,ds,key):
    A,B,C=pairs
    diag=sum((n*Fraction((a-1)*(b-1)*(c-1),a*b*c) for (a,b,c),n in Counter(zip(ds[A],ds[B],ds[C])).items()),Fraction())
    cycles=Counter()
    # Enumerate ordered paths w ~_A v ~_B z closed by C.
    # First step from v by A, then w by B, then closure to v by C.
    for v in range(len(ds[A])):
        if ds[A][v]<=1 or ds[C][v]<=1:continue
        for w in groups[A][key[A][v]]:
            if w==v or ds[B][w]<=1:continue
            for z in groups[B][key[B][w]]:
                if z in (v,w) or key[C][z]!=key[C][v]:continue
                cycles[ds[A][v]*ds[B][w]*ds[C][z]]+=1
    return diag-sum((Fraction(cnt,d) for d,cnt in cycles.items()),Fraction()),sum(cycles.values())

def direct_trace3(S,labels,n):
    # independent dense rational multiplication on tiny inputs
    I,G,D,K=data(S,n,3,False);N=len(S)
    def matrix(A):
        return [[(1 if i==j else 0)-Fraction(K[A][i]==K[A][j],D[A][i]) for j in range(N)] for i in range(N)]
    A,B,C=map(matrix,labels)
    return sum((A[i][j]*B[j][k]*C[k][i] for i,j,k in product(range(N),repeat=3)),Fraction())

# Small independent controls: same first and second moments, different third.
for name,S in [('star',[(0,0,0),(1,1,0),(2,0,2),(0,2,1)]),
               ('triangle',[(0,0,0),(1,1,0),(1,0,1)])]:
    pairs,G,D,K=data(S,3,3,False)
    tr=[trace2(D[a],D[b]) for a,b in combinations(pairs,2)]
    v,cyc=trace3(pairs,G,D,K)
    assert v==direct_trace3(S,pairs,3)
    print(name,'ranks',[len(S)-len(G[i]) for i in pairs], 'pair traces',list(map(str,tr)), 'triple',str(v),'cycles',cyc)

# Complete GK four-cubes. Check every fixed pair covering independently.
for r in (4,8,16):
    q,S=gk(r);pairs,G,D,K=data(S,4,q);m=(q-r)//2;R=len(S);eps=R-q*q
    assert all(R-len(G[a])==eps for a in pairs)
    n_isol=sum(all(D[a][i]==1 for a in pairs) for i in range(R))
    n_sp_isol=sum(all(D[a][i]==1 for a in pairs) for i in range(r*r))
    assert n_sp_isol>=r*r-6*r
    crossings=isol_cross=0
    for v,z in enumerate(S[:r*r]):
        k,l=z[2],z[3]
        if l==k^1:continue
        # through actual array: in cube fixed l, the i,l fibers at
        # i=l^1 are heavy; do either have k as a projected value?
        left=[];right=[]
        for i in (0,1):
            a=tuple(j for j in range(4) if j not in (i,3))
            b=tuple(j for j in range(4) if j not in (i,2))
            left.append({S[w][2] for w in G[a][(l^1,l)]})
            right.append({S[w][3] for w in G[b][(k^1,k)]})
        if all(k not in L for L in left) and all(l not in L for L in right):
            crossings+=1
            isol_cross+=all(D[a][v]==1 for a in pairs)
    assert crossings>=r*r-5*r and isol_cross>=r*r-11*r
    total=union_rank(R,G.values())
    maxinter=max(2*eps-union_rank(R,[G[a],G[b]]) for a,b in combinations(pairs,2) if not set(a)&set(b))
    maxtrace=max(trace2(D[a],D[b]) for a,b in combinations(pairs,2))
    t3,cyc=trace3(((0,1),(0,2),(1,2)),G,D,K)
    print('GK','q',q,'N',R,'eps',eps,'union_rank',total,'kernel_relations',6*eps-total,
          'max_disjoint_intersection',maxinter,'max_pairtrace',str(maxtrace),'triple012',str(t3),
          'triangle_cycles',cyc,'isolated',n_isol,'special_isolated',n_sp_isol,'D',crossings,'D_isolated',isol_cross)

# True global geradeneinfache CA(n=q+2,t=q), parity over Z/q.
# Positive for all projections, intentionally not near critical size.
for q in (2,3):
    n=q+2;S=[z+((-sum(z))%q,) for z in product(range(q),repeat=n-1)]
    I,G,D,K=data(S,n,q);eps=len(S)-q**q
    total=union_rank(len(S),G.values())
    d0=next((a,b) for a,b in combinations(I,2) if not set(a)&set(b))
    t3,cyc=trace3(((0,1),(0,2),(1,2)),G,D,K)
    print('global parity','q',q,'N',len(S),'eps',eps,'union_rank',total,'kernel_relations',len(I)*eps-total,
          'disjoint_intersection',2*eps-union_rank(len(S),[G[d0[0]],G[d0[1]]]),'triangle_trace',str(t3),'triangle_cycles',cyc)
