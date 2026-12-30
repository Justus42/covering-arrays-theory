import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from field import *
from random import Random
from itertools import product
F=[power(x,7)for x in range(49)]
fam1=[m for m in fam[1]if m!=1];fam2=[m for m in fam[2]if m!=3]
assert len(fam1)==len(fam2)==7
def line(m,c):return sum(1<<(49*x+A[M[m][F[x]]][c])for x in range(49))
L={(m,c):line(m,c) for m in fam1+fam2 for c in range(49)}
def valid(ls):
 u=v=0
 for a in ls:
  x=L[a]
  if x&v:return False
  v|=x&u;u|=x
 return True
def div(a,b):return M[a][I[b]]
def maxplane(ls):
 m0,m1,m2=[x[0]for x in ls[:3]];d=sub(m0,m1);r=div(sub(m2,m1),sub(m2,m0));ret=[]
 for m,c in ls:
  if m==m0:l1,l2,a=1,0,div(M[c][r],d)
  elif m==m1:l1,l2,a=0,1,div(N[c],d)
  else:l1,l2,a=div(div(sub(m,m1),sub(m,m0)),r),1,div(c,sub(m,m0))
  assert l1<7;ret.append((l1,l2,a%7,a//7))
 return max(sum(not sum(a*b for a,b in zip(f,z))%7 for z in ret)for f in product(range(7),repeat=4)if any(f)and next(a for a in f if a)==1)
gen=Random(71)
for trial in range(200):
 a=list(range(7));b=list(range(7));gen.shuffle(a);gen.shuffle(b)
 aa=[(m,N[M[m][F[x]]])for m,x in zip(fam1,a)]
 bb=[(m,N[M[m][F[7*x]]])for m,x in zip(fam2,b)]
 if not(valid(aa)and valid(bb)):continue
 assert {x for m,c in aa for x in range(49)if not A[M[m][F[x]]][c]}==set(range(7))
 for t in range(49):
  bt=[(m,sub(c,M[m][F[t]]))for m,c in bb]
  if not valid(aa+bt):continue
  p,q=maxplane(aa),maxplane(bb)
  if p>5 or q>5:continue
  # For every t on the ordinary horizontal ray g, exactly one mixed
  # intersection lies on g, although at this t BOTH full caps are valid.
  for z in range(49):
   bt0=[(m,sub(c,M[m][F[z]]))for m,c in bb]
   u=sum(bool(L[m,c]&L[n,d]&sum(1<<(49*x)for x in range(49)))for m,c in aa for n,d in bt0)
   assert u==1
  print('TILE_COUNTER trial',trial,'valid_parallel_shift',t,'planes',p,q,'A',aa,'B',bb,'ray y=0 blocked for all 49 fibre shifts')
  raise SystemExit(0)
raise AssertionError('no witness')
