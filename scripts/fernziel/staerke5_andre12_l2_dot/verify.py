#!/usr/bin/env python3
"""Independent exact incidence, hidden-orbit, and Segre checks. No external libs."""
from itertools import combinations
from collections import Counter
P=7;Q=49;INF=49
# tuples over F7, independent of flattened C++ lookup implementation.
def E(z):return (z%7,z//7)
def num(z):return z[0]+7*z[1]
def add(a,b):return ((a[0]+b[0])%7,(a[1]+b[1])%7)
def neg(a):return (-a[0]%7,-a[1]%7)
def sub(a,b):return add(a,neg(b))
def mul(a,b):return ((a[0]*b[0]+3*a[1]*b[1])%7,(a[0]*b[1]+a[1]*b[0])%7)
def power(z,n):
 r=(1,0)
 while n:
  if n&1:r=mul(r,z)
  z=mul(z,z);n//=2
 return r
def inv(a):assert a!=(0,0);return power(a,47)
Z=(0,0);ONE=(1,0);MINUS=(6,0)
F=list(map(E,range(49)))
N={m:num(power(E(m),8)) for m in range(49)}
B=[m for m in range(49)if N[m] in (1,2)]
J=[m for m in range(50)if m not in B]
assert Counter(N.values())=={0:1,**{j:8 for j in range(1,7)}}
# Direct affine incidence, no slope-inverse table.
def pts(m,c,regular=False):
 c=E(c)
 if m==INF:return {(c,y)for y in F}
 return {(x,add(mul(E(m),power(x,7)if m in B and not regular else x),c))for x in F}
def slope(m,x):return mul(E(m),power(x,7)if m in B else x)
def val(m,xy,regular=False):
 x,y=xy
 return x if m==INF else sub(y,mul(E(m),power(x,7)if m in B and not regular else x))
# Check 32 allowed maps on all direction components as actual point sets,
# and their action on every hidden pair; affine translations automatic.
G=[]
for a in F[1:]:
 n=N[num(a)]
 for sw in (0,1):
  if n!=(2 if sw else 1):continue
  for frob in (0,1):
   def mp(xy):
    x,y=xy
    if frob:x,y=power(x,7),power(y,7)
    if sw:x,y=y,x
    return x,mul(a,y)
   gi={}
   for m in range(50):
    im={mp(xy)for xy in pts(m,0)}
    js=[j for j in range(50)if im==pts(j,0)]
    assert len(js)==1;gi[m]=js[0]
   assert set(gi[m]for m in B)==set(B)
   assert set(gi[m]for m in J)==set(J)
   G.append(gi)
assert len(G)==32
pairs=set(combinations(B,2));orbs=[]
while pairs:
 h=min(pairs);o={tuple(sorted(g[x]for x in h))for g in G}
 assert o<=pairs;pairs-=o;orbs.append((h,len(o)))
print('ORBIT-RAW',orbs,'sum',sum(n for _,n in orbs))
assert sum(n for _,n in orbs)==120
# All physical component pair intersections checked for 4 offset choices.
for m,j in combinations(range(50),2):
 for c,d in ((0,0),(1,7),(27,12),(48,48)):
  q=pts(m,c)&pts(j,d);assert len(q)==1
  xy=next(iter(q));assert val(m,xy)==E(c) and val(j,xy)==E(d)
print('INCIDENCE 4900 pairs with offsets: OK')
# F49 affine normalization preserving both norm families.
for g in F[1:]:
 for m in range(50):
  c=17
  im={(mul(power(g,7),x),mul(g,y))for x,y in pts(m,c)}
  if m==INF:mm=INF;cc=num(mul(power(g,7),E(c)))
  else:
   mm=m if m in B else num(mul(mul(g,inv(power(g,7))),E(m)))
   cc=num(mul(g,E(c)))
  assert (m in B)==(mm in B) and im==pts(mm,cc)
print('NORMALIZATION 48 x 50 physical line images: OK')
# Rank-revealing independent row reduction (full RREF).
def rref(rows,n):
 rows=[r[:]for r in rows];rank=0;piv=[]
 for k in range(n):
  p=next((i for i in range(rank,len(rows))if rows[i][k]!=Z),None)
  if p is None:continue
  rows[rank],rows[p]=rows[p],rows[rank];q=inv(rows[rank][k]);rows[rank]=[mul(q,x)for x in rows[rank]]
  for i in range(len(rows)):
   if i!=rank and rows[i][k]!=Z:
    q=rows[i][k];rows[i]=[sub(x,mul(q,y))for x,y in zip(rows[i],rows[rank])]
  piv.append(k);rank+=1
 return rows,rank,piv

def prod(xs):
 v=ONE
 for x in xs:v=mul(v,x)
 return v

def coeff(m,c):return (ONE,Z,neg(E(c)))if m==INF else(E(m),MINUS,E(c))
def eva(co,xy):return add(add(mul(co[0],xy[0]),mul(co[1],xy[1])),co[2])
def Dval(m,c):
 co=coeff(m,c);return prod(add(co[0],mul(co[1],E(j)))for j in B)
def parameter(m,xy):return xy[1]if m==INF else xy[0]
def parameter_point(m,c,u):return (E(c),u)if m==INF else(u,add(mul(E(m),u),E(c)))

def equations(lines,b,regular=False):
 bdir=lines[:b];ordinary=lines[b:];d=16-b;k=len(ordinary)
 S=[pts(m,c,regular)for m,c in lines]
 counts=Counter(xy for s in S for xy in s);assert max(counts.values())<=2
 def half(i,j):
  m,c=ordinary[i];co=coeff(*ordinary[j]);a=eva(co,parameter_point(m,c,Z));bb=sub(eva(co,parameter_point(m,c,ONE)),a)
  G=mul(Dval(m,c),prod(eva(co,next(iter(S[b+i]&S[l])))for l in range(b)))
  # Residual monic root polynomial, evaluate a_j(P(u)) = A+B u.
  # B^d H(-A/B), common sign (-1)^d cancels.
  r=mul(neg(a),inv(bb));scale=mul(G,power(bb,d))
  return [mul(scale,power(r,h))for h in range(d+1)]
 rows=[]
 for i,j in combinations(range(k),2):
  a=half(i,j);c=half(j,i);row=[Z]*(k*d+1);row[i*d:(i+1)*d]=a[:-1];row[j*d:(j+1)*d]=c[:-1];row[-1]=neg(add(a[-1],c[-1]));rows.append(row)
 return rows,S

def test_negative(path):
 for ln in open(path):
  if not ln.startswith('NEG_'):continue
  name,*rest=ln.split();b=int(rest[0].split('=')[1]);lines=[tuple(map(int,z.split(':')))for z in rest[2:]]
  rows,S=equations(lines,b);n=2*(len(lines)-b);R,r,Piv=rref(rows,n);_,r1,_=rref(rows,n+1)
  print(name,'independent rank',r,r1,'nvar',n,'neq',len(rows))
  if name=='NEG_LINEAR':assert r1>r
  else:
   assert r==r1==n;solution=[R[i][-1]for i in range(n)];fail=[]
   for i,(m,c) in enumerate(lines[b:]):
    lo,hi=solution[2*i:2*i+2];roots={u for u in F if add(add(mul(u,u),mul(hi,u)),lo)==Z}
    forbid={parameter(m,next(iter(S[i+b]&s)))for j,s in enumerate(S)if j!=i+b}
    if len(roots)!=2 or roots&forbid:fail.append((m,num(lo),num(hi),sorted(map(num,roots)),sorted(map(num,roots&forbid))))
   assert fail;print('BAD UNIQUE ROOTS',fail)
test_negative('controls.txt')
# Positive control with explicit unknown monic factors on every selected line;
# compare all equations, including multiple partial b.
h=(B[0],next(m for m in B if N[m]==2));bd=[m for m in B if m not in h];ofs=lambda m:0 if m==INF else num(inv(sub(E(m),E(h[0]))))
full=[(m,ofs(m))for m in bd+J];SS=[pts(m,c,True)for m,c in full];cnt=Counter(xy for s in SS for xy in s);assert max(cnt.values())==2
for b in (7,10,12,13,14):
 d=16-b;lines=full[:b]+full[14:];rows,_=equations(lines,b,True);sol=[]
 for i,(m,c)in enumerate(full[14:],14):
  hole={parameter(m,xy)for xy in SS[i]if cnt[xy]==1};assert len(hole)==2
  roots=hole|{parameter(m,next(iter(SS[i]&SS[j])))for j in range(b,14)};assert len(roots)==d
  co=[ONE]
  for r in roots:
   w=[Z]*(len(co)+1)
   for j,a in enumerate(co):w[j]=sub(w[j],mul(a,r));w[j+1]=add(w[j+1],a)
   co=w
  sol.extend(co[:-1]);assert co[-1]==ONE
 for row in rows:
  z=Z
  for x,y in zip(row[:-1],sol):z=add(z,mul(x,y))
  assert z==row[-1]
 print('POS direct roots',b,'degree',d,'equations',len(rows),'OK')
# Verify the incremental linear lift: one root equation per chosen ordinary
# line followed by exact polynomial division, even in inconsistent cases.
ln=next(l for l in open('controls.txt')if l.startswith('NEG_LINEAR'))
lines=[tuple(map(int,z.split(':')))for z in ln.split()[3:]]
for b in (11,12,13):
 old=lines[:b]+lines[14:];new=lines[:b+1]+lines[14:];d=16-b;k=len(lines)-14
 rows,S=equations(old,b);nr,_=equations(new,b+1)
 rootline=pts(*lines[b]);n0=d*k;n1=(d-1)*k
 for i,(m,c)in enumerate(lines[14:]):
  r=parameter(m,next(iter(S[b+i]&rootline)));row=[Z]*(n0+1);row[i*d:(i+1)*d]=[power(r,j)for j in range(d)];row[-1]=neg(power(r,d));rows.append(row)
 _,r0,_=rref(rows,n0);_,a0,_=rref(rows,n0+1);_,r1,_=rref(nr,n1);_,a1,_=rref(nr,n1+1)
 assert r0==k+r1 and a0==k+a1
 print('ROOT-INSERT',b,'->',b+1,'old plus roots',r0,a0,'new',r1,a1,'difference',k)
