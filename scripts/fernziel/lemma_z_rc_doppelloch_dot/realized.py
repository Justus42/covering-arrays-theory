#!/usr/bin/env python3
from itertools import combinations
from collections import Counter,defaultdict

def gadget(q,t):
    n=t*t+2;assert q%2==0 and t<q//2 and t>=3
    m=q//2;A1=list(range(m));A0=list(range(m,q));B1=A1;B0=A0;K0=A1;K1=A0
    base=[(i,i)+(0,)*(n-2) for i in range(t)]
    S=set(base);cubes={}
    for k in range(2,n):
        r=(k-2)//t
        def full(a,b,z):return (a,b)+(0,)*(k-2)+(z,)+(0,)*(n-k-1)
        H0={full(a,b,1) for a,b in zip(A0,B0)}
        As=[r]+[x for x in A1 if x!=r]
        H1={full(a,r,z) for a,z in zip(As,K0)}
        H2={full(m,b,z) for b,z in zip(B1,K1)}
        X=set(base)|H0|H1|H2;assert len(X)==3*m+t-1
        for i in (0,1,k):assert len({x[i] for x in X})==q
        for i in (0,1,k):assert len({tuple(x[j] for j in (0,1,k) if j!=i) for x in X})==len(X)
        assert S&X==set(base)
        S.update(X);cubes[k]=X
    # actual full point set: classify all abk cubes at the base face directly
    charges=Counter()
    for k in range(2,n):
        X={x for x in S if all(x[j]==0 for j in range(2,n) if j!=k)}
        assert X==cubes[k]
        H={}
        for i in (0,1,k):
            c=Counter(x[i] for x in X);big=[u for u,v in c.items() if v>=m]
            assert len(big)==1 and c[big[0]]==m+1
            H[i]=[x for x in X if x[i]==big[0]]
        # unique heavy partner in base k=0
        hits=[(i,x) for i in (0,1) for x in H[i] if x[k]==0]
        assert len(hits)==1;fixed_i,z=hits[0];assert fixed_i==1
        charges[z]+=1
    assert set(charges.values())=={t}
    # actual line simplicity (same cube checked, different cubes differ in two nonzero leaves)
    for i in range(n):assert len({x[:i]+x[i+1:] for x in S})==len(S)
    J=sum(charges.values());diag=sum(x*x for x in charges.values());cross=sum(x*y for x,y in combinations(charges.values(),2))
    assert J*J==diag+2*cross
    print('realized high cross q',q,'n',n,'rows',len(S),'base multiplicity',len(base),'J',J,'diag',diag,'cross',cross)

if __name__=='__main__':
    gadget(16,3);gadget(32,5);gadget(64,7)
