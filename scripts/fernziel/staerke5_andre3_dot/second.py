#!/usr/bin/env python3
"""A second-vertex DD test of selected extremal local product cosets."""
import sys
from itertools import product,combinations

def init(P):
 global p,N,q,I
 p=P;q=p*p;N=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1);I=(1,0,0,1)
def dec(n):
 a=[]
 for _ in range(4):a.append(n%p);n//=p
 return tuple(a[::-1])
def enc(a):
 n=0
 for x in a:n=p*n+x
 return n
def mul(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%p for i in range(2) for j in range(2))
def sub(a,b):return tuple((x-y)%p for x,y in zip(a,b))
def det(a):return (a[0]*a[3]-a[1]*a[2])%p
def inv(a):
 t=pow(det(a),-1,p);return tuple(t*x%p for x in (a[3],-a[1],-a[2],a[0]))
def rank(rows):
 a=[list(r) for r in rows]; r=0
 for j in range(len(a[0])):
  k=next((k for k in range(r,len(a)) if a[k][j]%p),None)
  if k is None:continue
  a[r],a[k]=a[k],a[r];t=pow(a[r][j],-1,p);a[r]=[t*x%p for x in a[r]]
  for k in range(r+1,len(a)):
   t=a[k][j];a[k]=[(x-t*y)%p for x,y in zip(a[k],a[r])]
  r+=1
  if r==len(a):break
 return r
def space(a,b):return ((a[0],a[2],b[0],b[2],1,0),(a[1],a[3],b[1],b[3],0,1))
def literal(pts):
 axes=[tuple(tuple(int(i==j) for i in range(6)) for j in (r,r+1)) for r in (0,2,4)]
 spaces=axes+[space(a,b) for a,b,_ in pts]
 assert all(rank(sum(t,()))==6 for t in combinations(spaces,3))
 return len(spaces)

def clique(adj,initial=0):
 # Exact maximum clique, independent coloring upper bound.
 best=[];nodes=0
 def visit(P,cur):
  nonlocal best,nodes
  nodes+=1
  if len(cur)>len(best):best=cur[:]
  if not P:return
  order=[];bounds=[];remaining=P;c=0
  while remaining:
   c+=1;avail=remaining
   while avail:
    b=avail&-avail;i=b.bit_length()-1
    order.append(i);bounds.append(c);remaining^=b;avail&=~(adj[i]|b)
  for i,c in zip(reversed(order),reversed(bounds)):
   if len(cur)+c<=len(best):return
   if P>>i&1:visit(P&adj[i],cur+[i]);P^=1<<i
 visit((1<<len(adj))-1,[])
 return best,nodes

def hyperclique(C,adj,global_best):
 # Precompute per-centre pair compatibility as bitsets, lazily.
 n=len(C);cache={};best=[];nodes=0
 def center(v):
  if v in cache:return cache[v]
  a,b,_,_=C[v];Ds={}
  for j,(x,y,z,_) in enumerate(C):
   if adj[v]>>j&1:Ds[j]=mul(sub(y,b),inv(sub(x,a)))
  c=[0]*n
  for j,d in Ds.items():
   P=adj[j]&adj[v]&((1<<j)-1)
   while P:
    t=P&-P;P^=t;k=t.bit_length()-1
    if det(sub(d,Ds[k])):c[j]|=t;c[k]|=1<<j
  cache[v]=c;return c
 def visit(P,cur,adj2):
  nonlocal nodes,best
  nodes+=1
  if len(cur)>len(best):best=cur[:]
  bound=max(global_best,len(best))
  if len(cur)+P.bit_count()<=bound:return
  order=[];bounds=[];remaining=P;c=0
  while remaining:
   c+=1;avail=remaining
   while avail:
    b=avail&-avail;i=b.bit_length()-1
    order.append(i);bounds.append(c);remaining^=b;avail&=~(adj2[i]|b)
  for i,c in zip(reversed(order),reversed(bounds)):
   if len(cur)+c<=max(global_best,len(best)):return
   if P>>i&1:
    P2=P&adj2[i];ncur=cur+[i]
    if P2:
     A=center(i);new=adj2[:];X=P2
     while X:
      t=X&-X;X^=t;k=t.bit_length()-1;new[k]&=A[k]
     visit(P2,ncur,new)
    elif len(ncur)>len(best):best=ncur
    P^=1<<i
 visit((1<<n)-1,[],adj)
 return best,nodes
