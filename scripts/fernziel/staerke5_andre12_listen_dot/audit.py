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

# Independent actual line sets + triple test, with no simultaneous normalisation of both families.
from itertools import product

def plane_shapes(H):
 a=[m for m in B if N[m]==1 and m not in H];m0,m1,m2=a[:3];ans=[]
 for rest in product(range(7),repeat=len(a)-3):
  co=[0,0,num(sub(E(m2),E(m0)))]+[num(mul(E(t),sub(E(m),E(m0)))) for t,m in zip(rest,a[3:])]
  S=[pts(m,c) for m,c in zip(a,co)];cnt=Counter(xy for s in S for xy in s)
  if max(cnt.values())<=2:ans.append(co)
 return a,ans
# Count shape normalisations using actual primal intersections, compare known 7er/6er sizes.
for i,(H,mult) in enumerate(orbs):
 a,sh=plane_shapes(H);assert len(sh)==(1 if len(a)==7 else 2)
 V=[m for m in B if N[m]==2 and m not in H];m=V[0]
 for j,co in enumerate(sh):
  S=[pts(m,c)for m,c in zip(a,co)];cnt=Counter(xy for s in S for xy in s)
  D=[c for c in range(49)if not any(cnt[z]>=2 for z in pts(m,c))]
  print('PLANAR_INPUT',i,j,'first',list(zip(a,co)),'second-direction',m,'mask',sum(1<<c for c in D),'count',len(D))

# Independent full ordinary candidate masks and pair AC by 2401-point sets.
def domains(B0,dirs):
 S=[pts(m,c)for m,c in B0];ct=Counter(z for p in S for z in p);assert max(ct.values())<=2
 forbidden={z for z,n in ct.items()if n==2};occupied=set(ct)
 C={m:{c:pts(m,c)for c in range(49)if not pts(m,c)&forbidden}for m in dirs}
 return C,occupied

def rawac(C,occ):
 C={m:dict(v)for m,v in C.items()};loops=0;removed=0
 while True:
  if any(not v for v in C.values()):return loops,removed,False
  loops+=1;gone=[]
  for i,V in C.items():
   for c,p in V.items():
    if any(not any(not (p&q&occ)for q in W.values())for j,W in C.items()if j!=i):gone.append((i,c))
  if not gone:return loops,removed,True
  for i,c in gone:del C[i][c];removed+=1

def brute6(B0,T):
 C,occ=domains(B0,T);S=[pts(m,c)for m,c in B0];choices=[];counts=[0,0,0,0]
 def rec(arr,k):
  if k==len(T):
   counts[0]+=1;lines=B0+[(m,c)for m,c,_ in arr];rows,_=equations(lines,14);n=2*len(T);RR,r,Piv=rref(rows,n);_,r1,_=rref(rows,n+1)
   if r1!=r:return
   counts[1]+=1
   # exact affine solutions to the linear system; rank loss at most three
   free=[i for i in range(n)if i not in Piv]
   fs=[{parameter(m,z)for p in S+[q for j,c,q in arr if j!=m] for z in pts(m,c)&p}for m,c,_ in arr]
   for v in product(F,repeat=len(free)):
    x=[Z]*n
    for j,u in zip(free,v):x[j]=u
    for k,j in enumerate(Piv):
     q=RR[k][-1]
     for l in free:q=sub(q,mul(RR[k][l],x[l]))
     x[j]=q
    holes=[]
    for i,(m,c,_) in enumerate(arr):
     rt={z for z in F if add(add(mul(z,z),mul(x[2*i+1],z)),x[2*i])==Z}
     if len(rt)!=2 or rt&fs[i]:break
     holes.append(rt)
    if len(holes)==len(T):counts[2]+=1;choices.append(lines)
   if len(free): counts[3]+=1
   return
  m=T[k]
  for c,p in C[m].items():
   if any(p&q&occ for _,_,q in arr):continue
   if any(p&q&r for i,(_,_,q) in enumerate(arr) for _,_,r in arr[:i]):continue
   rec(arr+[(m,c,p)],k+1)
 rec([],0)
 return [len(C[m])for m in T],counts,choices
B0=[(4,6),(6,19),(9,24),(12,3),(14,41),(21,14),(22,11),(27,23),(28,28),(29,43),(34,19),(35,33),(44,46),(47,23)]
T=[30,11,8,39,46,43]
a,b,cs=brute6(B0,T);assert a==[4,2,6,6,6,5] and b[:3]==[5,0,0];print('ASTRA RAW',a,b)
# Surviving linear local list example from the independently seeded sample.
Q0=[(6,0),(9,0),(12,13),(21,35),(28,28),(44,9),(47,21),(4,38),(14,11),(22,39),(27,29),(29,28),(34,6),(35,20)]
T0=[39,15,7,17,2,5];a,b,cs=brute6(Q0,T0);print('LOCAL RAW',a,b);assert b[0]>0 and b[2]==0
C,occ=domains(Q0,J);s=rawac(C,occ);print('LOCAL full ordinary direct AC',s);assert not s[-1]
# Explicit Hall obstruction on a chosen Baer line, if present, directly from point sets.
for m,c in Q0:
 L=pts(m,c);D={j:sorted(set().union(*(L&p for p in V.values())))for j,V in C.items()}
 mt={};
 def aug(j,seen,js):
  js.add(j)
  for x in D[j]:
   if x in seen:continue
   seen.add(x)
   if x not in mt or aug(mt[x],seen,js):mt[x]=j;return True
  return False
 stop=False
 for j in sorted(D,key=lambda j:(len(D[j]),j)):
  seen=set();js=set()
  if not aug(j,seen,js):
   U=set().union(*(set(D[k]) for k in js));assert U==seen and len(U)<len(js)
   print('LOCAL HALL line',m,c,'directions',sorted(js),'points',len(U),'needed',len(js),'parameters',sorted(num(x) for x,y in U));stop=True;break
 if stop:break
else:print('LOCAL HALL no initial obstruction before AC')
