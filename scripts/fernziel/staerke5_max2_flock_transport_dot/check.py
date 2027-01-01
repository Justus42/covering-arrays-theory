from itertools import permutations, combinations, product
from collections import Counter
from math import comb

def madd(A,B,p): return tuple((a+b)%p for a,b in zip(A,B))
def msub(A,B,p): return tuple((a-b)%p for a,b in zip(A,B))
def det(A,p):
    a,b,c,d=A; return (a*d-b*c)%p
def inv(A,p):
    a,b,c,d=A; z=pow(det(A,p),-1,p)
    return (d*z%p,-b*z%p,-c*z%p,a*z%p)
def rank(rows,p):
    B=[list(r) for r in rows];r=0
    for j in range(len(B[0])):
        k=next((k for k in range(r,len(B)) if B[k][j]%p),None)
        if k is None:continue
        B[r],B[k]=B[k],B[r];q=pow(B[r][j]%p,-1,p)
        B[r]=[q*x%p for x in B[r]]
        for k in range(r+1,len(B)):
            q=B[k][j];B[k]=[(x-q*y)%p for x,y in zip(B[k],B[r])]
        r+=1
        if r==len(B):break
    return r
def flock(p):
    sq={t*t%p for t in range(p)}
    for perm in permutations(range(2,p)):
        pi=(0,1)+perm
        for s in range(1,p):
            def rec(c):
                a=len(c)
                if a==p:
                    yield pi,s,tuple(c);return
                for x in range(p):
                    if all(((x-c[b])**2+4*s*(a-b)*(pi[a]-pi[b]))%p not in sq for b in range(a)):
                        yield from rec(c+[x])
            yield from rec([0])
def period(S,p):
    assert (0,0,0,0) in S
    return {D for D in S if all(madd(A,D,p) in S for A in S)}
def klein(S,p):
    return rank([(1,m[0],m[1],m[2],m[3],det(m,p)) for m in S if any(m)],p)
def testflock(p):
    results=Counter(); samples={}
    for pi,s,c in flock(p):
        S={(a,b,(s*b+c[a])%p, pi[a]) for a in range(p) for b in range(p)}
        assert len(S)==p*p and all(det(msub(A,B,p),p) for A,B in combinations(S,2))
        T={inv(A,p) if any(A) else A for A in S}
        assert all(det(msub(A,B,p),p) for A,B in combinations(T,2))
        key=(rank(list(S),p),len(period(S,p)),len(period(T,p)),klein(S,p))
        results[key]+=1;samples.setdefault(key,(pi,s,c))
    expected={3:{(2,9,9,4):3},5:{(2,25,25,4):10,(4,5,1,6):20},7:{(2,49,49,4):21,(4,7,1,6):294}}
    assert dict(results)==expected[p]
    print('flock',p,sorted(results.items()),'samples',sorted(samples.items()))
