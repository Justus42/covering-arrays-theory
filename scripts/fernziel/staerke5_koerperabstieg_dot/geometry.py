#!/usr/bin/env python3
from itertools import combinations, product
from collections import Counter
from math import comb

class FF:
    def __init__(self,p):
        self.p=p;self.q=p*p
        self.d=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1)
        q=self.q;d=self.d
        self.add=[[((a%p+b%p)%p)+p*((a//p+b//p)%p) for b in range(q)] for a in range(q)]
        self.neg=[(-a%p)%p+p*((- (a//p))%p) for a in range(q)] # first coefficient -a mod p
        self.sub=[[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
        self.mul=[[((a%p)*(b%p)+d*(a//p)*(b//p))%p+p*(((a%p)*(b//p)+(a//p)*(b%p))%p) for b in range(q)] for a in range(q)]
        self.inv=[0]+[next(b for b in range(1,q) if self.mul[a][b]==1) for a in range(1,q)]
        self.bar=[self.pow(a,p) for a in range(q)]
        self.norm=[self.mul[a][self.bar[a]] for a in range(q)]
        assert all(a<p for a in self.norm)
    def pow(self,a,k):
        r=1
        while k:
            if k&1:r=self.mul[r][a]
            a=self.mul[a][a];k//=2
        return r
    def sm(self,a,v):return tuple(self.mul[a][x] for x in v)
    def va(self,u,v):return tuple(self.add[a][b] for a,b in zip(u,v))
    def point(self,v):
        x=next(a for a in v if a)
        return self.sm(self.inv[x],v)
    def cross(self,u,v):
        a,b,c=u;x,y,z=v;M=self.mul;S=self.sub
        return S[M[b][z]][M[c][y]],S[M[c][x]][M[a][z]],S[M[a][y]][M[b][x]]
    def dot(self,u,v):
        a=0
        for x,y in zip(u,v):a=self.add[a][self.mul[x][y]]
        return a
    def points(self,n):
        return [tuple([0]*i+[1]+list(t)) for i in range(n) for t in product(range(self.q),repeat=n-i-1)]
    def line(self,u,v):
        return frozenset([self.point(v)]+[self.point(self.va(u,self.sm(a,v))) for a in range(self.q)])
    def baer(self,u,v):
        return frozenset([self.point(v)]+[self.point(self.va(u,self.sm(a,v))) for a in range(self.p)])
    def flat(self,u):
        return tuple(j for a in u for j in (a%self.p,a//self.p))
    def kl(self,z):return (self.flat(z),self.flat(self.sm(self.p,z)))

def rref(rows,p,n=None):
    rows=[list(r) for r in rows];n=(len(rows[0]) if rows else n);i=0;piv=[]
    for j in range(n):
        k=next((k for k in range(i,len(rows)) if rows[k][j]%p),None)
        if k is None:continue
        rows[k],rows[i]=rows[i],rows[k]
        inv=pow(rows[i][j]%p,-1,p)
        rows[i]=[(a*inv)%p for a in rows[i]]
        for k,r in enumerate(rows):
            if k==i or not r[j]%p:continue
            u=r[j]%p;rows[k]=[(a-u*b)%p for a,b in zip(r,rows[i])]
        piv.append(j);i+=1
        if i==len(rows):break
    return rows[:i],piv

def rank(rows,p):return len(rref(rows,p)[1])

def null(rows,p,n):
    R,P=rref(rows,p,n)
    out=[]
    for j in range(n):
        if j in P:continue
        w=[0]*n;w[j]=1
        for i,k in enumerate(P):w[k]=-R[i][j]%p
        out.append(tuple(w))
    return out

def end_dim(U,p):
    n=len(U[0][0]); eq=[]
    for B in U:
        for v in B:
            for w in null(B,p,n):
                eq.append(tuple(w[i]*v[j]%p for i in range(n) for j in range(n)))
    return n*n-rank(eq,p)

def all_independent(U,k,p):
    cnt=0
    for v in combinations(U,k):
        assert rank([w for u in v for w in u],p)==2*k
        cnt+=1
    return cnt

def Jv(v,p,d):return tuple(x for a,b in zip(v[::2],v[1::2]) for x in (d*b%p,a))
def defect(U,p,d):return rank(list(U)+[Jv(v,p,d) for v in U],p)-2

def direct_moments(F,B):
    P=F.points(3);B=set(B);counts={z:0 for z in P if z not in B}
    lines={}
    for x,y in combinations(sorted(B),2):
        l=F.point(F.cross(x,y));assert l not in lines
        pts=F.line(x,y);assert len(pts)==F.q+1 and pts&B=={x,y}
        lines[l]=pts
        for z in pts-B: counts[z]+=1
    b=len(B);q=F.q
    N=len(counts);S=sum(counts.values());T=sum(x*x for x in counts.values())
    assert (N,S,T)==(q*q+q+1-b,comb(b,2)*(q-1),comb(b,2)*(q-1)+6*comb(b,4))
    c=T//S
    f=sum(x==0 for x in counts.values())
    E=sum((x-c)*(x-c-1) for x in counts.values() if x)
    assert E==T-(2*c+1)*S+c*(c+1)*(N-f)
    # Independent check of line sums and (weighted) energy for all external lines.
    ext=[];rich=[]
    for l in P:
        if l in lines or any(F.dot(l,z)==0 for z in B):continue
        pts=[z for z in counts if F.dot(l,z)==0]
        assert len(pts)==q+1
        assert sum(counts[z] for z in pts)==comb(b,2)
        ext.append(l)
        if sum(counts[z]==0 for z in pts)>=F.p+1:rich.append(l)
    r=Counter(z for l in rich for z in counts if F.dot(l,z)==0)
    ee={z:max(x-c-1,0) for z,x in counts.items() if x}
    incidence=sum(r[z]*e for z,e in ee.items())
    # independent evaluation of the exact double-count of intersections
    pair_nonfree=sum(comb(r[z],2) for z in ee)
    assert pair_nonfree<=comb(len(rich),2)
    assert 2*incidence<=E+2*pair_nonfree
    D=comb(b,2)-(c+1)*(q-F.p)
    assert incidence>=len(rich)*max(D,0)
    print("moment",F.p,b,"N,S,T",N,S,T,"f",f,"E",E,"rich",len(rich))
    return {z for z,x in counts.items() if x==0}

def circles(F):
    p,q=F.p,F.q
    # PG(1,K) with infinity labelled q.
    ans=set()
    for c in range(q):
        for v in range(1,p):
            S=frozenset(F.add[c][x] for x in range(q) if F.norm[x]==v)
            assert len(S)==p+1;ans.add(S)
    dirs=[1]+[p+a for a in range(p)]
    for d in dirs:
        for c in range(q):
            S=frozenset([q]+[F.add[c][F.mul[d][x]] for x in range(p)])
            assert len(S)==p+1;ans.add(S)
    assert len(ans)==p*(q+1)
    inter=Counter(len(a&b) for a,b in combinations(sorted(ans,key=lambda s:tuple(sorted(s))),2))
    assert max(inter)==2
    print("Baer sublines",p,len(ans),"pair intersections",sorted(inter.items()))

def projection_probe(F):
    # Parallel supports X=0 and X=Z, common point O=(0,1,0).
    # B1,B2 are norm circles (neither contains O).
    for c1,c2,v1,v2 in ((0,1,1,1),(F.p,F.p+1,1,2),(2,F.p+2,2,3)):
        l1=(1,0,0);l2=(1,0,F.neg[1]);O=(0,1,0)
        U={F.point((0,F.add[c1][x],1)) for x in range(F.q) if F.norm[x]==v1}
        V={F.point((1,F.add[c2][x],1)) for x in range(F.q) if F.norm[x]==v2}
        assert len(U)==len(V)==F.p+1 and O not in U|V
        centline=F.point(F.cross((0,c1,1),(1,c2,1)))
        centers=[]
        for z in F.points(3):
            if F.dot(z,l1)==0 or F.dot(z,l2)==0:continue
            P={F.point(F.cross(F.cross(z,u),l2)) for u in U}
            if P==V:
                assert F.dot(centline,z)==0;centers.append(z)
        assert len(centers)==F.p+1
        print("perspective centers",F.p,c1,c2,v1,v2,len(centers))

def rank_probes(F):
    p,q=F.p,F.q
    # A true partial pseudo-arc with a paired foreign support, and a large K-block.
    # B is a conic subset t=a+b*w (1 <= b <= (p-1)/2); t+t' not in F_p.
    B=[F.point((t,F.mul[t][t],1)) for t in range(q) if 1<=t//p<=(p-1)//2]
    base=[F.kl(z) for z in B]
    u,v=(1,0,0),(0,1,0)
    U=(F.flat(u),F.flat(v))
    V=(F.flat(F.sm(p,u)),F.flat(F.sm(p,v)))
    assert F.baer(u,v)==F.baer(F.sm(p,u),F.sm(p,v))
    S=direct_moments(F,B)
    assert F.baer(u,v)<=S
    checks=all_independent(base+[U,V],3,p)
    assert all(defect(A,p,F.d)==0 for A in base)
    assert defect(U,p,F.d)==defect(V,p,F.d)==2
    d0=end_dim(base,p);d1=end_dim(base+[U,V],p)
    assert (d0,d1)==(2,1)
    print("actual partial pseudo-arc",p,"block",len(B),"foreign",2,"triples",checks,"endomorphism_dims",d0,d1,"free overlap",p+1)
    # Counterprobe: if the same support line contains a block point, a shared
    # free point would violate triple independence.  Choose a K point on the
    # line outside the Baer part.
    W=F.kl((1,p,0))
    assert F.point((1,p,0)) not in F.baer(u,v)
    assert rank(list(W)+list(U),p)==4 and rank(list(U)+list(V),p)==4
    assert rank(list(W)+list(U)+list(V),p)==4
    print("tangent support double counterprobe",p,"pair ranks 4,4; triple rank 4<6")
    # Full K-linear q-arc (positive control, not a strength-5 code).
    full=[F.kl((t,F.mul[t][t],1)) for t in range(q)]
    assert end_dim(full,p)==2
    print("full regular control",p,"size",q,"endomorphism_dim",2)

def five_chart(F):
    p,q=F.p,F.q
    # Five axes, diagonal, one extra graph. Construct all pair differences
    # nonsingular, including one semilinear block.
    normbad=next(a for a in range(2,p) if a!=1)
    a=next(x for x in range(1,q) if F.norm[x]==normbad)
    vals=[1]+[x for x in range(2,q) if F.norm[x]!=normbad][:3]
    assert len(set(vals))==4
    maps=[(x,False) for x in vals]+[(a,True)]
    def mapval(m,x):
        v,s=m
        return F.mul[v][F.bar[x] if s else x]
    A=[]
    for i in range(5):A.append(F.kl(tuple(int(i==j) for j in range(5))))
    A.append(F.kl((1,1,1,1,1)))
    A.append(tuple(F.flat(tuple(mapval(m,x) for m in maps)) for x in (1,p)))
    k=all_independent(A,5,p)
    good=[]
    for t in combinations(range(5),3):
        part=tuple(tuple(v[2*i+j] for i in t for j in (0,1)) for v in A[-1])
        d=defect(part,p,F.d)
        assert d==(2 if 4 in t else 0)
        if not d:good.append(t)
    assert len(good)==4 and defect(A[-1],p,F.d)==2
    print("five-chart actual rank probe",p,"five-tuples",k,"good quotient triples",len(good),"of 10")

if __name__ == '__main__':
    for p in (5,7):
        F=FF(p)
        # Independent moments on ordinary arcs at the limiting b.
        for b in ([15,16,18] if p==5 else [25,26,27,28]):
            B=[(t,F.mul[t][t],1) for t in range(b)]
            direct_moments(F,[F.point(z) for z in B])
        circles(F)
        projection_probe(F)
        rank_probes(F)
        five_chart(F)
    print("all direct geometric checks passed")
