"""Literal F7^4 and PG(2,49) checks; no spread catalog."""
from itertools import product,combinations
from collections import Counter
P=7;Q=49;INF=49
def add(x,y):return (x%7+y%7)%7+7*((x//7+y//7)%7)
def neg(x):return (-x%7)%7+7*((-(x//7))%7)
def sub(x,y):return add(x,neg(y))
def mul(x,y):
 a,b=divmod(x,7)[::-1];c,d=divmod(y,7)[::-1]
 return (a*c+3*b*d)%7+7*((a*d+b*c)%7)
# independent version of conjugation: negate the theta coefficient.
def bar(x):return x%7+7*((-(x//7))%7)
def norm(x):return mul(x,bar(x))
I={a:next(b for b in range(1,49)if mul(a,b)==1)for a in range(1,49)}
def div(x,y):return mul(x,I[y])
def pw(x,n):
 a=1
 for _ in range(n):a=mul(a,x)
 return a
H={a for a in range(1,49)if pw(a,12)==1}
assert H==set(range(1,7))|{7*i for i in range(1,7)}
def vencode(a,b):return a+49*b
def graph(c,sw):
 return frozenset(vencode(x,mul(c,bar(x)if sw else x))for x in range(1,49))
zero=graph(0,False);infty=frozenset(vencode(0,x)for x in range(1,49))
def fromR(x,b):
 return add(x%7,mul(x//7,b))
def Rline(z,b1,b2):
 if z==INF:return infty
 return frozenset(vencode(fromR(x,b1),fromR(mul(z,x),b2))for x in range(1,49))
B=[x for x in range(49)if norm(x)==3];assert len(B)==8
def spread(U):
 r={zero,infty}|{graph(c,norm(c)in U)for c in range(1,49)}
 assert len(r)==50 and len(set.union(*(set(s)for s in r)))==2400
 return r
hist=Counter()
for U in [{1,2,4},{3,5,6}]:
 S=spread(U)
 for b1,b2 in product(B,repeat=2):
  R={z:Rline(z,b1,b2)for z in range(50)}
  assert len(set(R.values()))==50 and len(set.union(*(set(s)for s in R.values())))==2400
  hit={z for z,r in R.items()if r in S}
  hist[len(hit)]+=1
  if len(hit)==14:
   assert {0,INF}<=hit
   h=hit-{0,INF};c=min(h)
   assert h=={mul(c,x)for x in H}
print('literal Dickson/third-carrier intersections',sorted(hist.items()),'all 14-hit sets harmonic')
# Negative control: merely union of two arbitrary sublines is not sufficient.
# construct pair with two axes, ratio 1+theta has no scalar or tracezero part.
r=8
S={0,INF}|set(range(1,7))|{mul(r,x)for x in range(1,7)}
assert len(S)==14 and S-{0,INF}!=H
print('nonharmonic two-subline union rejected',sorted(S))
# construct full family directly via axes and cosets, not use normalization of arc.cpp.
def pair(z):return (0,1)if z==INF else (1,z)
def det2(x,y):return sub(mul(x[0],y[1]),mul(x[1],y[0]))
def proj(z,a,b):
 n=det2(pair(a),pair(z));d=det2(pair(z),pair(b))
 return INF if d==0 else div(n,d)
sets=set();axis_map={}
for a,b in combinations(range(50),2):
 vals=[(z,proj(z,a,b))for z in range(50)if z not in (a,b)]
 rem={t for z,t in vals}
 while rem:
  c=min(rem);D={mul(c,h)for h in H};rem-=D
  w=frozenset({a,b}|{z for z,t in vals if t in D});sets.add(w);assert w not in axis_map or axis_map[w]==(a,b);axis_map[w]=(a,b)
assert len(sets)==4900 and frozenset(S) not in sets
print('harmonic sets by explicit field arithmetic',len(sets))
def det3(a,b,c):
 r=0
 for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
  r=add(r,mul(mul(a[i],b[j]),c[k]))
 for i,j,k in [(0,2,1),(2,1,0),(1,0,2)]:
  r=sub(r,mul(mul(a[i],b[j]),c[k]))
 return r
def rank7(rows):
 rows=[list(r)for r in rows];rank=0
 for c in range(len(rows[0])):
  i=next((i for i in range(rank,len(rows))if rows[i][c]%7),None)
  if i is None:continue
  rows[rank],rows[i]=rows[i],rows[rank];a=pow(rows[rank][c],-1,7);rows[rank]=[(x*a)%7 for x in rows[rank]]
  for j in range(len(rows)):
   if j!=rank:
    b=rows[j][c];rows[j]=[(u-b*v)%7 for u,v in zip(rows[j],rows[rank])]
  rank+=1
 return rank
def red(x):return tuple(t for a in x for t in (a%7,a//7))
def literal_DD(a,b,c):
 return rank7([red(tuple(mul(t,y)for y in x))for x in (a,b,c)for t in (1,7)])==6
import sys
cnt=0;summary=Counter()
for l in open(sys.argv[1]):
 if not l.startswith('LEAF'):continue
 pre,data=l.split('|');tw=pre.split()[3];kx,ky=map(int,tw.split(','))
 pts=[(1,0,0),(0,1,0)]+[(*map(int,t.split(',')),1)for t in data.split()]
 assert len(pts)==15 and len(set(pts))==15
 for a,b,c in combinations(pts,3):assert det3(a,b,c)!=0 and literal_DD(a,b,c)
 # arbitrary local coordinate at each centre; pick two other representatives.
 ext=[];axes=[]
 for i,P in enumerate(pts):
  ns=[j for j in range(15)if i!=j];j,k=ns[:2];U,V=pts[j],pts[k]
  directions={l:INF if det3(P,U,pts[l])==0 else div(det3(P,pts[l],V),det3(P,U,pts[l])) for l in ns}
  # z=0 at k, infinity at j; correct ratio uses one det as numerator.
  D=frozenset(directions.values());assert len(D)==14
  if D in sets:
   ext.append(i);axes.append(tuple(l for l in ns if directions[l] in axis_map[D]))
 assert ext==[0,1,pts.index((kx,ky,1))],(ext,kx,ky)
 assert all(not set(a)&set(ext) for a in axes);cnt+=1;summary[len(ext)]+=1
assert cnt==8
print('all normalized leaves',cnt,'literal DD triples',cnt*455,'extreme counts',sorted(summary.items()),'axes avoid the other extreme centres')
