"""Independent secant and threshold checks for Lemma 1, Satz 2, Lemma 3, Satz 5."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import *
from math import comb,isqrt
from collections import Counter

def coverable(L,p,k):
    PP=points(p);inc=[sum(1<<j for j,l in enumerate(L) if dot(x,l,p)==0) for x in PP]
    byline=[[i for i,b in enumerate(inc) if b>>j&1] for j in range(len(L))]
    cache={}
    def dfs(mask,k):
        if not mask:return True
        if not k:return False
        key=(mask,k)
        if key in cache:return cache[key]
        maxi=max((mask&b).bit_count() for b in inc)
        if maxi*k<mask.bit_count():return False
        j=min((j for j in range(len(L)) if mask>>j&1),key=lambda j:-sum((inc[i]&mask).bit_count() for i in byline[j]))
        for i in sorted(byline[j],key=lambda i:-(inc[i]&mask).bit_count()):
            if dfs(mask&~inc[i],k-1):cache[key]=True;return True
        cache[key]=False;return False
    return dfs((1<<len(L))-1,k)

rng=Random(3142026)
for p,d in [(11,2),(13,2),(17,3)]:
    hist=Counter();sample=0
    for _ in range(10):
        K=rng.sample(points(p),p);L=secants(K,p);m=[tangcnt(k,L,p) for k in K]
        if sum(2*x>=p+2*d for x in m)<2:continue
        sample+=1
        assert all(tangcnt(x,L,p)<=(p-1)//2 for x in points(p) if x not in K)
        # actual rank of K is 3, because no line contains all p points in this sample.
        assert any(dot(cross(K[0],K[1],p),x,p) for x in K[2:])
        i=len(L)>(d+1)*(p-1)
        ii=all(j*sum(x>d+j for x in m)>d+j for j in range(1,d+1))
        iii=not coverable(L,p,2*d)
        hist[(i,ii,iii)]+=1
    print('random rich',p,d,sample,sorted(hist.items()))

for p,d in [(17,2),(37,3),(59,4)]:
    for b in range(2,d+2):
        K=[(1,t,0) for t in range(p-b)]+rng.sample([(a,b,1) for a in range(p) for b in range(p)],b)
        K=[norm(x,p) for x in K];L=secants(K,p)
        m=[tangcnt(k,L,p) for k in K]
        assert sum(x>2*d for x in m)==b
        assert all(2*x<p+2*d for x in m[:p-b]) and all(2*x>=p+2*d for x in m[p-b:])
        assert len(L)<=(d+1)*(p-1)
        # K outside A plus one A point hits every secant
        assert all(any(dot(k,l,p)==0 for k in K[p-b:]+K[:1]) for l in L)
        print('near-collinear',p,d,b,'sec',len(L),'m outside',m[p-b:],'tau upper',d+d//(b-1))
# Numerical sanity test the actual universal inequalities on our independent layers.
for p,d in [(7,2),(11,3),(13,4),(19,6)]:
    C=list(range(d));K,L,Z,g,R=make(p,d,d,C);z=norm((0,1,1),p)
    assert all(any(dot(sub(w,scale(z,c,p),p),l,p)==0 for w in R) for c in C for l in L)
    total=sum(tangcnt(norm(sub(w,scale(z,c,p),p),p),L,p) for w in R for c in C)
    n=sum(tangcnt(k,L,p)>2*d for k in K)
    assert d*n<=2*d and d*len(L)<=total<=2*d*(d+1)*(p-1)//2
    print('pair budget',p,d,'j*n',d*n,'pairs',d*len(L),'incidence sum',total,'upper',d*(d+1)*(p-1))

def prime(p):return p>=2 and all(p%q for q in range(2,isqrt(p)+1))
def sigmas(p):
    s3=isqrt(p//2)+1
    assert 2*s3*s3>p and 2*(s3-1)**2<=p
    s2=0
    while comb(s2+2,2)<=p+2:s2+=1
    return s3,s2
def t0(p):
    s3,s2=sigmas(p);return max((p+6)//3,2*s3+2,4*s2)
def threshold(p,d,t):
    s3,s2=sigmas(p)
    s=0
    while comb(s+2,2)<=p+2*d:s+=1
    return 3*t>=p+2*d and t+1>2*d and 2*s3+2<=t<=p-2 and 4*s2+2<p and 4*s2<=t and all(2*(p+2*d)<=s0*(p+1-4*s0) for s0 in range(3,s+1))
for p in range(47,20001):
    if not prime(p):continue
    for d in (1,2):assert threshold(p,d,t0(p))
    if p>=127:assert threshold(p,2,(p-3)//2)
    if p>257:assert t0(p)==(p+6)//3
print('thresholds all primes 47..20000 checked')
for p in (43,47,101,113,127,131,257,263,269,271,277,281,283):
    s3,s2=sigmas(p)
    print('threshold',p,'sigmas',s3,s2,'t0',t0(p),'cube_t',(p-3)//2,'cube',threshold(p,2,(p-3)//2))
# Short finite bridge where the elementary asymptotic radical inequality is too coarse.
for p in (127,131):assert 4*sigmas(p)[1]<=(p-3)//2
for p in (263,269,271,277,281):assert t0(p)==(p+6)//3
print('bridges 127,131 and 263..281 valid')
# Direct cubic K secant counts, independent of the slope argument.
for p in (7,11,13,17,127,131):
    K=[(1,t,pow(t,3,p)) for t in range(p)];L=secants(K,p);m=[tangcnt(k,L,p) for k in K]
    assert m==[(p-1)//2]+[(p+1)//2]*(p-1)
    print('cube K',p,'m',m[0],m[1],'n((p-3)/2)',sum(x>(p-3)//2 for x in m))
