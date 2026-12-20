from collections import Counter
from itertools import combinations, product
from math import comb

def C(n,k):
    return comb(n,k) if 0<=k<=n else 0
def drop(x,J): return tuple(a for i,a in enumerate(x) if i not in J)
def hd(x,y): return sum(a!=b for a,b in zip(x,y))
def sphere(x,q):
    yield x
    for i,a in enumerate(x):
        for v in range(q):
            if a!=v: yield x[:i]+(v,)+x[i+1:]
def distances(w,t=4):
    D=[0]*(t+1)
    for x,a in w.items():
        for y,b in w.items():
            r=hd(x,y)
            if r<=t: D[r]+=a*b
    return D

def full(q,S):
    assert all(len({drop(x,J) for x in S})==q**q
               for J in combinations(range(q+2),2))
    assert all(len({drop(x,(j,)) for x in S})==len(S)
               for j in range(q+2))

def check(q,S):
    full(q,S)
    B=q**q
    w0=Counter(x[:q] for x in S)
    assert len(w0)==B
    w={x:a-1 for x,a in w0.items() if a>1}
    d=len(S)-B
    D=distances(w)
    # Exact fourth-cube identity.
    U=0
    for J in combinations(range(q),4):
        F=Counter()
        for x,t in w.items(): F[drop(x,J)]+=t
        U+=sum(v*v for v in F.values())
    assert U==sum(C(q-r,4-r)*D[r] for r in range(5))
    # One-anchor mixed line sums (last anchor omitted in projection).
    also=0
    for i in range(q):
        E=Counter(drop(x,(i,q+1)) for x in S)
        b={t:n-1 for t,n in E.items()}
        assert len(b)==B and min(b.values())>=0 and sum(b.values())==d
        also+=sum(n*n for n in b.values())
    assert q*also>=q*D[0]+D[1]
    U2=C(q,2)*D[0]+(q-1)*D[1]+D[2]
    assert 2*U2<=q*(q-1)*(q*D[0]+D[1])
    # Exact radius-one bookkeeping of Nr. 302.
    cov=Counter(y for x in S for y in sphere(x,q))
    holes= q**(q+2)-len(cov)
    slack=2*sum(hd(x,y)==2 for x,y in combinations(S,2))
    slack-= (q-1)*B+(q*q+q-1)*d
    assert slack==holes+sum(C(k-1,2) for k in cov.values())
    return holes,D,cov

def toy_and_augmentation():
    q=4
    # A Latin square is only a graph colouring for this finite check.
    L=((0,1,2,3),(1,0,3,2),(2,3,1,0),(3,2,0,1))
    def colour(x):
        h=x[0]
        for a in x[1:]:h=L[h][a]
        return h
    p=(0,)*(q+2)
    S={x for x in product(range(q),repeat=q+2)
       if colour(x)==0 and hd(x,p)>1}
    # Thin to make the power sum diagnostics less symmetric, retaining covers.
    masks=list(combinations(range(q+2),2))
    G=[Counter(drop(x,J) for x in S) for J in masks]
    for x in sorted(S):
        keys=[drop(x,J) for J in masks]
        if all(g[k]>1 for g,k in zip(G,keys)):
            S.remove(x)
            for g,k in zip(G,keys):g[k]-=1
    H,D,cov=check(q,S)
    assert p not in cov
    slab=p[:3]
    Dsub=[x for x in product(range(q),repeat=q+2)
          if x[:3]==slab and x not in cov and colour(x)==colour(p)]
    H2,D2,_=check(q,S|set(Dsub))
    assert Dsub and D2[0]>=D[0]
    print("q,N,H,D before:",q,len(S),H,D)
    print("q,N,H,D after: ",q,len(S|set(Dsub)),H2,D2)

def K(q,m,r,ell):
    return sum((-1)**(r-j)*C(ell,j)*C(m-ell,r-j)*(q-1)**j
               for j in range(r+1))
def spectral_counts():
    for q in range(8,41):
        for m in (q//2,q-3,q):
            for r in (2,3,4):
                if m<r:continue
                vals=[K(q,m,r,ell) for ell in range(m+1)]
                assert vals[-1]==C(m,r)*(q-1)**r
                assert not any(v<0 for v in vals[20:])
                assert min(vals)>=-q**r*C(19+r,r)
    print("Krawtchouk checks: q=8..40, r=2..4")

if __name__=="__main__":
    toy_and_augmentation()
    spectral_counts()

