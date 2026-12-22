from itertools import product,combinations
from collections import defaultdict,Counter
def code(p):
 z=next(i for i in range(2,p) if pow(i,5,p)==1)
 Q={i*i%p for i in range(1,p)}; N=set(range(1,p))-Q
 A=[pow(z,i,p) for i in range(5)];B=[pow(z,-i,p) for i in range(5)]
 C=[]
 for v in product(range(p),repeat=4):
    w=v+(-sum(v)%p,)
    a=sum(x*y for x,y in zip(A,w))%p;b=sum(x*y for x,y in zip(B,w))%p
    if (a,b)==(0,0) or (a in Q and b==0) or (a==0 and b in N):
        C.append(w)
 return C,A,B
def iscyc(L,p):
 inv=[0]*p
 for i,v in enumerate(L[0]):inv[v]=i
 G={tuple(r[inv[i]] for i in range(p)) for r in L}
 g=tuple(L[1][inv[i]] for i in range(p))
 P=set();h=tuple(range(p))
 for _ in range(p):P.add(h);h=tuple(g[i] for i in h)
 return G==P and len(P)==p and h==tuple(range(p))
def check(C,p):
 k=len(C[0]);assert len(C)==p**3
 assert all(len({tuple(w[i] for i in J) for w in C})==p**3 for J in combinations(range(k),3))
 n=cyc=0; byfix={}
 for f in range(k):
    groups=defaultdict(list)
    for w in C:groups[w[f]].append(w)
    cnt=0
    for J in combinations([i for i in range(k) if i!=f],3):
        a,b,c=J
        for arr in groups.values():
            L=[[None]*p for _ in range(p)]
            for w in arr:L[w[a]][w[b]]=w[c]
            assert all(len(set(r))==p for r in L)
            flag=iscyc(L,p);cyc+=flag;cnt+=flag;n+=1
    byfix[f]=cnt
 print(p,k,len(C),'cyclic',cyc,'of',n,'byfix',byfix)
for p in (11,31):
 C,A,B=code(p);check(C,p)
 if p==11:
    D=[w+(sum((a+b)*x for a,b,x in zip(A,B,w))%p,) for w in C]
    check(D,p)
