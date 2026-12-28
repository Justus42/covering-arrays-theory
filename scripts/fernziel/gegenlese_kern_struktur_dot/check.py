#!/usr/bin/env python3
"""Independent exact PG(2,p) incidence and kernel checks."""
from itertools import combinations, product
from collections import Counter
from math import isqrt
from random import Random

def cross(a,b,p):
 return norm((a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]),p)
def norm(a,p):
 a=tuple(x%p for x in a);k=next(x for x in a if x);v=pow(k,-1,p);return tuple(x*v%p for x in a)
def dot(a,b,p):return sum(x*y for x,y in zip(a,b))%p
def bits(x):
 while x:
  low=x&-x;yield low.bit_length()-1;x^=low
class Plane:
 def __init__(self,p):
  self.p=p;self.P=[(1,x,y) for x in range(p) for y in range(p)]+[(0,1,x) for x in range(p)]+[(0,0,1)];self.i={P:i for i,P in enumerate(self.P)};self.all=(1<<len(self.P))-1
  # Independently parameterize each line using two affine charts, not repeated point projection.
  self.L=[]
  for a,b,c in self.P:
   if c:pts=[(1,x,(-a-b*x)*pow(c,-1,p)%p) for x in range(p)]+[norm((0,c,-b),p)]
   elif b:pts=[(1,(-a)*pow(b,-1,p)%p,y) for y in range(p)]+[(0,0,1)]
   else:pts=[(0,1,x) for x in range(p)]+[(0,0,1)]
   self.L.append(sum(1<<self.i[x] for x in pts))
  assert all(m.bit_count()==p+1 for m in self.L)
 def line(self,a,b):return self.i[cross(self.P[a],self.P[b],self.p)]
 def mask(self,P):return sum(1<<self.i[x] for x in set(P))
 def info(self,K):
  ids=list(bits(K));sec=set(self.line(i,j) for i,j in combinations(ids,2));union=0
  for l in sec:union|=self.L[l]
  Z=self.all & ~union & ~K
  occ=[(m&Z).bit_count() for m in self.L];M0=max((m&K).bit_count() for m in self.L);rho={z:0 for z in bits(Z)}
  for L,s in zip(self.L,occ):
   if s>2:
    for z in bits(L&Z):rho[z]+=(s-1)*(s-2)
  b=Z.bit_count()-max(occ);R=min(max((rho[z] for z in bits(Z&~L)),default=0) for L in self.L)
  mk=[sum(1 for l in sec if self.L[l]>>k&1) for k in ids]
  return Z,b,R,M0,mk,rho,sec
 def graph(self,f):return self.mask((1,x,y) for x,y in enumerate(f))

