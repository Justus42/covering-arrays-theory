from math import gcd, comb
from itertools import product
from collections import Counter
import json,sys
p=11
def parse(s):return tuple(10 if c=='A' else int(c) for c in s)
def ray(x):return tuple(y*pow(x[1],-1,p)%p for y in x)
def leg(x):return int(pow(x,(p-1)//2,p)==p-1)
def f2(rows):
    piv={}
    for i,r in enumerate(rows):
        tag=1<<i
        lhs=r>>1;rhs=r&1
        while lhs:
            k=lhs.bit_length()-1
            if k not in piv:piv[k]=(lhs,rhs,tag);break
            x,y,z=piv[k];lhs^=x;rhs^=y;tag^=z
        if not lhs and rhs:return [j for j in range(len(rows)) if tag>>j&1]
    return None

def modsolve(A,b,m,n):
    # Exact linear congruence solver over 2^k. Odd pivot: eliminate.
    # No odd pivot: divide all coefficients and right sides by 2.
    if m==1:return [0]*n
    if not A:return [0]*n
    A=[[x%m for x in r] for r in A];b=[x%m for x in b]
    piv=next(((i,j) for i,r in enumerate(A) for j,x in enumerate(r) if x%2),None)
    if piv is None:
        if any(x%2 for x in b):return None
        return modsolve([[x//2 for x in r] for r in A],[x//2 for x in b],m//2,n)
    i,j=piv
    A[0],A[i]=A[i],A[0];b[0],b[i]=b[i],b[0]
    for r in A:r[0],r[j]=r[j],r[0]
    inv=pow(A[0][0],-1,m)
    A[0]=[x*inv%m for x in A[0]];b[0]=b[0]*inv%m
    C=[];d=[]
    for r,t in zip(A[1:],b[1:]):
        z=r[0];C.append([(x-z*y)%m for x,y in zip(r[1:],A[0][1:])]);d.append((t-z*b[0])%m)
    sol=modsolve(C,d,m,n-1)
    if sol is None:return
    q=[(b[0]-sum(x*y for x,y in zip(A[0][1:],sol)))%m]+sol
    q[0],q[j]=q[j],q[0]
    return q

def analyze(es):
    rays=sorted({ray(x) for e in es for x in e});idx={r:j for j,r in enumerate(rays)}
    rows=[]
    for e in es:
        v=0;s=1
        for x in e:
            j=idx[ray(x)];v^=1<<(2*j+2);s^=1<<(2*j+1)
            if leg(x[1]):s^=1<<(2*j+2)
        rows.extend([v,s])
    wit=f2(rows);assert wit is not None
    acc=0
    for i in wit:acc^=rows[i]
    assert acc==1
    # Compare complex phases with complex conjugation, *not* Galois.
    # Explicit roots of unity satisfy all monomial equations.
    def neg(x):return tuple(-y%p for y in x)
    xx=sorted({min(x,neg(x)) for e in es for x in e});ix={x:j for j,x in enumerate(xx)}
    A=[]
    for e in es:
        r=[0]*len(xx)
        for k,x in enumerate(e):
            y=min(x,neg(x));r[ix[y]]+=(1 if k<2 else -1)*(1 if x==y else -1)
        A.append(r)
    for k in range(1,17):
        m=2**k
        sol=modsolve(A,[m//2]*len(A),m,len(xx))
        if sol is not None:break
    else:raise AssertionError('no phase witness')
    assert all(sum(x*y for x,y in zip(r,sol))%m==m//2 for r in A)
    return len(rays),wit,m,sol

def certs(path):
    ls=open(path).read().splitlines();i=0;count=0
    while i<len(ls):
        if not ls[i].startswith('CERT '):i+=1;continue
        _,ix,h,n=ls[i].split();n=int(n)
        es=[tuple(map(parse,l.split())) for l in ls[i+1:i+1+n]]
        rays,wit,m,sol=analyze(es)
        print('sign_certificate',ix,'rays',rays,'xor_rows',wit,'complex_phase_order',m)
        i+=1+n;count+=1
    assert count==14

def kernels(path):
    witnesses=json.load(open('witnesses.json'));W={(i,t):(n,k,a) for i,t,n,k,a in witnesses}
    ls=open(path).read().splitlines();i=0;done=set();nonzeros=0
    while i<len(ls):
        _,ix,t,n,k=ls[i].split();ix,t,n,k=map(int,(ix,t,n,k))
        cs=ls[i+1:i+1+n];i+=1+n
        nn,kk,a=W[ix,t];assert (n,k)==(nn,kk) and len(a)==n and a[k]!=0
        assert all(sum(z*int(c[j]) for z,c in zip(a,cs))==0 for j in range(330))
        done.add((ix,t));nonzeros+=sum(z!=0 for z in a)
    assert done==set(W) and len(done)==20
    print('individual kernel witnesses',len(done),'nonzero coefficients',nonzeros)

def valres(ns,p):
    # Expand C=sum n_j (1-π)^j, reduce using Φ_p(1-π)=0.
    a=[sum(n*comb(j,k)*(-1)**k for j,n in enumerate(ns) if j>=k) for k in range(p)]
    top=a[-1]
    for k in range(p-1):
        a[k]-=top*((-1)**k)*comb(p,k+1)
    cand=[]
    for k,x in enumerate(a[:-1]):
        if not x:continue
        v=0
        while x%p==0:x//=p;v+=1
        cand.append(((p-1)*v+k,x*(-1)**v%p))
    return min(cand) if cand else None

def arithmetic(p):
    def sigma(a,t):
        b=[0]*p
        for j,x in enumerate(a):b[j*t%p]+=x
        return b
    def mul(a,b):
        c=[0]*p
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[(i+j)%p]+=x*y
        return c
    test=[[int(i==0) for i in range(p)], [i+1 for i in range(p)], [p**2*(1+i*i) for i in range(p)], [int(i==0)-int(i==1) for i in range(p)]]
    count=0
    for a in test:
        va,ra=valres(a,p)
        for t in range(1,p):
            assert valres(sigma(a,t),p)==(va,ra*pow(t,va,p)%p);count+=1
        for b in test:
            vb,rb=valres(b,p)
            assert valres(mul(a,b),p)==(va+vb,ra*rb%p);count+=1
    # actual nonlinear graph tiles F_p^2 with its vertical direction D.
    F=[(x,x*x%p) for x in range(p)];G=list(product(range(p),repeat=2))
    vals={}
    for u in G:
        C=[0]*p
        for v in F:C[-sum(a*b for a,b in zip(u,v))%p]+=1
        r=valres(C,p)
        if r is not None:vals[u]=r
    m=min(v[0] for v in vals.values());assert m<p-1
    A={u:(vals[u][1] if u in vals and vals[u][0]==m else 0) for u in G}
    assert A[0,0]==0 and any(A.values())
    for w in G:
        for s in range(p):
            tot=0
            for y in G:
                if y[1]==s:
                    x=((w[0]-y[0])%p,(w[1]-y[1])%p)
                    tot+=A[x]*A[y]
            assert tot%p==0
    # linear graph control: min reaches threshold p-1.
    vals2=[]
    for u in G:
        C=[0]*p
        for x in range(p):C[-u[0]*x%p]+=1
        z=valres(C,p)
        if z is not None:vals2.append(z[0])
    assert min(vals2)==p-1
    print('arithmetic',p,'tests',count,'nonlinear min',m,'linear min',p-1,'slice_eq',p**3)
def pencil_independence():
    A=[[1]*11]+[list(parse(s)) for s in ("06AAA784092","904893A3A37","61355AA8A53")]
    r=0
    for j in range(11):
        k=next((k for k in range(r,len(A)) if A[k][j]%11),None)
        if k is None:continue
        A[r],A[k]=A[k],A[r];v=pow(A[r][j],-1,11)
        A[r]=[a*v%11 for a in A[r]]
        for k in range(r+1,len(A)):
            v=A[k][j];A[k]=[(x-v*y)%11 for x,y in zip(A[k],A[r])]
        r+=1
        if r==len(A):break
    assert r==4
    print('pencil normal rank including constants',r,'12 distinct codimension-two spaces')
certs(sys.argv[1]);kernels(sys.argv[2])
for p0 in (3,5,7,11):arithmetic(p0)
pencil_independence()