def try_case(F,G,M,Q):
 # B in F M, A in G, Q=B A^-1; compatible pairs of each slope differ by common F_p scalar.
 F=[dec(x) for x in F];G=[dec(x) for x in G];M=dec(M);Q=set(Q)
 assert len({mul(mul(f,M),g) for f in F for g in G})==(p-1)*(p+1)**2
 S={s:[] for s in sorted(Q)}
 for a in G:
  ai=inv(a)
  for f in F:
   b=mul(f,M);s=enc(mul(b,ai))
   if s in S:S[s].append((a,b,s))
 assert all(len(v)==p-1 for v in S.values())
 assert all(det(sub(dec(s),dec(t))) for s,t in combinations(Q,2))
 best=[];nb=0;cnt=0;hb=[];hn=0
 for s,V in S.items():
  a,b,_=V[0];seed=V[0]
  # Scale every A,B by same F_p scalar: fixes Q and normalizes seed.
  C=[]
  for t,L in S.items():
   if t<=s:continue
   for x,y,z in L:
    if x==a or y==b:continue
    D=mul(sub(y,b),inv(sub(x,a)))
    C.append((x,y,z,D))
  adj=[0]*len(C)
  for j,(x,y,z,d) in enumerate(C):
   for k in range(j):
    u,v,w,e=C[k]
    if x==u or y==v or z==w:continue
    if det(sub(d,e)):
     adj[j]|=1<<k;adj[k]|=1<<j
  c,n=clique(adj);nb+=n;cnt+=len(C)
  if len(c)+1>len(best):best=[seed]+[C[j][:3] for j in c]
  if len(c)+1>len(hb):
   hc,n2=hyperclique(C,adj,max(0,len(hb)-1));hn+=n2
   if len(hc)+1>len(hb):hb=[seed]+[C[j][:3] for j in hc]
 # Only seed-related triples checked, so verify all triples of the best
 # candidate if possible; a failure is a counterprobe to the relaxation.
 axes=[tuple(tuple(int(i==j) for i in range(6)) for j in (r,r+1)) for r in (0,2,4)]
 spaces=axes+[space(a,b) for a,b,_ in best]
 bad=sum(rank(sum(t,()))<6 for t in combinations(spaces,3))
 print('two-centre test slopes',len(Q),'candidates summed',cnt,'max',len(best),'nodes',nb,'literal bad triples of max witness',bad)
 # Build a genuine submodel greedily from this maximum witness.
 small=[]
 for x in best:
  L=axes+[space(a,b) for a,b,_ in small+[x]]
  if all(rank(sum(t,()))==6 for t in combinations(L,3)):small.append(x)
 print('genuine DD submodel size',literal(small),'records',[(enc(a),enc(b),s) for a,b,s in small]); print('all DD triples exact max',len(hb),'nodes',hn,'literal spaces',literal(hb),'witness',[(enc(a),enc(b),s) for a,b,s in hb])
 return len(best)

def main(path,P):
 init(P);typ=None;f=g=m=None
 for l in open(path):
  a=l.split()
  if not a:continue
  if a[0]=='type':typ=l.split('raw_marks')[0].strip()
  if a[0]=='max_witness':m=int(a[-1])
  if a[0]=='left_field':f=list(map(int,a[1:]))
  if a[0]=='right_field':g=list(map(int,a[1:]))
  if a[0]=='slopes':
   print('p',p,typ)
   try_case(f,g,m,list(map(int,a[1:])))
if __name__=='__main__':main(sys.argv[1],int(sys.argv[2]))