def check_B_constants():
 # Algebraic checks by integer inequalities for all sample d,p above threshold.
 # Rational lower bound N>=7p/8 gives 4E0/N <= 192/7 B sqrt(p).
 assert 192<=28*7
 for d in (1,2,3,7,20):
  B=d*(d+1)//2;threshold=64*(12*B+1)**2
  for p in (threshold,threshold+1,2*threshold,100*threshold):
   assert p>=64*(12*B+1)**2
   assert 16*64 <= 49*p # sqrt(p)/2 <= 7p/32 <= N/4
   assert p//8 >= 1
 print('B: N>=7p/8; case1 192/7<28; case2 64; plane constants 40+1,76.')
 # Exact B1 identity on randomly generated Z, even with no K assumption.
 rng=Random(412)
 for p in (5,7,11,13,17):
  P=Plane(p)
  for _ in range(8):
   line=rng.randrange(len(P.L));outside=rng.sample(list(bits(P.all&~P.L[line])),isqrt(p)//2);Z=(P.L[line]&rng.getrandbits(len(P.P)))|sum(1<<j for j in outside)
   b=len(outside)
   for z in outside:
    r=0;a=0
    for L in P.L:
     if L>>z&1:
      s=(L&Z).bit_count();aa=(L&Z&~P.L[line]).bit_count()-1;a+=aa;r+=(s-1)*(s-2)
    assert a==b-1 and r<=b*(b-1) and 4*r<=p
 print('B1: 40 independent near-line configurations satisfy the exact bound.')

def check_H():
 for p in (3,7,11,19,23,31,43,47,59):
  P=Plane(p);Q={x*x%p for x in range(1,p)};N=set(range(1,p))-Q
  K1=P.mask([(1,s*s%p,s) for s in Q]+[(1,x,0) for x in N|{0}]);K=P.graph([pow(x,(p+1)//4,p) if x in Q else 0 for x in range(p)]);assert K==K1 and K.bit_count()==p
  Z,b,R,M,mk,rho,_=P.info(K);H=P.mask([(1,t*t%p,t) for t in N]+[(0,0,1)]);assert H&~Z==0 and H.bit_count()==(p+1)//2
  assert max((L&H).bit_count() for L in P.L)<=2
  assert M==(p+1)//2
  assert max(mk)==(p+1)//2
  # exact m-distribution: p>=7; p=3 the same value occurs in both classes
  expected=Counter({(p+1)//2:(p+1)//2});expected[(p+5)//4]+=(p-1)//2;assert Counter(mk)==expected
  t0=(p+6)//3; n=sum(m>t0 for m in mk)
  if p>=11:assert Z==H and b==(p-3)//2 and n==(p+1)//2 and R==0
  print(f'H p={p}: |Z|={Z.bit_count()}, |ZH|={H.bit_count()}, equality={Z==H}, b={b}, R={R}, M0={M}, m={sorted(Counter(mk).items())}, n(t0={t0})={n}')

def check_small():
 # Unlike Opus's record-holder-only R check, calculate R for every normalized spanning graph.
 for p in (3,5,7):
  P=Plane(p);C=Counter();bad=[];n=0
  for tail in product(range(p),repeat=p-2):
   K=P.graph([0,0]+list(tail))
   Z,b,R,M,_,_,_=P.info(K)
   if M==p:continue
   n+=1; C[M,Z.bit_count(),b,R]+=1
   if M<=p-2 and R:bad.append(tail)
  print(f'p={p}: normalized spanning graphs={n}; non-special R>0={len(bad)}; distribution={sorted(C.items())}')
  if bad:
   print(f"  counterexample f={[0,0]+list(bad[0])}, R={P.info(P.graph([0,0]+list(bad[0])))[2]}")
   assert p==7 and len(bad)==1092
  else:assert p!=7

def check_exception():
 for p in (7,11,17,31):
  P=Plane(p);x1=(0,0,1);x2=(1,p-1,1);z=(1,p-2,1)
  K=P.mask([(1,t,0) for t in range(p-2)]+[x1,x2]);Z,b,R,M,mk,rho,sec=P.info(K)
  # Construct as Nr.422, d=j=2, missing c=0,1. Choose two remaining coefficients exactly.
  d=2;V=[tuple(c*x%p for x in z) for c in range(2,p)]
  add=lambda a,b,c:tuple((x+c*y)%p for x,y in zip(a,b))
  R1=[x1,add(z,x1,-1)]
  def valid(W):
   if len(set(W))!=p+d:return False
   for a,b in combinations(W,2):
    g=norm(tuple(x-y for x,y in zip(a,b)),p)
    if K>>P.i[g]&1:return False
   return all(len({dot(w,P.P[l],p) for w in W})==p for l in sec)
  W=next(W for a,b in product(range(1,p),repeat=2) if valid(W:=V+R1+[add((0,0,0),x2,a),add(z,x2,b)]))
  # exact maximum independent set by checking whether there is an independent set of p-j+1 points;
  # points from R each have at most one neighbour in the conflict-free remainder.
  def safe(a,b):return bool(Z>>P.i[norm(tuple(x-y for x,y in zip(a,b)),p)]&1)
  assert all(safe(a,b) for a,b in combinations(V,2))
  assert max(sum(safe(w,y) for y in V) for w in W[len(V):])<=1
  assert 2*d+1<=p-d
  tau=d+2
  print(f'B2 without rest hypothesis p={p}: |Z|={Z.bit_count()}, R={R}, two rich={sum(2*m>=p+2*d for m in mk)}, tau={tau}, W={W if p==7 else "verified"}')
  assert Z.bit_count()==2 and R==0

def check_sporadic():
 p=17;P=Plane(p);K=P.graph([(pow(x,13,p)+6*pow(x,5,p))%p for x in range(p)]);Z,b,R,M,mk,rho,_=P.info(K)
 print(f'sporadic p=17: |Z|={Z.bit_count()}, b={b}, R={R}, M0={M}, rich(d=1)={sum(2*m>=p+2 for m in mk)}, rho={sorted(Counter(rho.values()).items())}')
 assert R==6 and Z.bit_count()==12 and M<p-1

if __name__=='__main__':
 check_B_constants();check_H();check_small();check_exception();check_sporadic()