class F:
    def __init__(self,p):
        self.p=p;self.q=p*p;self.d=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1)
        self.inv=[0]+[self.pow(x,self.q-2) for x in range(1,self.q)]
    def add(self,x,y):
        p=self.p;return (x%p+y%p)%p+p*((x//p+y//p)%p)
    def neg(self,x):
        p=self.p;return -x%p+p*(-(x//p)%p)
    def sub(self,x,y):return self.add(x,self.neg(y))
    def mul(self,x,y):
        p=self.p;a,b=x%p,x//p;c,d=y%p,y//p
        return (a*c+self.d*b*d)%p+p*((a*d+b*c)%p)
    def pow(self,x,n):
        r=1
        while n:
            if n&1:r=self.mul(r,x)
            x=self.mul(x,x);n//=2
        return r
    def div(self,x,y):
        assert y;return self.mul(x,self.inv[y])
    def sum(self,xs):
        v=0
        for x in xs:v=self.add(v,x)
        return v
def rankK(rows,f):
    B=[list(r) for r in rows];r=0
    for j in range(len(B[0])):
        k=next((k for k in range(r,len(B)) if B[k][j]),None)
        if k is None:continue
        B[r],B[k]=B[k],B[r];q=f.inv[B[r][j]]
        B[r]=[f.mul(q,x) for x in B[r]]
        for k in range(r+1,len(B)):
            q=B[k][j];B[k]=[f.sub(x,f.mul(q,y)) for x,y in zip(B[k],B[r])]
        r+=1
        if r==len(B):break
    return r
def partial7():
    p=7;f=F(p)
    pi=(0,1,2,3,4,6,5);offs=(0,1,5,2,3,5,5)
    S={(a,b,(b+offs[a])%p,pi[a]) for a in range(p) for b in range(p)}
    assert all(det(msub(A,B,p),p) for A,B in combinations(S,2))
    assert len(period(S,p))==7 and len(period({inv(A,p) if any(A) else A for A in S},p))==1
    X={t:f.pow(t,2) for t in range(p)}
    Y={t:f.add(f.pow(t,3),f.mul(p,f.add(f.pow(t,2),f.pow(t,4)))) for t in range(p)}
    U=[(1,0,0,0),(0,1,0,0)]+[(X[t],Y[t],1,t) for t in range(p)]
    count=0
    for S in combinations(U,4):
        assert rankK(S,f)==4
        count+=1
    A={(j,k):f.div(f.sub(X[j],X[k]),f.sub(j,k)) for j,k in combinations(range(p),2)}
    B={(j,k):f.div(f.sub(Y[j],Y[k]),f.sub(j,k)) for j,k in combinations(range(p),2)}
    T=0
    for j,k,l in combinations(range(p),3):
        q1=f.div(f.sub(B[j,k],B[j,l]),f.sub(A[j,k],A[j,l]))
        q2=f.div(f.sub(B[j,l],B[k,l]),f.sub(A[j,l],A[k,l]))
        assert q1==q2
        T+=1
    Q=[f.div(f.sub(B[0,1],B[0,l]),f.sub(A[0,1],A[0,l])) for l in range(2,p)]
    bad=0
    for a,b,c,d in combinations(Q,4):
        z=f.div(f.mul(f.sub(a,c),f.sub(b,d)), f.mul(f.sub(a,d),f.sub(b,c)))
        bad+=z>=p
    assert count==126 and T==35 and bad==comb(len(Q),4)
    print('partial Flock class','p',p,'direct4',count,'TC',T,'Q01',Q,'cross_ratio_not_Fp',bad,'of',comb(len(Q),4))
def transport(p):
    f=F(p);K=set(range(f.q));J=sorted(K-{0,1})
    tables=[{t:t for t in J},{t:f.sub(t,1) for t in J},{t:f.div(f.sub(t,1),t) for t in J}]
    dirs=[(1,s) for s in range(p)]+[(0,1)]
    def partitions(vals):
        classes=set()
        for u,v in dirs:
            blocks=[set() for _ in range(p)]
            for t,x in vals.items():
                a,b=x%p,x//p;blocks[(u*a+v*b)%p].add(t)
            classes.add(frozenset(frozenset(b) for b in blocks if b))
        return classes
    allC=[[partitions(vals),partitions({t:f.inv[v] for t,v in vals.items()})] for vals in tables]
    cnt=Counter()
    for marks in product(range(2),repeat=3):
        sizes=tuple(len(allC[i][marks[i]]&allC[j][marks[j]]) for i,j in combinations(range(3),2))
        assert set(sizes)<= {0,p+1}
        cnt[sum(v==p+1 for v in sizes)]+=1
    assert cnt==Counter({1:6,0:2})
    print('RS triple orientations',p,sorted(cnt.items()),'classes_per_affine',p+1)
def flex7():
    p=7;f=F(p)
    X=[0]+[f.div(t,f.sub(1,f.mul(p,t))) for t in range(1,p)]
    h=Counter();witness=None
    for perm in permutations(range(1,p)):
        s=[0]+list(perm)
        Y=[0]+[f.div(t,f.sub(1,f.mul(2*p,s[t]))) for t in range(1,p)]
        U=[(1,0,0,0),(0,1,0,0)]+[(X[t],Y[t],1,t) for t in range(p)]
        ok=all(rankK(C,f)==4 for C in combinations(U,4))
        lin=all(s[t]==s[1]*t%p for t in range(1,p))
        iv=all(s[t]==s[1]*pow(t,-1,p)%p for t in range(1,p))
        if ok:
            h['linear' if lin else 'inverse' if iv else 'other']+=1
            if witness is None and not (lin or iv):witness=(perm,Y)
    assert h==Counter({'linear':5,'inverse':5,'other':350})
    print('double hole centered local',p,sorted(h.items()),'other witness',witness,'X',X)
for p in (3,5,7):testflock(p)
partial7()
for p in (3,5,7):transport(p)
flex7()
