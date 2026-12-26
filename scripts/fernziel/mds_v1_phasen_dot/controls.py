from itertools import product,combinations
from collections import Counter
from math import comb
from fractions import Fraction as Q
import json
# Cyclotomic-integrality check on the old rational energy witness.
p=11
den=2*(p-1)*p**19
T=[Q(m) for t,l,m in json.load(open('primal-certificate.json')) if t=='T']
assert len(T)==3 and sum(T)==1
assert all((m*den).denominator!=1 for m in T)
print("Actual-phase integer lattice: T masses rejected",len(T),"of",len(T))
# Verify unique decomposition in the sign-ray lemma, also a negative control.
for p in (5,7,11,13):
 m=(p-1)//2
 rays=[(1,)+u for u in product((1,p-1),repeat=m-1)]
 counts=Counter()
 for u,v in combinations(rays,2):
  for a in range(1,p):
   for b in range(1,p):
    counts[tuple((a*x+b*y)%p for x,y in zip(u,v))]+=1
 n=0
 for u,v in combinations(rays,2):
  for eta in range(2,p-1):
   w=tuple((x+eta*y)%p for x,y in zip(u,v))
   assert len({min(x,p-x) for x in w})==2 and all(w)
   assert counts[w]==1;n+=1
 print("Sign rays",p,len(rays),"unique pairs",n)
 if p==11:
  assert max(counts.values())>1
  print("Control eta=1: multiple decompositions",max(counts.values()))
# Independent verification: all remaining U are one affine-variable orbit,
# and the representative has exactly the 24 candidate directions reported.
p=11
rows=[list(map(int,l.split())) for l in open('survivors.txt')]
def trans(key,a,b):
 c=[0]*4
 for j in range(6):c.append(key%p);key//=p
 d=[sum(c[j]*comb(j,k)*pow(a,k,p)*pow(b,j-k,p) for j in range(k,10))%p for k in range(4,10)]
 z=pow(next(v for v in d[::-1] if v),-1,p)
 return sum(v*z%p*p**k for k,v in enumerate(d))
K={r[0] for r in rows};key=min(K)
O={trans(key,a,b) for a in range(1,p) for b in range(p)}
assert K==O and len(K)==55 and all(r[1]==12 for r in rows)
print("Quotient orbit",key,"size",len(O))
def norm(x):return tuple(t*pow(next(v for v in x[::-1] if v),-1,p)%p for t in x)
def enc(x):return sum(t*p**j for j,t in enumerate(x))
d=[];z=key
for j in range(6):d.append(z%p);z//=p
P=set()
for v in product(range(p),repeat=4):
 if not any(v) or next(t for t in v[::-1] if t)!=1:continue
 if len({(v[0]*t+v[1]*t*t+v[2]*t**3+v[3]*sum(c*t**(k+4) for k,c in enumerate(d)))%p for t in range(p)})==p:P.add(enc(v))
assert P==set(rows[0][3:]) and len(P)==24
print("Independent representative P",len(P))
# Independent projective-space subspace counts.
def gauss(n,k):
 a=Q(1)
 for i in range(k):a*=Q(p**(n-i)-1,p**(k-i)-1)
 assert a.denominator==1
 return int(a)
print("U containing x",gauss(8,3),"degree<=6",gauss(5,3),"containing x,x^2,x^3",gauss(6,1),"intersection",gauss(3,1))
