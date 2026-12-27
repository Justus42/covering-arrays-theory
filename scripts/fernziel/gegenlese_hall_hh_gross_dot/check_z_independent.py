from collections import Counter
from fractions import Fraction
from itertools import product
class F:
    def __init__(self,h):
        self.h=h; self.q=q=3**h
        f={2:[1,0],3:[1,2,0],4:[2,1,0,0]}[h]
        ds=[[a//3**i%3 for i in range(h)] for a in range(q)]
        en=lambda x:sum((xi%3)*3**i for i,xi in enumerate(x))
        self.A=[[en([x+y for x,y in zip(a,b)]) for b in ds] for a in ds]
        self.N=[en([-x for x in a]) for a in ds]
        self.M=[]
        for a in ds:
            row=[]
            for b in ds:
                c=[0]*(2*h-1)
                for i,x in enumerate(a):
                    for j,y in enumerate(b): c[i+j]+=x*y
                for i in range(2*h-2,h-1,-1):
                    for j in range(h): c[i-h+j]-=c[i]*f[j]
                row.append(en(c[:h]))
            self.M.append(row)
        assert all(len(set(row))==q for row in self.M[1:])
        self.inv=[0]+[self.M[a].index(1) for a in range(1,q)]
        self.sq=sorted({self.M[a][a] for a in range(1,q)})
    def sub(self,a,b):return self.A[a][self.N[b]]
    def pw(self,a,n):
        b=1
        while n:
            if n&1:b=self.M[a][b]
            a=self.M[a][a];n//=2
        return b
    def tr(self,a):
        t=0
        for i in range(self.h):
            t=self.A[t][a];a=self.pw(a,3)
        assert t<3
        return t
def line(F,W,d):return Counter(F.sub(y,F.M[d][x]) for x,y in W)
def check(F,W,H):
    target=Counter({0:2,**{d:1 for d in range(1,F.q)}})
    return len(W)==F.q+1 and (0,0) not in W and all(line(F,W,d)==target for d in H)
def normals(F):
    q=F.q; A,N,M=F.A,F.N,F.M; sq=F.sq
    Wset=set()
    for x,y in product(range(q),repeat=2):
        if (x,y)==(0,0) or (x and M[y][F.inv[x]] in sq):continue
        for eps in range(1,q):
            W={(x,y),(N[x],N[y])}
            for d in sq:
                xd=M[eps][F.sub(M[y][F.inv[d]],x)]
                yd=M[d][xd]
                W.update({(xd,yd),(N[xd],N[yd])})
            if check(F,W,sq): Wset.add(tuple(sorted(W)))
    axis=sum(any(x==0 or y==0 for x,y in W) for W in Wset)
    print('normal forms',q,len(Wset),'axis',axis)
    for W in Wset:
        for i in range(F.h):assert check(F,{(F.pw(x,3**i),y) for x,y in W},sq)
def disk(F):
    M,A=F.M,F.A; q=F.q; allowed=set(F.sq)|{0}
    out=Counter()
    for a,b in product(range(q),repeat=2):
        U=set(range(q))
        for d in F.sq:
            z=A[M[a][M[d][d]]][M[b][d]]
            U&={F.sub(t,z) for t in allowed}
            if not U:break
        for c in U:
            kind='constant' if a==b==0 else 'linear_origin' if a==c==0 else 'square' if a and M[b][b]==M[a][c] else 'other'
            out[kind]+=1
    print('disk',q,sorted(out.items()))
def h3(F):
    q=F.q; M,A=F.M,F.A; hist=Counter()
    for c in F.sq:
        gamma=next(a for a in range(1,q) if M[a][a]==c)
        images={d:{F.sub(M[c][F.pw(x,3)],M[d][x]) for x in range(q)} for d in F.sq}
        for b in range(q):
            S=0
            for e in range(1,q):
                d=M[e][e]; tang=A[e][e]
                S+= F.sub(tang,b) in images[d]
            value=Fraction(3*(S+1),q); hist[value]+=1
            lam=F.N[F.pw(M[gamma][b],q//3)]
            cnt=sum(F.tr(A[M[gamma][M[u][u]]][M[lam][u]])==0 for u in range(q))
            assert Fraction(3*cnt,q)==value
    print('h3',q,sorted((str(k),v) for k,v in hist.items()))
def baer(F):
    H={F.pw(x,8) for x in range(1,F.q)}
    assert len(H)==10 and H<=set(F.sq)
    X={F.M[r][F.sub(1,e)] for r in [1,F.N[1]] for e in H-{1}}
    assert len(X)==18
    W={(F.M[r][F.inv[d]],r) for r in [1,F.N[1]] for d in H}|{(0,y) for y in range(1,F.q) if y not in X}
    assert check(F,W,H)
    print('Baer counterexample',F.q,'H',len(H),'W',len(W),'nonzero H subset squares',H<=set(F.sq))
    for c in H:
        V={(x,F.M[c][F.pw(x,9)]) for x in range(F.q)}
        images={d:{F.sub(y,F.M[d][x]) for x,y in V} for d in H}
        for b in range(F.q):
            S=sum(F.N[b] in images[d] for d in H)
            lhs=sum((x,F.sub(y,b)) in V for x,y in W)
            rhs=1+Fraction(1+9*S-len(H),F.q)
            assert lhs==rhs
    print('A on Baer counterexample',len(H)*F.q,'cosets passed')
for h in (2,3,4):
    Fq=F(h)
    if h<4: normals(Fq); h3(Fq)
    if h>=3: disk(Fq)
    if h==4: baer(Fq)

import math
def centers(F,p2):
    q=F.q; A,M,N=F.A,F.M,F.N
    forms=[(i,c) for i in range(F.h) for c in F.sq]
    rows=[0]*(q*len(forms)); touch=[[] for _ in range(q*q)]
    ident=lambda p:p[0]*q+p[1]
    for j,(i,c) in enumerate(forms):
        xp=[M[c][F.pw(x,3**i)] for x in range(q)]
        for x,y in product(range(q),repeat=2):
            b=F.sub(y,xp[x])
            idx=j*q+b; v=ident((x,y))
            rows[idx]|=1<<v;touch[v].append(idx)
    need=[1]*len(rows)
    for p in [(0,0),p2]:
        for idx in touch[ident(p)]:need[idx]+=1
    target=need.copy()
    alive=((1<<(q*q))-1)^(1<<ident((0,0)))^(1<<ident(p2))
    nodes=0
    def dfs(alive, need, chosen):
        nonlocal nodes
        nodes+=1
        while True:
            mn=math.inf; idx=None; forced=0
            for j,k in enumerate(need):
                if not k:continue
                bits=rows[j]&alive
                count=bits.bit_count()
                if count<k:return False
                if count==k:
                    forced=bits;break
                score=math.comb(count,k)
                if score<mn:mn=score;idx=j
            if forced:
                select=forced; alive^=forced; chosen|=forced
                while select:
                    b=select&-select;select^=b
                    for j in touch[b.bit_length()-1]:
                        need[j]-=1
                        if need[j]<0:return False
                        if not need[j]:alive&=~rows[j]
                continue
            if idx is None:
                assert chosen.bit_count()==q+2
                assert not chosen&(1<<ident((0,0))) and not chosen&(1<<ident(p2))
                assert all((chosen&r).bit_count()==k for r,k in zip(rows,target))
                return True
            break
        mask=rows[idx]&alive
        while mask:
            b=mask&-mask;mask^=b;alive^=b
            n=need.copy(); a=alive
            for j in touch[b.bit_length()-1]:
                n[j]-=1
                if not n[j]:a&=~rows[j]
            if dfs(a,n,chosen|b):return True
            if mask.bit_count()<need[idx]:break
        return False
    out=dfs(alive,need,0)
    print('centers',q,p2,out,nodes,flush=True)
    return out
for h in (2,3,4):
    Fq=F(h)
    ns=next(x for x in range(1,Fq.q) if x not in Fq.sq)
    results=[centers(Fq,p2) for p2 in [(1,0),(0,1),(1,1),(1,ns)]]
    assert results==([True,True,False,True] if h==2 else [False]*4)
