#!/usr/bin/env python3
"""Global all-triples moment counterfeit for the last extension at p=7."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from local import F,mm,ms,det
from itertools import combinations
from math import comb
from collections import Counter

def invert(A,K):
    n=len(A);B=[list(a)+[int(i==j) for j in range(n)] for i,a in enumerate(A)]
    for j in range(n):
        k=next(i for i in range(j,n) if B[i][j]);B[j],B[k]=B[k],B[j]
        v=K.inv[B[j][j]];B[j]=[K.mul[v][x] for x in B[j]]
        for k in range(n):
            if k!=j and B[k][j]:
                v=B[k][j];B[k]=[K.sub[a][K.mul[v][b]] for a,b in zip(B[k],B[j])]
    return [b[n:] for b in B]
def dot(a,b,K):
    s=0
    for x,y in zip(a,b):s=K.add[s][K.mul[x][y]]
    return s
def mom(values,p):
    return tuple(sum((x%p)**a*(x//p)**b for x in values)%p for a,b in ((1,0),(0,1),(2,0),(1,1),(0,2)))
def mom3(values,p):
    return tuple(sum((x%p)**a*(x//p)**b for x in values)%p for a,b in ((3,0),(2,1),(1,2),(0,3)))
def test(p):
    K=F(p);q=K.q;n=q+1
    V=[(1,t,K.pow(t,2),K.pow(t,3)) for t in range(q)]+[(0,0,0,1)]
    j0=q # impulse at infinity coordinate
    count=Counter()
    for S in combinations(range(n),3):
        others=[j for j in range(n) if j not in S]
        if j0 in S:
            # From the actual projective RS rank-4 base, normalize by any
            # fourth coordinate. First extension row is supported at j0.
            k=others[0]
            I=invert(list(zip(*(V[j] for j in (*S,k)))),K)
            k0=S.index(j0)
            vals=[]
            for j in others:
                den=dot(I[3],V[j],K)
                assert den
                vals.append(K.neg[K.mul[dot(I[k0],V[j],K)][K.inv[den]]])
            assert len(vals)==len(set(vals))==q-2
            holes=sorted(set(range(q))-set(vals))
            assert len(holes)==2 and holes[0]!=holes[1]
            assert mom(vals+holes,p)==(0,)*5
            assert mom3(vals+holes,p)==(0,)*4
            count["actual star"]=count["actual star"]+1
        else:
            # choose impulse coordinate itself as fourth coordinate
            # all residual matrices except impulse vanish
            vals=[0]*(q-3)+[1]
            roots=[x for x in range(p) if (x*x+3)%p==0]
            if not roots:
                count["moment obstruction"]+=1;continue
            u=pow(2,-1,p)
            h=[(-1+roots[0])*u%p,(-1-roots[0])*u%p]
            assert len(set(h))==2
            assert mom(vals+h,p)==(0,)*5
            assert mom3(vals+h,p)!=(0,)*4
            # Covector all-direction check for the same pair of hole matrices.
            # Actual l_i(w) = scalar times w.
            if count["global fake"]==0:
                for w in range(1,q):
                    vv=[K.mul[t][w] for t in vals+h]
                    assert mom(vv,p)==(0,)*5
                assert det(ms(K.mat(h[0]),K.mat(h[1]),p),p)
                print("fake holes",p,sorted(h),"degree3",mom3(vals+h,p))
            count["global fake"]+=1
    assert count["actual star"]==comb(n-1,2)
    if p==7:assert count["global fake"]==comb(n-1,3)
    print("all triples",p,n,sorted(count.items()))
    if p==7:print("false full-size moment line: MR3 not true; repeated residuals 46 zeros")
    # Reference weight enumerator and MacWilliams check for a hypothetical
    # scalar-extended rank-4 code of dimension 9 over k.
    N=p**9
    d={}
    for j in range(4,-1,-1):
        d[j]=comb(n,j)*(N//q**j-1)-sum(comb(i,j)*d[i] for i in d if i>j)
        assert d[j]>=0
    def C(a,b):return comb(a,b) if 0<=b<=a else 0
    A={n-i:v for i,v in d.items()};A[0]=1
    B=[]
    for r in range(n+1):
        y=sum(a*sum((-1)**s*C(w,s)*C(n-w,r-s)*(q-1)**(r-s) for s in range(r+1)) for w,a in A.items())
        assert y>=0 and y%N==0;B.append(y//N)
    assert B[1:5]==[0]*4
    print("half-lift weight moment feasible",p,"zero counts",sorted(d.items()),"dual weight5",B[5])

if __name__=="__main__":
    for p in (5,7):test(p)
