"""Projection DP for near tilings of two 7-subsets in F7²."""
from itertools import product,combinations
from fractions import Fraction
from functools import lru_cache
from math import comb
# independent local convolution inverse
def comp(n,k):
 if k==1:yield (n,);return
 for a in range(n+1):
  for b in comp(n-a,k-1):yield (a,)+b
def inverse(a):
 K=[[Fraction(a[(i-j)%7])for j in range(7)]+[Fraction(i==j)for j in range(7)]for i in range(7)]
 for j in range(7):
  i=next((i for i in range(j,7)if K[i][j]),None);assert i is not None
  K[j],K[i]=K[i],K[j];p=K[j][j];K[j]=[x/p for x in K[j]]
  for i in range(7):
   if i!=j and K[i][j]:
    p=K[i][j];K[i]=[x-p*y for x,y in zip(K[i],K[j])]
 return [row[7:]for row in K]
def price(a):return sum(comb(int(a_i),2)for a_i in a)
AA=list(comp(7,7));Inv=[(a,inverse(a))for a in AA if a!=(1,)*7];prices={price(a)for a in AA}
@lru_cache(None)
def profiles(c):
 if c==(7,)*7:return tuple(sorted({(0,v)for v in prices}|{(v,0)for v in prices}))
 p=set()
 for a,M in Inv:
  b=[sum(x*y for x,y in zip(row,c))for row in M]
  if all(x>=0 and x.denominator==1 for x in b):
   assert sum(b)==7;p.add((price(a),price(b)))
 return tuple(sorted(p))
dirs=[(1,0)]+[(i,1)for i in range(7)]
def dot(u,v):return sum(x*y for x,y in zip(u,v))%7
for x,y in [((1,0),(0,1))]+[((1,0),(k,0))for k in range(2,7)]:
 P={(0,0)}
 for d in dirs:
  u,v=dot(x,d),dot(y,d);w=(u+v)%7;c=tuple(7-(i==u)-(i==v)+(i==0)+(i==w)for i in range(7))
  pr=profiles(c);P={(a+c,b+d)for a,b in P for c,d in pr if a+c<=21 and b+d<=21}
 print('DP77',x,y,'reachable',len(P),'target21,21',(21,21)in P,'Bmax',max((b for a,b in P if a==21),default=-1))
