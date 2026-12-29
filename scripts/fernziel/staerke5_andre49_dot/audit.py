#!/usr/bin/env python3
"""Exact finite-field bounds, mixed Baer conic probe and Segre coefficient test."""
from itertools import combinations,product
from collections import Counter
import math
P=7; Q=49; INF=49
# F49=F7[i], i^2=3 nonsquare.
def add(x,y):return (x%7+y%7)%7+7*((x//7+y//7)%7)
def neg(x):return (-x%7 if False else (-(x%7))%7)+7*(-(x//7)%7)
def mul(x,y):
 a,b=divmod(x,7)[::-1];c,d=divmod(y,7)[::-1]
 return (a*c+3*b*d)%7+7*((a*d+b*c)%7)
A=[[add(x,y) for y in range(Q)]for x in range(Q)]
M=[[mul(x,y) for y in range(Q)]for x in range(Q)]
N=[neg(x) for x in range(Q)]
def sub(x,y):return A[x][N[y]]
I=[0]+[next(y for y in range(1,Q)if M[x][y]==1)for x in range(1,Q)]
def div(a,b):return M[a][I[b]]
def powf(x,k):
 z=1
 while k:
  if k&1:z=M[z][x]
  x=M[x][x];k//=2
 return z
F=[powf(x,7)for x in range(Q)]
norm=[M[x][F[x]]for x in range(Q)]
assert all(x<7 for x in norm) and Counter(norm)=={0:1,**{j:8 for j in range(1,7)}}
TYPES=((1,2),(1,3),(3,4),(1,2,3),(1,3,4),(1,2,4))
def choose(k):return (k+2)*(k+1)//2
# Full all-b,k proof by monotonicity in k, independently enumerate relevant k until threshold obviously exceeds row count.
for K in (2,3):
 for h in range(3):
  n=50-8*K-h;r=48-n;t=51-(n+1);d=2*t
  best=None
  for b in range(1,r+1):
   U=b*(50-b);B=b*(r-b+2)
   assert U-B==b*n
   k=next(k for k in range(100)if choose(k)>B)
   C=choose(d+k)-d
   threshold=C-choose(k)+B+1
   assert threshold==d*(d+1)//2+d*k+B+1
   gap=threshold-U
   # stronger: even k=0 and no deletion from the rows cannot attain threshold
   assert gap>0 and d*(d+1)//2>=U
   if best is None or gap<best[0]:best=(gap,b,k,U,threshold)
  ok=n+1>=2*t+2
  print('BOUND',K,h,'n,r,t,d,arc,need',n,r,t,d,n+1,2*t+2,'BL',ok,'extension_min',max(0,35-(n+1)),'best_gap,b,k,U,threshold',best)
# Direct coordinate line routines.
def pts(m,c,tw=False):
 if m==INF:return {c*Q+y for y in range(Q)}
 return {x*Q+A[M[m][F[x] if tw else x]][c]for x in range(Q)}
def value(m,z):
 x,y=divmod(z,Q)
 return x if m==INF else sub(y,M[m][x])
def pair(m,j):
 # Conic c_m=m² in conjugate plane, both m,j switched.
 u=N[A[m][j]]
 x=F[u];y=N[M[m][j]]
 return x*Q+y
def coeffs(m,c):
 return (1,0,N[c])if m==INF else(m,N[1],c)
def evala(a,z):
 x,y=divmod(z,Q);return A[A[M[a[0]][x]][M[a[1]][y]]][a[2]]
def Dval(m,c,missing):
 a=coeffs(m,c);v=1
 for d in missing:
  v=M[v][a[1] if d==INF else A[a[0]][M[a[1]][d]]]
 return v
def tang(m,c,j,d,baer,hole):
 # Product over all actual Baer intersections and holes on inherited (m,c).
 a=coeffs(j,d);v=1
 for z in (*baer,*hole):v=M[v][evala(a,z)]
 return v
# Exhaustive hidden pair list, explicit coupled conic for all replaced slopes.
# Fast restriction: for any inherited line avoid every double Baer point.
def candidate_masks(C,hidden,points,allI):
 B=[m for m in points if m not in hidden]
 crosses=[pair(m,j)for m,j in combinations(B,2)]
 # Independently check ALL intersections and triple absence from raw incidence.
 assert len(crosses)==len(set(crosses))
 masks={}
 for m in allI:
  if m in hidden:continue
  bad={value(m,z)for z in crosses}
  masks[m]=tuple(c for c in range(Q)if c not in bad)
 return masks,len(crosses)
def distribution(C,hidden):
 return (sum(m==INF or norm[m]not in C for m in hidden),tuple(sum(m!=INF and norm[m]==c for m in hidden)for c in C))
if __name__=='__main__':
 for C in TYPES:
  B=[m for m in range(1,Q)if norm[m]in C];J=[m for m in range(Q+1)if m not in B]
  raw={m:pts(m,M[m][m],True)for m in B}
  assert all(len(s)==Q for s in raw.values())
  # Two independent checks of entry: closed formula vs actual point sets;
  # and full hidden pair enumeration vs counts product of binomial coefficients.
  for m,j in combinations(B,2):assert raw[m]&raw[j]=={pair(m,j)}
  hist=Counter();examples={}
  for H in combinations(range(Q+1),2):
   ds=distribution(C,H)
   cand,ncross=candidate_masks(C,H,B,J)
   sizes=tuple(map(len,cand.values()))
   hist[ds,'all']+=1
   if 0 not in sizes:
    hist[ds,'pass']+=1
    examples.setdefault(ds,(H,min(sizes),max(sizes),sum(sizes)))
   else:
    hist[ds,'fail']+=1
  for ds in sorted({s for s,_ in hist}):
   h,vs=ds
   expect=math.comb(len(J),h)*math.prod(math.comb(8,v)for v in vs)
   assert hist[ds,'all']==expect
   print('CONIC',C,ds,'pairs',expect,'empty inherited direction',hist[ds,'fail'],'survive',hist[ds,'pass'],'example',examples.get(ds))
  assert sum(v for (ds,k),v in hist.items()if k=='all')==1225
