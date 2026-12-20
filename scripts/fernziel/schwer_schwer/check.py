from collections import Counter
from itertools import combinations, product
from fractions import Fraction as F
from random import Random
from math import comb

def choose(n,k): return comb(n,k) if 0<=k<=n else 0
def geo(q,r):
    return 3*q*choose(q-r,3-r)+3*choose(q-r,4-r)

def subsets(q, k): return list(combinations(range(q), k))
def rest(x, J): return tuple(v for i,v in enumerate(x) if i not in J)
def check(q, S, b):
    old = range(q)
    P = subsets(q, 2)
    B = q**q
    mult = Counter(row[:q] for row in S)
    assert len(S) == len(set(S)) and len(mult) == B
    assert all(len({rest(r,J) for r in S}) == B
               for J in combinations(range(q+2),2))
    assert all(len({rest(r,(i,)) for r in S}) == len(S)
               for i in range(q+2))
    excess = {x:m-1 for x,m in mult.items() if m>1}
    d = sum(excess.values())
    lines = [{i:Counter((rest(x,(i,)), row[q+a])
                       for row in S for x in [row[:q]]) for i in old}
             for a in range(2)]
    planes = {J:Counter((rest(row[:q],J),row[q],row[q+1])
                         for row in S) for J in P}
    masses = {i:Counter() for i in old}
    for x,w in excess.items():
        for i in old: masses[i][rest(x,(i,))] += w
    for a in range(2):
        for i in old:
            for L in product(range(q),repeat=q-1):
                assert min(lines[a][i][L,u] for u in range(q))>=1
                assert sum(lines[a][i][L,u]-1 for u in range(q)) == masses[i][L]
    src = {J:{} for J in P}
    for J in P:
        for x,w in excess.items(): src[J].setdefault(rest(x,J),[]).append((x,w))
    def rho(a,i,z,u):
        L=rest(z,(i,))
        return F(lines[a][i][L,u]-1,masses[i][L])
    def distance(x,z): return sum(a!=b for a,b in zip(x,z))
    T=[F(0)]*5; W=[0,0]; mixed = F(0)
    # Anchor-row form of the exact transport. Geometric bound tested separately.
    for row in S:
        x,u,v=row[:q],row[q],row[q+1]
        H={J for J in P if planes[J][rest(x,J),u,v]-1>=b}
        for J,K in combinations(P,2):
            idx=int(not set(J)&set(K))
            W[idx]+=int(J in H and K in H)
            z0=src[J].get(rest(x,J),[])
            z1=src[K].get(rest(x,K),[])
            U=[(z,w*rho(0,J[0],z,u)) for z,w in z0]
            V=[(z,w*rho(1,K[0],z,v)) for z,w in z1]
            A=sum(w for _,w in U); C=sum(w for _,w in V)
            if J in H and K in H: assert A>=b and C>=b
            U=[(z,w) for z,w in U if w]
            V=[(z,w) for z,w in V if w]
            for z,w in U:
                for zz,ww in V: T[distance(z,zz)]+=w*ww
            mixed+=A*C
    assert sum(T)==mixed>=b*b*sum(W)
    D=[0]*5
    for z,w in excess.items():
        for zz,ww in excess.items():
            r=distance(z,zz)
            if r<=4: D[r]+=w*ww
    assert all(0<=a<=geo(q,r)*D[r] for r,a in enumerate(T))
    # Independent pair-of-orientations budget from 3- and 4-cubes.
    limits=[0,0]
    for J,K in combinations(P,2):
        U=tuple(sorted(set(J)|set(K)))
        idx=len(U)-3
        L=Counter()
        R=Counter()
        for P0,H0 in ((J,L),(K,R)):
            for (p,u,v),val in planes[P0].items():
                if val-1>=b:
                    other=[i for i in old if i not in P0]
                    key=(tuple(a for i,a in zip(other,p) if i not in U),u,v)
                    H0[key]+=1
        limits[idx]+=sum(n*R[t] for t,n in L.items())
    assert all(a<=c for a,c in zip(W,limits))
    print(q,len(S),d,b,W,limits, str(mixed/b**2))
    if b==2:
        print("D_r",D,"T_r",[str(x) for x in T])
    return W

def toy(q):
    # Generate a Latin square by exact backtracking with randomized order.
    # This is only test data for the identities, not an asymptotic construction.
    rnd=Random(302+q)
    square=[[None]*q for _ in range(q)]
    def fill(t):
        if t==q*q: return True
        i,j=divmod(t,q)
        opts=list(range(q));rnd.shuffle(opts)
        for a in opts:
            if a in square[i] or any(square[k][j]==a for k in range(i)): continue
            square[i][j]=a
            if fill(t+1): return True
            square[i][j]=None
        return False
    assert fill(0)
    S=[]
    for x in product(range(q),repeat=q+1):
        a=x[0]
        for z in x[1:]: a=square[a][z]
        S.append(x+(a,))
    masks=list(combinations(range(q+2),2))
    cnt=[Counter(rest(r,J) for r in S) for J in masks]
    rnd.shuffle(S)
    keep=[]
    for r in S:
        keys=[rest(r,J) for J in masks]
        if all(c[z]>1 for c,z in zip(cnt,keys)):
            for c,z in zip(cnt,keys): c[z]-=1
        else: keep.append(r)
    return keep

def geometric_check(q=4):
    # Exact multiplicities, using symbol symmetry: test one ordered pair
    # (z,z') per distance. The enumeration counts all possible centers.
    for r in range(q+1):
        z=(0,)*q; zz=(1,)*r+(0,)*(q-r)
        n=sum(rest(z,J)==rest(x,J) and rest(zz,K)==rest(x,K)
              for J,K in combinations(subsets(q,2),2)
              for x in product(range(q),repeat=q))
        assert n==geo(q,r)
        print("Geometrie",q,r,n)

if __name__=="__main__":
    print("q,N,d,b,W[angrenzend,getrennt],lokale Obergrenzen,Transport/b²")
    for q in (3,4):
        S=toy(q)
        for b in (1,2): check(q,S,b)
    geometric_check()
