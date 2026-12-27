from itertools import combinations, product
from collections import Counter
from math import comb,isqrt,ceil
def norm(v,p):
    a=next((x for x in v if x%p),None)
    assert a is not None
    t=pow(a%p,-1,p)
    return tuple(x*t%p for x in v)
def cross(u,v,p):
    return tuple((u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3])%p for i in range(3))
def dot(u,v,p):return sum(a*b for a,b in zip(u,v))%p
def difference(u,v,p):return tuple((a-b)%p for a,b in zip(u,v))
def points(p):
    return [(1,a,b) for a in range(p) for b in range(p)]+[(0,1,a) for a in range(p)]+[(0,0,1)]
def line_points(l,p):
    k=next(i for i,a in enumerate(l) if a)
    i,j=[a for a in range(3) if a!=k]
    inv=pow(l[k],-1,p)
    for a,b in [(1,t) for t in range(p)]+[(0,1)]:
        v=[0,0,0];v[i]=a;v[j]=b;v[k]=-(l[i]*a+l[j]*b)*inv%p
        yield norm(v,p)

def geom(K,p):
    S={norm(cross(a,b,p),p) for a,b in combinations(K,2)}
    C=dict.fromkeys(points(p),0)
    for l in S:
        for x in line_points(l,p):C[x]+=1
    if p<=17:
        assert C=={x:sum(dot(x,l,p)==0 for l in S) for x in points(p)}
    r=Counter(sum(dot(k,l,p)==0 for k in K) for l in S)
    assert sum(comb(n,2)*c for n,c in r.items())==comb(p,2)
    assert sum(C.values())==(p+1)*len(S)
    assert sum(comb(v,2) for v in C.values())==comb(len(S),2)
    N=p*p+p+1; L=len(S)
    assert sum((N*v-(p+1)*L)**2 for v in C.values())==p*L*N*(N-L)
    return S,C,r
def triangle(p):
    H=sorted({pow(x,3,p) for x in range(1,p)})
    assert len(H)==(p-1)//3
    return {norm(v,p) for v in [(1,a,0) for a in H]+[(0,1,b) for b in H]+[(-a,0,1) for a in H]+[(1,0,0)]}
def near(p):
    return {(1,t,0) for t in range(p-1)}|{(0,0,1)}
def two(p):
    m=(p-1)//2
    return {(1,t,0) for t in range(m)}|{(1,t,1) for t in range(p-m)}
def grid(p):
    s=isqrt(p)
    return {(1,i//s,i%s) for i in range(p)}
def budget(p,d,C,L):
    # strongest bound from treating each direction with s>0 as capacity B,
    # and incidence budget B*L. No safe pairs included.
    B=comb(d+1,2); remaining=B*L; count=0
    for s in sorted(C.values()):
        if not s:continue
        z=min(B,remaining//s)
        count+=z;remaining-=z*s
        if z<B:break
    return count
def t0(p):
    s3=isqrt(p//2)+1
    s2=next(s for s in range(p) if comb(s+2,2)>p+2)
    return max((p+6)//3,2*s3+2,4*s2)
if __name__=='__main__':
    for p in (11,13,17,19,31,43,61,97,127):
        cases=[('triangle',triangle(p))] if p%3==1 else []
        if p<=17:cases += [('near',near(p)),('two',two(p)),('grid',grid(p))]
        for name,K in cases:
            assert len(K)==p
            S,C,r=geom(K,p)
            n=Counter(C[k] for k in K)
            assert max(r)<p
            print(p,name,'secants',len(S),'maxline',max(r),'m',sorted(n.items()),'Z',sum(s==0 for s in C.values()),'t0',t0(p))
            if name=='triangle':
                m=(p-1)//3
                assert len(S)==m*m+m+3
                assert n==Counter({m+1:2*m,m+2:m+1})
                off=[v for x,v in C.items() if all(x)]
                assert min(off)>=1
                print(' offside min',min(off),'max',max(off))
            for d in (2,3):
                U=budget(p,d,C,len(S)); total=comb(p+d,2)
                rich=sum(2*C[k]>=p+2*d for k in K)
                print(' d',d,'rich',rich,'conflicts <=',U,'safe >=',max(0,total-U),'noW from budget',sum(s==0 for s in C.values())==0 and U<total)
    # Fixed zero-nucleus examples selected from a finite triplet-of-lines sample.
    # No enumeration of all K is claimed.
    Z0={
        11:{(1,1,0),(0,1,10),(0,1,2),(0,1,6),(1,5,0),(1,0,6),(1,0,3),(1,0,9),(1,3,0),(1,0,2),(1,0,5)},
        17:{(1,6,0),(1,0,2),(1,0,15),(1,0,14),(1,13,0),(0,1,3),(1,9,0),(1,0,13),(1,0,7),(0,1,6),(1,5,0),(0,1,12),(1,0,6),(0,1,9),(1,0,3),(1,15,0),(0,1,11)}
    }
    for p,K in [(11,Z0[11]),(13,triangle(13)),(17,Z0[17])]:
        S,C,r=geom(K,p)
        assert len(K)==p and min(C.values())>0
        for d in (2,3):
            assert sum(2*C[k]>=p+2*d for k in K)<=1
            U=budget(p,d,C,len(S)); total=comb(p+d,2)
            assert (U<total)==(d==2)
            print('zero nucleus selected',p,d,'necessary pair budget',U,'required',total,'excluded' if U<total else 'inconclusive')
