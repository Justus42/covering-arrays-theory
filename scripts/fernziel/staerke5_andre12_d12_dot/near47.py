"""Small exact projection obstruction to 48/47 distinct sums, 6x8 in F7²."""
from itertools import product
from fractions import Fraction
from functools import lru_cache
from collections import Counter
from math import comb
def comp(n,k):
 if k==1:yield (n,);return
 for a in range(n+1):
  for b in comp(n-a,k-1):yield (a,)+b
AA=list(comp(6,7))
# Invert cyclic convolution once per length-seven histogram a.
def inverse(a):
 K=[[Fraction(a[(i-j)%7])for j in range(7)]+[Fraction(i==j)for j in range(7)]for i in range(7)]
 for j in range(7):
  i=next((i for i in range(j,7)if K[i][j]),None);assert i is not None
  K[j],K[i]=K[i],K[j];p=K[j][j];K[j]=[x/p for x in K[j]]
  for i in range(7):
   if i!=j and K[i][j]:
    p=K[i][j];K[i]=[x-p*y for x,y in zip(K[i],K[j])]
 return [row[7:]for row in K]
def price(a):return sum(comb(a_i,2)for a_i in a)
Inv=[(a,inverse(a))for a in AA]
@lru_cache(None)
def profiles(c):
 p=set();n=0
 for a,M in Inv:
  b=[sum(x*y for x,y in zip(row,c))for row in M]
  if any(x<0 or x.denominator!=1 for x in b):continue
  assert sum(b)==8
  p.add((price(a),price(map(int,b))));n+=1
 return tuple(sorted(p)),n
for u,v in [(0,1),(1,1)]+[(1,i)for i in range(2,7)]:
 c=tuple(7-(i==u)-(i==v)+(i==0)for i in range(7))
 print('PROFILE',u,v,profiles(c))
dirs=[(1,0)]+[(i,1)for i in range(7)]
def dot(u,v):return sum(x*y for x,y in zip(u,v))%7
for x,y in [((1,0),(0,1))]+[((1,0),(k,0))for k in range(2,7)]:
 P={(0,0)}
 for d in dirs:
  u,v=dot(x,d),dot(y,d);c=tuple(7-(i==u)-(i==v)+(i==0)for i in range(7))
  pr,_=profiles(c);P={(a+c,b+d)for a,b in P for c,d in pr}
 print('DP',x,y,'reachable',len(P),'target15,28',(15,28)in P,'Bmax',max((b for a,b in P if a==15),default=-1))
# The only remaining deficit-two pattern has missing x,2x (relative to
# the doubled point 0), up to swapping. Then every A pair direction has
# multiplicity<=2, necessarily seven twice and one once. Thus A is an
# affine arc; normalize a noncollinear triple. Translation of A changes
# no defect pattern if B is oppositely translated.
pts=list(product(range(7),repeat=2));a0=[(0,0),(1,0),(0,1)]
invmap={a:M for a,M in Inv}
@lru_cache(None)
def oneprofile(a,c):
 b=[sum(x*y for x,y in zip(row,c))for row in invmap[a]]
 if any(x<0 or x.denominator!=1 for x in b):return None
 return tuple(map(int,b))
balanced=0;tested=0;passprofile=0;found=0;witness=None
for rest in __import__('itertools').combinations([p for p in pts if p not in a0],3):
 a=a0+list(rest)
 hist=[tuple(sum(dot(p,d)==i for p in a)for i in range(7))for d in dirs]
 pp=sorted(price(x)for x in hist)
 if pp!=[1]+[2]*7:continue
 balanced+=1
 for x in pts[1:]:
  tested+=1
  B=[];ok=True
  for d,h in zip(dirs,hist):
   u=dot(x,d)
   c=tuple(7-(i==u)-(i==2*u%7)+(i==0)for i in range(7))
   b=oneprofile(h,c)
   if b is None:ok=False;break
   B.append(b)
  if not ok:continue
  passprofile+=1
  # Exact inversion of all affine line marginals.
  counts=[sum(b[dot(p,d)]for b,d in zip(B,dirs))-8 for p in pts]
  if any(k not in (0,7)for k in counts):continue
  bb=[p for p,k in zip(pts,counts)if k==7];assert len(bb)==8
  cc=Counter(((u[0]+v[0])%7,(u[1]+v[1])%7)for u in a for v in bb)
  assert len(cc)==47 and cc[(0,0)]==2 and not cc[x]and not cc[(2*x[0]%7,2*x[1]%7)]
  found+=1;witness=(a,bb,x);break
print('balanced A normalized arcs',balanced,'tested',tested,'passing marginals',passprofile,'found',found,'witness',witness)
