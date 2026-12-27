from itertools import product,combinations
import random,json
p=7
def mat(a,b,c,d):return tuple(x%p for x in (a,b,c,d))
I=mat(1,0,0,1);O=(0,0,0,0)
def add(a,b):return tuple((x+y)%p for x,y in zip(a,b))
def sc(a,t):return tuple(x*t%p for x in a)
def sub(a,b):return add(a,sc(b,-1))
def mm(x,y):
 a,b,c,d=x;e,f,g,h=y
 return mat(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def det(x):a,b,c,d=x;return (a*d-b*c)%p
def inv(x):a,b,c,d=x;return sc(mat(d,-b,-c,a),pow(det(x),-1,p))
def tr(x):return (x[0]+x[3])%p
def dec(x):return tuple((x//p**j)%p for j in (3,2,1,0))
def enc(x):return sum(x[j]*p**(3-j) for j in range(4))
F=[mat(*x) for x in product(range(p),repeat=4)]
mu=pow(3,-1,p);rho=-mu%p
D=[x for x in F if tr(x)==0 and det(x)==rho]
assert len(D)==42
from collections import Counter
INF=p**4
def basis(l):
 if l==INF:return [(0,0,1,0),(0,0,0,1)]
 a,b,c,d=dec(l);return [(1,0,a,b),(0,1,c,d)]
def point(x,y,u,v):return tuple((a*x+b*y)%p for a,b in zip(u,v))
def coord(x,y):
 u,v=basis(x);w,z=basis(y);T={}
 for a,b,c,d in product(range(p),repeat=4):
  s=point(a,b,u,v);t=point(c,d,w,z);q=add(s,t);T[q]=(a,b,c,d)
 assert len(T)==p**4
 return T
def graph(z,T):
 a,b=basis(z);rows={}
 for u,v in product(range(p),repeat=2):
  x,y,c,d=T[point(u,v,a,b)];rows[x,y]=(c,d)
 assert len(rows)==p*p
 return enc((*rows[1,0],*rows[0,1]))
def markspread(S,x,y):
 assert x in S and y in S and x!=y
 T=coord(x,y)
 return sorted(graph(z,T) for z in S if z not in (x,y))
def is_irred(X):d=(tr(X)**2-4*det(X))%p;return d and d not in {x*x%p for x in range(p)}
X=next(x for x in F if is_irred(x))
K={add(sc(I,a),sc(X,b)) for a,b in product(range(p),repeat=2)}
T=add(sc(X,2),sc(I,-tr(X)));anti={x for x in F if x!=O and add(mm(x,T),mm(T,x))==O}
assert len(K)==49 and len(anti)==48
def andre(k):
 return {0,INF}|{enc(a) for a in K-{O} if not(k>>(det(a)-1)&1)}|{enc(a) for a in anti if k>>((-det(a)%p)-1)&1}
gens=list(map(dec,[91,1145,1076,433]));G={I};todo=[I]
for x in todo:
 for y in gens:
  z=mm(x,y)
  if z not in G:G.add(z);todo.append(z)
assert len(G)==48
EP={enc(x) for x in G}|{0,INF}
for filename,ex in [('allmarks7.txt',False),('exceptional-marks7.txt',True)]:
 ct=0
 for l in open(filename):
  i,k,x,y,orb,*S=map(int,l.split())
  assert markspread(EP if ex else andre(k),x,y)==S
  ct+=1
 print('direct point-coordinate marked graph checks',filename,ct)
fam={int(a[0]):sorted(tuple(a[i:i+48]) for i in range(2,len(a),48)) for a in map(lambda l:list(map(int,l.split())),open('families7.txt'))}
marks={}
for l in open('families7.err'):
 a=l.split()
 if a and a[0]=='mark':
  i,x,y=int(a[1]),int(a[2]),int(a[3])
  if i in (0,1,2):marks[i]=(x,y)
assert set(marks)=={0,1,2}
orig={}
for i,(x,y) in marks.items():
 for k in range(64):
  S=andre(k)
  if x in S and y in S:orig[i,k]=markspread(S,x,y)
seen=set();ct=0
for l in open('family-cert.txt'):
 i,a0,g,j,k=map(int,l.split())
 if i not in marks:continue
 a0,g=dec(a0),dec(g);assert mm(mm(inv(g),D[0]),g) in [D[0],sc(D[0],-1)]
 V=[]
 for (m,t),S in orig.items():
  if m==i and enc(a0) in S:V.append(tuple(sorted(enc(mm(mm(inv(g),mm(inv(a0),dec(x))),g)) for x in S)))
 assert sorted(set(V))==fam[j] and len(fam[j])==k
 seen.add((i,enc(a0)));ct+=1
assert seen=={(i,x) for (i,k),S in orig.items() for x in S}
print('independent common-family certificates 0,1,2',ct)
