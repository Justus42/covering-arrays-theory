from itertools import product,combinations
from collections import Counter
p=7
I=(1,0,0,1);Z=(0,0,0,0)
def add(a,b):return tuple((x+y)%p for x,y in zip(a,b))
def neg(a):return tuple(-x%p for x in a)
def sub(a,b):return add(a,neg(b))
def mul(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%p for i in range(2) for j in range(2))
def det(a):return (a[0]*a[3]-a[1]*a[2])%p
def inv(a):
 x=pow(det(a),-1,p);return tuple(x*y%p for y in (a[3],-a[1],-a[2],a[0]))
def encode(a):
 r=0
 for x in a:r=p*r+x
 return r
def norm(x):return (x%p*x%p-3*(x//p)**2)%p
def fm(x,anti=False):
 a,b=x%p,x//p
 return (a,(-1 if anti else 1)*3*b%p,b,(-1 if anti else 1)*a%p)
S=[fm(x,x>0 and norm(x) in (3,5,6)) for x in range(49)]+[None]
# nearfield multiplicative group: independent literal closure and subgroups.
H=set(S[1:49]);G={fm(x) for x in range(1,49) if norm(x) in (1,2,4)}
assert len(H)==48 and len(G)==24
assert {mul(a,b) for a,b in product(H,repeat=2)}==H
assert {inv(a) for a in H}==H and {mul(a,b) for a,b in product(G,repeat=2)}==G
# Independent chart formula obtained by solving x=x'+y', y=M_u x'+M_v y'.
def chart(u,v):
 a,b=S[u],S[v];out={}
 for k,t in enumerate(S):
  if k in (u,v):continue
  if a is None:
   out[k]=inv(sub(t,b))
  elif b is None:
   out[k]=sub(t,a)
  elif t is None:out[k]=neg(I)
  else:
   x=mul(inv(sub(a,b)),sub(t,b));y=mul(inv(sub(b,a)),sub(t,a))
   out[k]=mul(y,inv(x))
 assert len(set(out.values()))==48
 return out
def load(name):
 with open(name) as f:
  a,b=map(int,f.readline().split());A={tuple(map(int,f.readline().split())) for _ in range(a)};B={tuple(map(int,f.readline().split())) for _ in range(b)}
 return A,B
# Build every reduced raw marked triple independently by above formula and compare count, coverage.
for fn,arb,expected in [('abfull.txt',False,325),('qfull.txt',True,1225)]:
 A,B=load(fn);base=set()
 non=[0,49]+[x for x in range(1,49) if arb or norm(x) in (1,2,4)]
 for u in (0,1):
  for v in non:
   if v==u:continue
   C=chart(u,v)
   for w in non:
    if w in (u,v):continue
    D=inv(C[w]);r=tuple(sorted(encode(mul(D,m)) for m in C.values()));base.add(r);assert r in B
 assert len(base)==expected
 # All 336 projective conjugations on base lists, independently compared with catalogue.
 gl=[]
 for a in product(range(7),repeat=4):
  if det(a) and next(x for x in a if x)==1:gl.append(a)
 assert len(gl)==336
 dec={encode(a):a for a in product(range(7),repeat=4) if det(a)}
 perms=[{x:encode(mul(mul(g,a),inv(g))) for x,a in dec.items()} for g in gl]
 allset=set();unseen=set(base);orbits=0
 for r in sorted(base):
  if r not in unseen:continue
  orb={tuple(sorted(P[x] for x in r)) for P in perms}
  unseen-=orb;orbits+=1;allset|=orb
 assert not unseen and allset==B
 if arb:
  im={x:encode(inv(a)) for x,a in dec.items()};assert all(tuple(sorted(im[x] for x in r)) in B for r in B)
 print(fn,'raw base',len(base),'independent conjugacy orbits',orbits,'full chart list',len(B))
# regular positive control, use three distinct axes in PG(2,49)
def fadd(x,y):return ((x%7+y%7)%7)+7*((x//7+y//7)%7)
def fneg(x):return ((-(x%7))%7)+7*((-(x//7))%7)
def fmul(x,y):
 a,b=x%7,x//7;c,d=y%7,y//7;return (a*c+3*b*d)%7+7*((a*d+b*c)%7)
def fi(x):
 assert x
 return next(i for i in range(1,49) if fmul(x,i)==1)
def fs(x,y):return fadd(x,fneg(y))
def det3(xs):
 a,b,c=xs
 return fadd(fadd(fmul(a[0],fs(fmul(b[1],c[2]),fmul(b[2],c[1]))),fneg(fmul(a[1],fs(fmul(b[0],c[2]),fmul(b[2],c[0]))))),fmul(a[2],fs(fmul(b[0],c[1]),fmul(b[1],c[0]))))
P=[(t,fmul(t,t),1) for t in range(49)]
assert all(det3(x) for x in combinations(P,3))
ai,bi,ii,ji=0,1,7,2
A0,B0,C0=P[ai],P[bi],P[ii];total=det3((A0,B0,C0))
def coords(v):
 z=det3((A0,B0,v));return fmul(det3((v,B0,C0)),fi(z)),fmul(det3((A0,v,C0)),fi(z))
a0,b0=coords(P[ji]);rows=[]
for k,v in enumerate(P):
 if k in (ai,bi,ii):continue
 a,b=coords(v);a=fmul(a,fi(a0));b=fmul(b,fi(b0));rows.append((a,b,fmul(b,fi(a))))
assert len(rows)==46 and all(len(set(r[j] for r in rows))==46 for j in range(3)) and (1,1,1) in rows
def dd_formula(r,s,t):
 # slopes relative t; equivalent 4x4 block determinant test for scalar field matrices
 a,b,c=r;d,e,f=s;g,h,i=t
 return fs(fmul(fs(b,h),fi(fs(a,g))),fmul(fs(e,h),fi(fs(d,g))))!=0
assert all(dd_formula(*r) for r in combinations(rows,3))
print('regular positive control',len(rows),'coupled triples',len(list(combinations(rows,3))),'common good',47,'full DD',len(list(combinations(P,3))))
# graph Paley relaxation (both colors counts24, every edge common11), coherent K4 exists.
sq={fmul(x,x) for x in range(1,49)}
count=Counter()
for i,j in combinations(range(49),2):
 g=fs(i,j) in sq;count[sum((fs(i,k) in sq)==g and (fs(j,k) in sq)==g for k in range(49) if k not in (i,j))]+=1
print('Paley C distribution',sorted(count.items()),'prime subfield monochromatic K4',all(fs(i,j) in sq for i,j in combinations(range(4),2)))
