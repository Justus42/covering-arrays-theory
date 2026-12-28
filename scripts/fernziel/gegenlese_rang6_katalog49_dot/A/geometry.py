"""Independent elementary checks on the logged four-point frames."""
from itertools import permutations, combinations
from functools import lru_cache
from collections import Counter
import re
p=11
I=[0]+[pow(i,-1,p) for i in range(1,p)]
P=list(permutations(range(2,11)))
@lru_cache(None)
def perm(i):return (0,1)+P[i]
def lin(x,y,a=1,b=1):return tuple((a*u+b*v)%p for u,v in zip(x,y))
def dot(x,y):return sum(u*v for u,v in zip(x,y))%p
def norm(x,d):
 a,b=d
 return tuple((v-x[a])*I[(x[b]-x[a])%p]%p for v in x)
def ev(x,d):return (x[d[1]]-x[d[0]])%p
def rank(V):
 W=[list(v) for v in V];r=0
 for j in range(p):
  i=next((i for i in range(r,len(W)) if W[i][j]),None)
  if i is None:continue
  W[r],W[i]=W[i],W[r]
  W[r]=[v*I[W[r][j]]%p for v in W[r]]
  for i in range(r+1,len(W)):
   W[i]=list(lin(W[i],W[r],1,-W[i][j]))
  r+=1
 return r
def intersection(a,b,u,v):
 # m = a+t*b; all pairs have disjoint endpoints and noncollinear triples.
 targets={lin(u,v,g,h):(g,h) for g in range(1,p) for h in range(1,p)}
 matches=[(t,*targets[m]) for t in range(1,p) if (m:=lin(a,b,1,t)) in targets]
 assert len(matches)==1
 return matches[0]
# Construct additional degenerate frames, rather than relying on the two logged frames.
def normal(x):return norm(x,(0,1))
def distinct(x):return len(set(x))==p
a=perm(0);b=perm(7)
from random import Random
rng=Random(87)
extra=[]
for _ in range(3000):
 u=perm(rng.randrange(len(P)))
 if dot(a,u) or not dot(b,u) or rank((a,b,u))<3:continue
 for g in range(1,p):
  for t in range(1,p):
   raw=lin(lin(a,b,1,t),u,1,g)
   if not distinct(raw):continue
   v=normal(raw)
   if rank((a,b,u,v))==3 and all(rank(z)==3 for z in combinations((a,b,u,v),3)):
    assert sum(dot(w,z)!=0 for w,z in combinations((a,b,u,v),2))==4
    extra.append((a,b,u,v))
    break
  else:continue
  break
 if len(extra)>=8:break
assert len(extra)==8
cnt=Counter();seen=set()
frames=[]
for l in open('rooms.txt'):
 mo=re.search(r'RAUM (\d+) Rahmen \[(\d+) (\d+)\].* Y (\d+) U',l)
 k,u,v,y=map(int,mo.groups())
 if (k,u,v,y) in seen:continue
 seen.add((k,u,v,y))
 x=perm(0);a,b,c,d=x,perm(y),perm(u),perm(v)
 frames.append((a,b,c,d))
for frame in frames+extra:
 assert rank(frame)==3
 assert all(rank(V)==3 for V in combinations(frame,3))
 assert all(dot(w,w)==0 for w in frame)
 nnon=sum(dot(w,z)!=0 for w,z in combinations(frame,2))
 assert nnon in (4,6);cnt['four' if nnon==4 else 'six']+=1
 # Use all disjoint pairings of four points; compare F' in both orders of the pair.
 for i,j,h,k in ((0,1,2,3),(0,2,1,3),(0,3,1,2)):
  a,b,u,v=(frame[e] for e in (i,j,h,k))
  if not dot(a,b):continue
  t,g,h=intersection(a,b,u,v)
  m=lin(a,b,1,t)
  for D in combinations(range(p),2):
   ad,bd,ud,vd=(norm(w,D) for w in (a,b,u,v))
   beta=t*ev(b,D)%p
   closed=beta in ((g*ev(u,D))%p,(h*ev(v,D))%p)
   if ev(m,D):
    s=beta*I[ev(m,D)]%p
    assert s not in (0,1)
    target=lin(ad,bd,1-s,s)
    direct=target in (lin(ud,vd,1-s,s),lin(vd,ud,1-s,s))
    cnt['weighted']+=1
   else:
    direct=lin(ad,bd,1,-1) in (lin(ud,vd,1,-1),lin(vd,ud,1,-1))
    cnt['difference']+=1
   assert direct==closed
   if closed:
    assert dot(ad,bd)==dot(ud,vd)!=0
    cnt['equal']+=1
print('Verschiedene Rahmen',len(seen)+len(extra),'davon 4 bzw. 6 nichtorthogonale Paare',cnt['four'],cnt['six'])
print('Fprime direkte gewichtete Tests',cnt['weighted'],'Differenztests',cnt['difference'],'alle gleich; Erfuellungen/R1',cnt['equal'])
