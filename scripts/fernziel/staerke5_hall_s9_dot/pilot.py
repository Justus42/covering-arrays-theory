import numpy as np
import random,time
s=9;q=81
A=np.arange(s)[:,None];B=np.arange(s)[None,:]
a9=((A%3+B%3)%3)+3*((A//3+B//3)%3)
m9=((A%3)*(B%3)+2*(A//3)*(B//3))%3+3*(((A%3)*(B//3)+(A//3)*(B%3))%3)
n9=a9[:,0].copy()
for i in range(s):n9[i]=np.where(a9[i]==0)[0][0]
A=np.arange(q)[:,None];B=np.arange(q)[None,:]
add=a9[A%s,B%s]+s*a9[A//s,B//s]
mul=a9[m9[A%s,B%s],m9[4,m9[A//s,B//s]]]+s*a9[m9[A%s,B//s],m9[A//s,B%s]]
neg=np.array([np.where(add[i]==0)[0][0]for i in range(q)])
inv=np.zeros(q,dtype=int)
for i in range(1,q): inv[i]=np.where(mul[i]==1)[0][0]
add=add.astype(np.uint8);mul=mul.astype(np.uint8);neg=neg.astype(np.uint8);inv=inv.astype(np.uint8)
def coset(t,a):
 c,d=a
 if t==s:return [(c+s*x,d+s*y) for x in range(s) for y in range(s)]
 return [(x+s*a9[m9[t,x],c],y+s*a9[m9[t,y],d]) for x in range(s) for y in range(s)]
def sample(b,seed):
 rng=random.Random(seed);ts=list(range(b))
 while True:
  arr=[(0,0),(0,0),(1,0)]+[(rng.randrange(s),rng.randrange(s)) for _ in range(b-3)]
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
  k=rr+cand[0];mat[[rr,k]]=mat[[k,rr]];mat[rr]=mul[mat[rr],inv[mat[rr,j]]]
  ids=np.flatnonzero(mat[rr+1:,j])+rr+1
  mat[ids]=add[mat[ids],neg[mul[mat[ids,j,None],mat[rr,None,:]]]];rr+=1
  if rr==len(mat):break
 return rr

def evalmat(pts,D):
 xy=np.array(pts);px=[np.ones(len(pts),dtype=np.uint8)];py=[px[0]]
 for i in range(D): px.append(mul[px[i],xy[:,0]]);py.append(mul[py[i],xy[:,1]])
 b=add[mul[px[s],py[1]],neg[mul[px[1],py[s]]]];b=mul[b,b]
 cols=[mul[px[i],py[j]] for i in range(D) for j in range(D-i)]
 cols+=[mul[b,mul[px[i],py[D-2*(s+1)-i]]] for i in range(D-2*(s+1)+1)]
 return np.array(cols).T
if __name__=='__main__':
 for b in (6,7,8):
  for h in (1,2):
   r=s-1+h
   for k in (6,7,8):
    arr,pts=sample(b,3)
    D=2*(s+1+h)+k;M=evalmat(pts,D);R=rank(M);c=M.shape[1];a=(k+1)*(k+2)//2-b*(r-b+2)
    print(b,h,k,'shape',M.shape,'rank',R,'ker',c-R,'need',a,'exclude',c-R<a,flush=True)
