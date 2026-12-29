"""Prescribed (not only divisible) top form: exact interpolation witness."""
from audit import *
import numpy as np
aa=np.array(A,dtype=np.uint8); mm=np.array(M,dtype=np.uint8); nn=np.array(N,dtype=np.uint8)
def rref_cols(B):
 B=B.copy();r=0
 for j in range(B.shape[1]):
  ix=np.flatnonzero(B[r:,j])
  if not len(ix):continue
  i=int(ix[0])+r
  if i!=r:B[[i,r]]=B[[r,i]]
  B[r,j:]=mm[I[int(B[r,j])],B[r,j:]]
  if r+1<len(B):
   B[r+1:,j:]=aa[B[r+1:,j:],nn[mm[B[r+1:,j,None],B[r,j:][None,:]]]]
  r+=1
  if r==len(B):break
 return r
def probe(C,H):
 B=[m for m in range(1,Q)if norm[m] in C and m not in H]
 cnt=Counter(z for m in B for z in pts(m,M[m][m],True))
 assert max(cnt.values())==2
 U=sorted(z for z in cnt if cnt[z]==1);assert len(U)==len(B)*(50-len(B))
 d=2*(len(C)*8);power=np.array([[powf(x,i)for i in range(d+1)]for x in range(Q)],dtype=np.uint8)
 x=np.array([z//Q for z in U]);y=np.array([z%Q for z in U])
 mons=[(i,j)for j in range(d)for i in range(d-j)]
 mat=np.column_stack([mm[power[x,i],power[y,j]]for i,j in mons])
 top=np.ones(len(U),dtype=np.uint8)
 for c in C:
  v=aa[power[y,8],nn[mm[c,power[x,8]]]]
  top=mm[top,mm[v,v]]
 r=rref_cols(mat);s=rref_cols(np.column_stack((mat,top)))
 print('FIXED TOP',C,H,'points',len(U),'lower rank',r,'augmented',s,'all zeros possible',r==s,flush=True)
if __name__=='__main__':
 for C,H in (((1,2),(3,22)),((1,2),(1,3)),((1,2),(1,6)),((1,3),(15,20)),((1,3),(1,15)),((1,3),(1,12)),((3,4),(2,24))):
  probe(C,H)
