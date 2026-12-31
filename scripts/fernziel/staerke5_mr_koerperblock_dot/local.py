#!/usr/bin/env python3
"""Full-size single-reference MR countermodels; exact field & block arithmetic."""
from itertools import combinations
from math import comb
from collections import Counter

class F:
    def __init__(self,p):
        self.p=p;self.q=p*p;self.d=next(a for a in range(2,p) if pow(a,(p-1)//2,p)==p-1)
        q=self.q;d=self.d
        self.add=[[((a%p+b%p)%p)+p*((a//p+b//p)%p) for b in range(q)] for a in range(q)]
        self.neg=[(-a)%p+p*((-(a//p))%p) for a in range(q)]
        self.sub=[[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
        self.mul=[[((a%p)*(b%p)+d*(a//p)*(b//p))%p+p*(((a%p)*(b//p)+(a//p)*(b%p))%p) for b in range(q)] for a in range(q)]
        self.inv=[0]+[next(b for b in range(1,q) if self.mul[a][b]==1) for a in range(1,q)]
        self.bar=[self.pow(a,p) for a in range(q)]
        self.norm=[self.mul[a][self.bar[a]] for a in range(q)]
    def pow(self,a,n):
        r=1
        while n:
            if n&1:r=self.mul[r][a]
            a=self.mul[a][a];n>>=1
        return r
    def mat(self,a,b=0):
        """Column matrix of x -> a*x+b*x^p."""
        x=self.add[a][b]; y=self.add[self.mul[a][self.p]][self.mul[b][self.bar[self.p]]]
        return (x%self.p,y%self.p,x//self.p,y//self.p)

def mm(A,B,p):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)
def ms(A,B,p):return tuple((a-b)%p for a,b in zip(A,B))
def det(A,p):
    a,b,c,d=A;return (a*d-b*c)%p
def mi(A,p):
    a,b,c,d=A;u=pow(det(A,p),-1,p)
    return (d*u%p,-b*u%p,-c*u%p,a*u%p)
def brank(A,p):
    A=[list(a) for a in A];n=len(A);m=len(A[0]);r=0
    for j in range(m):
        k=next((k for k in range(r,n) if A[k][j]%p),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k];v=pow(A[r][j]%p,-1,p)
        A[r]=[a*v%p for a in A[r]]
        for k in range(r+1,n):
            v=A[k][j]%p
            if v:A[k]=[(a-v*b)%p for a,b in zip(A[k],A[r])]
        r+=1
        if r==n:break
    return r
def frank(A,K):
    A=[list(a) for a in A];n=len(A);m=len(A[0]);r=0
    for j in range(m):
        k=next((k for k in range(r,n) if A[k][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k];v=K.inv[A[r][j]];A[r]=[K.mul[v][a] for a in A[r]]
        for k in range(r+1,n):
            v=A[k][j]
            if v:A[k]=[K.sub[a][K.mul[v][b]] for a,b in zip(A[k],A[r])]
        r+=1
        if r==n:break
    return r
def matrix_blocks(B):
    return [[B[r][c][i*2+j] for c in range(len(B[0])) for j in range(2)] for r in range(len(B)) for i in range(2)]
def spread(K,kind):
    p=K.p
    out=[]
    for a in range(1,K.q):
        n=K.norm[a]
        switch=kind=="all_half" and pow(n,(p-1)//2,p)==p-1
        out.append(K.mat(0,a) if switch else K.mat(a))
    assert len(set(out))==K.q-1
    assert all(det(a,p) for a in out)
    assert all(det(ms(a,b,p),p) for a,b in combinations(out,2))
    return out

def stars(sig,cs,p):
    n=len(sig);d={}
    for i,j in combinations(range(n),2):
        Q=mi(ms(sig[j],sig[i],p),p)
        us=tuple(mm(ms(cs[r][i],cs[r][j],p),Q,p) for r in range(3))
        d[i,j]=d[j,i]=us
    return d

def probe_ref(p,kind):
    K=F(p);sig=spread(K,kind);n=len(sig)
    t=[a for a in range(K.q) if a not in (0,1)]
    f=[(a,K.inv[a],K.inv[K.sub[a][1]]) for a in t]
    cs=[[ (0,0,0,0) ]+[mm(K.mat(K.neg[f[j][r]]),ms(sig[j+1],sig[0],p),p) for j in range(len(t))] for r in range(3)]
    d=stars(sig,cs,p)
    for i in range(1,n):assert d[0,i]==tuple(K.mat(a) for a in f[i-1])
    # CT, independently verify all prescribed inverses and common transition.
    nc=0
    for i,j in combinations(range(1,n),2):
        T=mm(ms(sig[j],sig[0],p),mi(ms(sig[i],sig[0],p),p),p)
        for r in range(3):
            assert mm(mi(ms(d[0,j][r],d[i,j][r],p),p),ms(d[0,i][r],d[i,j][r],p),p)==T
            nc+=1
    print("CT all reference transports",p,kind,nc)
    # All selected subsets containing fixed i0. Field determinants and
    # direct block-rank samples use independent implementations.
    counts=[]
    for k in (1,2,3):
        count=0
        for R in combinations(range(3),k):
            for J in combinations(range(len(t)),k+1):
                M=[[K.sub[f[j][r]][f[J[0]][r]] for j in J[1:]] for r in R]
                assert frank(M,K)==k
                if count%173==0:
                    B=[[ms(d[0,j+1][r],d[0,J[0]+1][r],p) for j in J[1:]] for r in R]
                    assert brank(matrix_blocks(B),p)==2*k
                count+=1
        assert count==comb(3,k)*comb(n-1,k+1)
        counts.append(count)
    # Correct global k=1 test (one reference per chosen triple).
    failures=[0]*3
    for i,j,k in combinations(range(n),3):
        for r in range(3):
            if det(ms(d[i,j][r],d[i,k][r],p),p)==0:failures[r]+=1
    print("reference MR",p,kind,counts,"global MR1 fails",failures,"of",comb(n,3),"per color")
    assert sum(failures)>0
    # First explicit mixed failure avoiding the reference, if present.
    for k in (2,3):
        found=None
        for inds in combinations(range(1,n),k+2):
            i,j0,*ls=inds
            for R in combinations(range(3),k):
                B=[[ms(d[i,j][r],d[i,j0][r],p) for j in ls] for r in R]
                rx=brank(matrix_blocks(B),p)
                if rx<2*k:
                    found=(inds,R,rx);break
            if found:break
        assert found
        print("first avoiding reference MR%d failure"%k,found)

def regular_pair(p):
    K=F(p);sig=spread(K,"regular");n=len(sig)
    cs=[[K.mat(K.pow(t,2)) for t in range(1,K.q)],
        [K.mat(K.inv[t]) for t in range(1,K.q)],
        [K.mat(K.add[K.pow(t,2)][t]) for t in range(1,K.q)]]
    d=stars(sig,cs,p)
    for i,j,k in combinations(range(n),3):
        for r in range(3):assert det(ms(d[i,j][r],d[i,k][r],p),p)
    # 2 good pairs by Vandermonde, bad clone pair. Verify over K, then explicit samples.
    good=Counter();bad=Counter()
    for inds in combinations(range(n),4):
        i,j0,j1,j2=inds
        for r,s in combinations(range(3),2):
            B=[[ms(d[i,j][rr],d[i,j0][rr],p) for j in (j1,j2)] for rr in (r,s)]
            M=[[a[0]+p*a[2] for a in row] for row in B]
            ok=frank(M,K)==2
            if ok:good[r,s]+=1
            else:bad[r,s]+=1
            if (good[r,s]+bad[r,s])%997==1:assert (brank(matrix_blocks(B),p)==4)==ok
    assert good[0,1]==good[1,2]==comb(n,4)
    assert bad[0,2]==comb(n,4)
    print("regular MR1 all; MR2 passes",p,sorted(good.items()),"fails",sorted(bad.items()))
    # k3 always fails because U^c = U^a - I in every chart.
    assert all(d[i,j][2]==ms(d[i,j][0],K.mat(1),p) for i,j in combinations(range(n),2))
    print("regular MR3 always fails",comb(n,5),"five subsets")

if __name__=="__main__":
    for p in (5,7):
        probe_ref(p,"all_half")
        regular_pair(p)
