from itertools import combinations
from check import F,rs,room
from starter import starter

def rank(A,p):
    A=[list(x) for x in A];k=0
    for j in range(len(A[0])):
        t=next((i for i in range(k,len(A)) if A[i][j]%p),None)
        if t is None:continue
        A[k],A[t]=A[t],A[k];z=pow(A[k][j]%p,-1,p)
        A[k]=[z*x%p for x in A[k]]
        for i in range(k+1,len(A)):
            z=A[i][j];A[i]=[(a-z*b)%p for a,b in zip(A[i],A[k])]
        k+=1
        if k==len(A):break
    return k

def mat(f,c,twist=False):
    a=c;b=f.mul(c,f.pow(f.p,f.p) if twist else f.p)
    return (a%f.p,b%f.p,a//f.p,b//f.p)
def det(M,p):return (M[0]*M[3]-M[1]*M[2])%p
def directions(p):return [(1,t) for t in range(p)]+[(0,1)]
def tables(p,M):
    tabs=[]
    for a,b in directions(p):
        r=[((a*x+b*z)%p,(a*y+b*w)%p) for x,y,z,w in M]
        assert len(set(r))==p*p
        tabs.append(r)
    return tabs

def blocks(p,r):
    return {frozenset(j for j,(x,y) in enumerate(r) if (a*x+b*y)%p==c) for a,b in directions(p) for c in range(p)}
def classes(p,r):
    return {frozenset(frozenset(j for j,(x,y) in enumerate(r) if (a*x+b*y)%p==c) for c in range(p)) for a,b in directions(p)}

def layout(p, M, kind):
    tabs=tables(p,M)
    allclasses=[classes(p,r) for r in tabs]
    allblocks=[blocks(p,r) for r in tabs]
    hist={};rankhist={}
    for i,j in combinations(range(p+1),2):
        c=len(allclasses[i]&allclasses[j]);hist[c]=hist.get(c,0)+1
        r=rank([x+y for x,y in zip(tabs[i],tabs[j])],p);rankhist[r]=rankhist.get(r,0)+1
        assert (r==2)==(allblocks[i]==allblocks[j])
        assert r in (2,4)
        assert c in (0,1,2,p+1)
    print('layout',p,kind,'span',rank(M,p),'common_classes',hist,'rankpairs',rankhist,flush=True)

def from_cells(p):
    f=F(p)
    A,B=rs(f,False)
    J=range(1,f.q);nb={e:set(e) for e in A}
    for j,k,l in combinations(J,3):
        e1,e2,e3=(j,k),(j,l),(k,l)
        t=f.div(f.sub(A[e2],A[e1]),f.sub(A[e3],A[e1]))
        if t<p and f.sub(B[e2],B[e1])==f.mul(t,f.sub(B[e3],B[e1])):
            for e in (e1,e2,e3):nb[e].update((j,k,l))
    C={frozenset(s|({0} if len(s)==p-1 else set())) for s in nb.values()}
    # In RS, original M_j=j (up to common gauge) so scalar plane layout.
    true=blocks(p,[(j%p,j//p) for j in range(f.q)])
    assert C==true
    print('cells_to_AG',p,len(C),'short',sum(len(s)==p-1 for s in set(map(frozenset,nb.values()))),'long',sum(len(s)==p for s in set(map(frozenset,nb.values()))))
for p in (3,5,7):
    f=F(p)
    for K in (set(),{1},{1,2} if p>=5 else {1}):
        M=[mat(f,c,f.pow(c,p+1) in K) for c in range(f.q)]
        assert all(det(tuple((x-y)%p for x,y in zip(A,B)),p) for A,B in combinations(M,2))
        layout(p,M,str(sorted(K)))
    from_cells(p)
for line in open('catalogue_sample.txt'):
    id,*tokens=line.split();assert len(tokens)==48
    M=[(0,0,0,0)]+[tuple(map(int,t)) for t in tokens]
    assert all(det(tuple((x-y)%7 for x,y in zip(A,B)),7) for A,B in combinations(M,2))
    layout(7,M,'Royle '+id)
