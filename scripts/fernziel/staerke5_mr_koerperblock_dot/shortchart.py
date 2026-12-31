#!/usr/bin/env python3
"""Actual shortened twisted models in the common G/CT/MR chart."""
import os,sys,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from local import F,mm,ms,mi,det,brank,matrix_blocks,stars
from itertools import product,combinations
from math import comb

def invert(A,p):
    n=len(A);B=[list(a)+[int(i==j) for j in range(n)] for i,a in enumerate(A)]
    for j in range(n):
        k=next(i for i in range(j,n) if B[i][j]%p);B[j],B[k]=B[k],B[j]
        v=pow(B[j][j]%p,-1,p);B[j]=[v*x%p for x in B[j]]
        for k in range(n):
            if k!=j and B[k][j]:
                v=B[k][j];B[k]=[(a-v*b)%p for a,b in zip(B[k],B[j])]
    return [b[n:] for b in B]
def matmul(A,B,p):
    return [[sum(x*y for x,y in zip(a,b))%p for b in zip(*B)] for a in A]
def block(A,r):return tuple(A[2*r+i][j] for i in range(2) for j in range(2))
def H(A):return [[1,0],[0,1],[A[0],A[1]],[A[2],A[3]]]+[[0,0]]*6
def axes(r):
    return [[int(i==2*r+j) for j in range(2)] for i in range(10)]
def concat(M):return [sum((a[i] for a in M),[]) for i in range(len(M[0]))]
def dual(K,t,k,eta):
    P=[]
    for x in (1,K.p):
        a=K.add[x][K.bar[K.mul[K.mul[eta][K.pow(t,k)]][x]]]
        v=[a]+[K.mul[K.pow(t,i)][x] for i in range(1,k)]
        P.append([y for a in v for y in (a%K.p,a//K.p)])
    return list(map(list,zip(*P)))
def hermite_point(K,t,k):
    p=K.p
    if t==-1:
        return [[int(i==2*k-2),int(i==2*k-1)] for i in range(2*k)]
    if t<p:
        return [[pow(t,i,p), (i*pow(t,i-1,p))%p if i else 0] for i in range(2*k)]
    return [[K.pow(t,i)%p,K.pow(t,i)//p] for i in range(2*k)]
def generate(p,kind):
    K=F(p);q=K.q
    A=[0]+[t for t in range(1,q) if pow(K.norm[t],(p-1)//2,p)==1]
    eta=next(t for t in range(1,q) if pow(K.norm[t],(p-1)//2,p)==p-1)
    if kind=="Hermite":
        A=[t for t in range(p,q) if t<K.bar[t]]+list(range(p))+[-1]
        T=A[:3]; U={j:hermite_point(K,j,5) for j in A}
    else:
        T=A[1:4]; U={j:dual(K,j,5,eta) for j in A}
    ordinary=[j for j in A if j not in T]
    P=invert(concat([U[j] for j in ordinary[:2]+T]),p)
    W={j:matmul(P,U[j],p) for j in ordinary}
    finite=[mm(block(W[j],1),mi(block(W[j],0),p),p) for j in ordinary if j!=ordinary[1]]
    hid=[]
    for M in product(range(p),repeat=4):
        if all(det(ms(M,B,p),p) for B in finite+hid):
            hid.append(M)
            if len(hid)==2:break
    assert len(hid)==2
    P2=invert(concat([H(M) for M in hid]+[axes(r) for r in range(2,5)]),p)
    data={j:matmul(P2,W[j],p) for j in ordinary}
    sig=[];cs=[[],[],[]]
    for j in ordinary:
        B=data[j];Q=mi(block(B,1),p)
        sig.append(ms((0,0,0,0),mm(block(B,0),Q,p),p))
        for r in range(3):cs[r].append(ms((0,0,0,0),mm(block(B,2+r),Q,p),p))
    assert all(det(a,p) for a in sig)
    assert all(det(ms(a,b,p),p) for a,b in combinations(sig,2))
    n=len(sig);d=stars(sig,cs,p)
    ct=0
    for i,j in combinations(range(1,n),2):
        tr=mm(ms(sig[j],sig[0],p),mi(ms(sig[i],sig[0],p),p),p)
        for r in range(3):
            assert mm(mi(ms(d[0,j][r],d[i,j][r],p),p),ms(d[0,i][r],d[i,j][r],p),p)==tr
            ct+=1
    counts=[]
    for k in (1,2,3):
        cnt=0
        for R in combinations(range(3),k):
            for ix in combinations(range(n),k+2):
                i,j0,*ls=ix
                M=[[ms(d[i,j][r],d[i,j0][r],p) for j in ls] for r in R]
                assert brank(matrix_blocks(M),p)==2*k
                cnt+=1
        assert cnt==comb(3,k)*comb(n,k+2)
        counts.append(cnt)
    print("actual short CT/MR",kind,p,"T",T,"visible",n,"hidden",hid,"CT",ct,"MR",counts)
    return dict(kind=kind,p=p,n=len(A),T=T,ordinary=ordinary,hidden=hid,sigma=sig,C=cs)
def main():
    data=[generate(p,k) for p in (5,7) for k in ("Twist","Hermite")]
    if len(sys.argv)>1:
        with open(sys.argv[1],"w") as f:json.dump(data,f,indent=2);f.write("\n")
if __name__=="__main__":main()
