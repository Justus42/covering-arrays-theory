#!/usr/bin/env python3
from itertools import product,combinations,permutations
from collections import Counter
import sys
def dot(x,y,p):return sum(a*b for a,b in zip(x,y))%p
def rank(rows,p,n=None):
 B={}
 for v in rows:
  v=list(v)
  for i in sorted(B):
   if v[i]:
    a=v[i];v=[(x-a*y)%p for x,y in zip(v,B[i])]
  i=next((i for i,x in enumerate(v)if x),None)
  if i is not None:
   a=pow(v[i],-1,p);B[i]=[x*a%p for x in v]
 return len(B)
def rref_kernel(rows,p,n,rankmax=None):
 B={}
 for v in rows:
  v=list(v)
  for i in sorted(B):
   if v[i]:
    a=v[i];v=[(x-a*y)%p for x,y in zip(v,B[i])]
  i=next((i for i,x in enumerate(v)if x),None)
  if i is not None:
   a=pow(v[i],-1,p);B[i]=[x*a%p for x in v]
   if rankmax is not None and len(B)>=rankmax:break
 free=[j for j in range(n)if j not in B];K=[]
 for j in free:
  v=[0]*n;v[j]=1
  for i in sorted(B,reverse=True):v[i]=-dot(B[i],v,p)%p
  K.append(tuple(v))
 return K
def rs(p,n,k):
 assert n<=p+1
 return [tuple(sum(a*j**i for i,a in enumerate(co))%p for j in range(min(n,p)))+((co[-1],)if n==p+1 else ())for co in product(range(p),repeat=k)]
def verify_oa(C,p,t):
 assert len(C)==p**t and len(C)==len(set(C))
 for inds in combinations(range(len(C[0])),t):
  assert len({tuple(x[i]for i in inds)for x in C})==len(C)
def relations(C,p,expected=None):
 n=len(C[0]);assert all(not x for x in C[0]);d=n*(p-1)
 def row(c):return tuple(int(c[i]==x)for i in range(n)for x in range(1,p))
 B=rref_kernel(map(row,C),p,d,None if expected is None else d-expected)
 # verify the whole code, even when stopping row elimination early at a known rank.
 for b in B:
  f=[(0,)+b[i:i+p-1]for i in range(0,d,p-1)]
  assert all(sum(f[i][x]for i,x in enumerate(c))%p==0 for c in C)
 if expected is not None:assert len(B)==expected
 bad=Counter();supports=Counter()
 for a in product(range(p),repeat=len(B)):
  if not any(a):continue
  vals=[sum(a[j]*b[i]for j,b in enumerate(B))%p for i in range(d)]
  comps=[(0,)+tuple(vals[i:i+p-1])for i in range(0,d,p-1)]
  supports[sum(any(f)for f in comps)]+=1
  bad[sum(len(set(f))<p for f in comps)]+=1
 coord=[rank((x[i*(p-1):(i+1)*(p-1)]for x in B),p)for i in range(n)]
 return len(B),coord,dict(sorted(bad.items())),dict(sorted(supports.items()))
def pentagon(p=11):
 q={x*x%p for x in range(1,p)};z=next(x for x in range(2,p)if pow(x,5,p)==1)
 P=[pow(z,i,p)for i in range(5)];Q=[pow(z,-i,p)for i in range(5)];out=[]
 for v in product(range(p),repeat=4):
  c=v+(-sum(v)%p,);a=dot(c,P,p);b=dot(c,Q,p)
  if a*b%p==0 and (a==0 or a in q)and(b==0 or b not in q):out.append(c)
 return out
def minweight_dirs(p,n,k):
 # weight n-k+1 words are scalar multiples of polynomial of degree < k vanishing at k-1 chosen evaluation points.
 rows=[]
 for S in combinations(range(n),k-1):
  H=[tuple(pow(i,j,p)for j in range(k)) if i<p else (0,)*(k-1)+(1,) for i in S]
  B=rref_kernel(H,p,k)
  assert len(B)==1;rows.append(B[0])
 return rows
def extension_test(p,n,k):
 V=minweight_dirs(p,n,k)
 good=[]
 for a in product(range(p),repeat=k):
  if all(dot(a,v,p)for v in V):good.append(a)
 return len(V),len(good)
def normalize(v,p):
 a=next((x for x in v if x),None)
 return tuple(x*pow(a,-1,p)%p for x in v)if a is not None else (0,0,0)
def cross(u,v,p):
 return ((u[1]*v[2]-u[2]*v[1])%p,(u[2]*v[0]-u[0]*v[2])%p,(u[0]*v[1]-u[1]*v[0])%p)
