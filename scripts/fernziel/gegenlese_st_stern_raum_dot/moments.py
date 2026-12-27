"""Independent moments from multinomial expansion, no Newton code copied."""
from math import factorial,comb
from collections import defaultdict
def monos(n):return [(a,b,c) for a in range(n+1) for b in range(n-a+1) for c in range(n-a-b+1)]
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def rank(A,p):
    B={}
    for v in A:
        v=[x%p for x in v]
        for j in range(len(v)):
            if not v[j]:continue
            if j in B:
                s=v[j];r=B[j]
                for k in range(j,len(v)):v[k]=(v[k]-s*r[k])%p
            else:
                s=pow(v[j],-1,p);B[j]=[x*s%p for x in v];break
    return len(B)
def m3(a,p):
    if any(x%2 for x in a):return 0
    aa=tuple(x//2 for x in a);k=sum(aa)
    n=2*k;assert n<p
    v=factorial(k)//(factorial(aa[0])*factorial(aa[1])*factorial(aa[2]))
    for x in a:v*=factorial(x)
    return v*pow(factorial(n),-1,p)%p
def m2(a,p):
    i,j,k=a
    if i!=j or k:return 0
    assert 2*i<p
    return pow(comb(2*i,i),-1,p)
def grouped_rank(p,s,tt,typ):
    h=defaultdict(list);f=defaultdict(list)
    if typ==3:
        for a in monos(s):h[tuple(x%2 for x in a)].append(a)
        for a in monos(tt):f[tuple(x%2 for x in a)].append(a)
        return sum(rank([[m3(plus(a,b),p) for a in ha] for b in f[k]],p) for k,ha in h.items())
    else:
        for a in monos(s):
            if a[2]==0:h[a[0]-a[1]].append(a)
        for a in monos(tt):
            if a[2]==0:f[a[1]-a[0]].append(a)
        return sum(rank([[m2(plus(a,b),p) for a in ha] for b in f[k]],p) for k,ha in h.items())
def radial(a,k,p):
    # Lambda((r^2)^k y^a)
    return sum(comb(k,b)*comb(k-b,c)*m3(plus(a,(2*b,2*c,2*(k-b-c))),p) for b in range(k+1) for c in range(k-b+1))%p
for p,ss in [(11,4),(13,5),(17,7),(23,9),(31,10),(47,11)]:
    dims=[]
    for s in range(ss+1):
        if 2*s+2>p-2:continue
        n=comb(s+3,3);r=grouped_rank(p,s,s+2,3);e=comb(s-1,3) if s>=4 else 0
        assert n-r==e
        dims.append((s,n-r))
    # independent coefficient-level identity for all monomials of test degree <= min(p-2,18)
    checks=0;t=min(p-2,18)
    for a in monos(t):
        for k in range((t-sum(a))//2+1):
            v=radial(a,k,p);w=(sum(a)+1+2*k)*pow(sum(a)+1,-1,p)*m3(a,p)%p
            assert v==w
            checks+=1
        if sum(a)+4<=t:
            assert (radial(a,2,p)-2*radial(a,1,p)+m3(a,p))%p==0
    assert (radial((0,0,0),1,p)-1)%p==2
    print('rank3',p,dims,'radial tests',checks,'Q not ann = 2')
for p in (11,13,17,23,31,47,127):
    ss=min((p-3)//4,12)
    dims=[]
    for s in range(ss+1):
        r=grouped_rank(p,s,3*s,2);e=comb(s+2,2)
        assert r==e
        dims.append((s,comb(s+3,3)-r))
    print('rank2',p,'ann dimensions',dims)
# check the shifted cubic counterexample to literal N: roots u3+cube roots(u1^2*u2)
# Each nonzero centered moment has exponent (2k,k,0). After translation x3=1,
# the resulting functional is independent of the x3 exponent.
for p in (11,17,101):
    def cubic(a):
        i,j,k=a
        if i!=2*j:return 0
        return 3*factorial(i)*factorial(j)*pow(factorial(i+j),-1,p)%p
    for a in monos(min(12,p-2)):
        assert cubic(a)==cubic(plus(a,(0,0,1)))
    print('N literal shifted cubic',p,'x3-1 annihilates')
