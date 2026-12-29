import numpy as np
import random
from itertools import combinations
p=7;N=3;q=p*p
A=np.arange(q)[:,None];B=np.arange(q)[None,:]
add=((A%p+B%p)%p)+p*((A//p+B//p)%p)
neg=np.array([(-i%p)%p+p*(-(i//p)%p) for i in range(q)]) # override below
neg=np.array([(-(i%p))%p+p*(-(i//p)%p) for i in range(q)])
mul=((A%p)*(B%p)+N*(A//p)*(B//p))%p+p*(((A%p)*(B//p)+(A//p)*(B%p))%p)
inv=np.zeros(q,dtype=int)
for i in range(1,q): inv[i]=np.where(mul[i]==1)[0][0]

# affine point z=(field x,field y), coset indexed ell=(-t,1), and infinity ell=(1,0)
def coset(t,a):
 c,d=a
 if t==p:return [(c+p*x,d+p*y) for x in range(p) for y in range(p)]
 return [(x+p*((t*x+c)%p),y+p*((t*y+d)%p)) for x in range(p) for y in range(p)]

def sample(r,seed):
 rng=random.Random(seed);ts=[0,p]+list(range(1,r-1))
 while True:
  arr=[(0,0),(0,0),(1,0)]+[(rng.randrange(p),rng.randrange(p)) for _ in range(r-3)]
  pts=[coset(t,a) for t,a in zip(ts,arr)];seen={}
  for z in sum(pts,[]):seen[z]=seen.get(z,0)+1
  if max(seen.values())>2:continue
  unique=[z for z,v in seen.items() if v==1]
  return arr,unique

def rank(mat):
 mat=mat.copy();rr=0
 for j in range(mat.shape[1]):
  cand=np.flatnonzero(mat[rr:,j]);
  if len(cand)==0:continue
  k=rr+cand[0];mat[[rr,k]]=mat[[k,rr]];mat[rr]=mul[mat[rr],inv[mat[rr,j]]];
  ids=np.flatnonzero(mat[rr+1:,j])+rr+1
  mat[ids]=add[mat[ids],neg[mul[mat[ids,j,None],mat[rr,None,:]]]];rr+=1
  if rr==len(mat):break
 return rr

def evalmat(pts,d):
 xy=np.array(pts);px=[np.ones(len(pts),dtype=int)];py=[px[0]]
 for i in range(d): px.append(mul[px[-1],xy[:,0]]);py.append(mul[py[-1],xy[:,1]])
 return np.array([mul[px[i],py[j]] for i in range(d+1) for j in range(d+1-i)]).T