def syndrome_test(p):
 H=[(1,x,x*x%p)for x in range(p)]+[(0,0,1)]
 N=[normalize(v,p)for v in product(range(p),repeat=3)if any(v)];N=sorted(set(N));assert len(N)==p*p+p+1
 hull=[]
 for i,h in enumerate(H):
  sec={normalize(cross(h,v,p),p)for j,v in enumerate(H)if i!=j}
  tau=[t for t in N if dot(t,h,p)==0 and t not in sec];assert len(tau)==1
  hull.append(tau[0])
 assert all(rank(T,p)==3 for T in combinations(hull,3))
 cnt=Counter()
 for s in N:
  # Definition from punctured radius-one neighborhood: L_i includes F_i plus words outside all secant planes.
  m=[]
  for i,h in enumerate(H):
   inF=not any(cross(s,h,p));near=any(dot(cross(h,v,p),s,p)==0 for j,v in enumerate(H)if j!=i)
   val=inF or not near
   assert val==(dot(hull[i],s,p)==0)
   if val:m.append(i)
  assert len(m)<=2
  if s in H:assert len(m)==1
  cnt[len(m)]+=1
 print('syndrome p',p,'tangent membership on projective syndromes',dict(sorted(cnt.items())))
 # Exact conic replacement test: delete any one projective point, try all possible additions.
 counts=Counter()
 for i in range(len(H)):
  A=H[:i]+H[i+1:];allowed=[v for v in N if v not in A and all(dot(cross(a,b,p),v,p)!=0 for a,b in combinations(A,2))]
  assert allowed==[H[i]];counts[len(allowed)]+=1
 print('conic replacement p',p,dict(counts))
def shifts(m):
 # Construct resolvable local K4 packing via cyclic translations of m-1 classes.
 # Restricted search, not classification of arbitrary local packings.
 xvalues=list(range(m-1));chosen=[(0,0,0)]
 U=[1]*5;nodes=0
 def rec(i):
  nonlocal nodes
  nodes+=1
  if i==m-1:return tuple(chosen)
  x=xvalues[i]
  for b in range(m):
   if U[0]>>b&1 or U[2]>>((b-x)%m)&1:continue
   for c in range(m):
    if U[1]>>c&1 or U[3]>>((c-x)%m)&1 or U[4]>>((c-b)%m)&1:continue
    V=(b,c,(b-x)%m,(c-x)%m,(c-b)%m)
    for j,z in enumerate(V):U[j]^=1<<z
    chosen.append((x,b,c));r=rec(i+1)
    if r is not None:return r
    chosen.pop()
    for j,z in enumerate(V):U[j]^=1<<z
  return None
 R=rec(1)
 if R is None:return None,nodes
 C=[]
 for x,b,c in R:
  for a in range(m):C.append((a,(a+x)%m,(a+b)%m,(a+c)%m))
 pairs={}
 for i,j in combinations(range(4),2):
  T={(c[i],c[j])for c in C};assert len(T)==m*(m-1)
  B=set(product(range(m),repeat=2))-T
  assert len(B)==m and len({x for x,y in B})==m and len({y for x,y in B})==m
  pairs[i,j]=dict(B)
 for i,j,k in combinations(range(4),3):
  assert all(pairs[j,k][pairs[i,j][a]]!=pairs[i,k][a]for a in range(m))
 return R,nodes
def negative_controls():
 # GF(4) affine parallel classes: valid packing, but its leave has triangles.
 def mul(a,b):
  r=0
  while b:
   if b&1:r^=a
   b>>=1;a<<=1
   if a&4:a^=7
  return r
 C=[tuple(a^mul(i,x)for i in range(4))for x in range(3)for a in range(4)]
 leave={}
 for i,j in combinations(range(4),2):
  T={(c[i],c[j])for c in C}
  assert len(T)==12
  leave[i,j]=dict(set(product(range(4),repeat=2))-T)
 triangles=sum(leave[j,k][leave[i,j][a]]==leave[i,k][a]
               for i,j,k in combinations(range(4),3)for a in range(4))
 assert triangles==16
 print('negative control: valid packing with forbidden leave triangles',triangles)
 # A balanced F_3 character on an alphabet of size 9 does not give a bijection.
 f=[a for a in range(3)for b in range(3)]
 assert Counter(f)=={0:3,1:3,2:3} and len(set(f))<9
 print('negative control: prime-power character counts',dict(Counter(f)))

def main():
 for p in (5,7,11,13):syndrome_test(p)
 C=rs(7,8,5);verify_oa(C,7,5);r,coord,bad,sup=relations(C,7,3)
 assert r==3 and max(bad)<=2 and all(x==1 for x in coord)
 print('linear control E',len(C),'relations',r,'coord',coord,'bad',bad,'supports',sup)
 # Nonlinear relabeling, including genuinely non-affine permutations.
 C2=[tuple((0,2,1,3,5,4,6)[x] if i%2==0 else x for i,x in enumerate(c))for c in C]
 verify_oa(C2,7,5)
 assert relations(C2,7,3)==(r,coord,bad,sup)
 print('relabel control: same dimension, coordinate ranks and relation histograms')
 C=pentagon();verify_oa(C,11,3);r,coord,bad,sup=relations(C,11)
 assert max(bad,default=0)<=1
 print('nonlinear control Fuenfeck',len(C),'relations',r,'coord',coord,'bad',bad,'supports',sup)
 for p,n,k in ((5,5,2),(5,6,3),(7,7,4),(7,8,5)):
  z=extension_test(p,n,k);assert bool(z[1])==(n==p)
  print('linear extension control',p,n,k,'min-direction/extension functionals',z)
 negative_controls()
 for m in (2,4,6,8,10):
  R,nodes=shifts(m);print('local cyclic packing',m,'nodes',nodes,'witness',R,flush=True)
if __name__=='__main__':main()
