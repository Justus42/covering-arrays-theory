from concore import *
# Nullspace columns over F49, direct echelon independent of C++ SIMD.
def null(mat):
 mat=mat.copy();rr=0;pv=[];C=mat.shape[1]
 for j in range(C):
  cand=np.flatnonzero(mat[rr:,j]);
  if len(cand)==0:continue
  k=rr+cand[0];mat[[rr,k]]=mat[[k,rr]];mat[rr]=mul[mat[rr],inv[mat[rr,j]]]
  ids=np.flatnonzero(mat[rr+1:,j])+rr+1
  mat[ids]=add[mat[ids],neg[mul[mat[ids,j,None],mat[rr,None,:]]]];pv.append(j);rr+=1
  if rr==len(mat):break
 free=[j for j in range(C) if j not in pv];res=np.zeros((C,len(free)),dtype=np.uint8)
 for i,j in enumerate(free):res[j,i]=1
 for i,j in reversed(list(enumerate(pv))):
  vals=mul[mat[i,j+1:,None],res[j+1:,:]]
  res[j,:]=neg[sumf(vals,axis=0)]
 return res
# sum real and imag separately mod p
def sumf(mat,axis=0):return np.sum(mat%p,axis=axis)%p+p*(np.sum(mat//p,axis=axis)%p)
def mm(a,b):
 # modest dimensions only; block evaluation for larger C
 out=np.zeros((len(a),b.shape[1]),dtype=np.uint8)
 for i in range(a.shape[1]):
  if np.any(b[i]):out=add[out,mul[a[:,i,None],b[i,None,:]]]
 return out

def ptsdata(mask,rows):
 ts=[i for i in range(8) if mask>>i&1]; aa=[(0,0),(0,0)]+list(zip(map(int,rows[0]),map(int,rows[1])))
 points=[coset(t,a) for t,a in zip(ts,aa)];cnt={}
 for z in sum(points,[]):cnt[z]=cnt.get(z,0)+1
 assert max(cnt.values())==2
 return [z for z,v in cnt.items() if v==1],[(x,y) for x in range(q) for y in range(q) if (x,y) not in cnt]

def topconstraints(D,h):
 T=D-2*(p+1);out={}
 for m in range(p,q):
  # coefficients of monomials x^i y^(T-i), evaluate at x=1,y=m
  powers=[1]
  for _ in range(T):powers.append(mul[powers[-1],m])
  a=np.array([powers[T-i] for i in range(T+1)],dtype=np.uint8)
  b=np.array([0 if T-i==0 else mul[(T-i)%p,powers[T-i-1]] for i in range(T+1)],dtype=np.uint8)
  out[m]=np.array([a,b],dtype=np.uint8)
 return out

def histogram(mat):
 exists=np.any(mat,axis=1);z=int(np.count_nonzero(~exists))
 if not np.any(exists):return z,np.empty((0,mat.shape[1]),dtype=np.uint8),np.empty(0,dtype=int)
 mat=mat[exists];first=np.argmax(mat!=0,axis=1);mat=mul[mat,inv[mat[np.arange(len(mat)),first]][:,None]]
 U,C=np.unique(mat,axis=0,return_counts=True)
 return z,U,C

def lines_common(pts,out,val,D):
 zero=set(pts)|{z for z,v in zip(out,val) if not np.any(v)}
 xy=np.array(sorted(zero),dtype=np.int32);X=xy[:,0];Y=xy[:,1]
 n=0
 for m in range(q):
  cnt=np.bincount(add[Y,neg[mul[m,X]]],minlength=q);n+=int(np.count_nonzero(cnt>D))
 n+=int(np.count_nonzero(np.bincount(X,minlength=q)>D))
 return n

def restrict_rank(h,mask,rows,ks=(5,),exact2=False):
 holes=2*(6+h);n=p*p-p-h;rest=[];hist={};maxs={}
 pts,out=ptsdata(mask,rows)
 labels=list(combinations(range(p,q),h))
 for k in ks:
  D=2*(p+1+h)+k;A=(k+1)*(k+2)//2-holes
  M=evcon(pts,D);K=null(M);e=K.shape[1]
  C=topconstraints(D,h)
  Co={m:mm(C[m],K[-(D-2*(p+1)+1):]) for m in C}
  evalout=None;keep=[]
  maxfactor=max([j for j in range(k+1) if (k-j+1)*(k-j+2)//2>=A] or [-1])
  if A>0:
   evalout=mm(evcon(out,D),K)
   nc=lines_common(pts,out,evalout,D)
   if nc>2+h+maxfactor:
    hist[99]=len(labels);maxs[(k,99)]=nc;labels=[];rest=[];break
  for labelset in labels:
   R=np.concatenate([Co[m] for m in labelset],axis=0) if h else np.zeros((0,e),dtype=np.uint8)
   Z=null(R);er=Z.shape[1];codim=er-A
   if A>0 and not np.any(mm(K[-(D-2*(p+1)+1):],Z)):
    hist[98]=hist.get(98,0)+1;continue
   hist[codim]=hist.get(codim,0)+1
   if codim<0:continue
   if evalout is None:evalout=mm(evcon(out,D),K)
   val=mm(evalout,Z)
   z,U,v=histogram(val)
   # largest possible number in a codim-dimensional subspace, without even testing incidence
   upper=z+sum(sorted(map(int,v),reverse=True)[:(q**codim-1)//(q-1)]) if codim else z
   key=(k,codim);maxs[key]=max(maxs.get(key,0),upper)
   if upper<2*n:continue
   if A>0:
    nc=lines_common(pts,out,val,D)
    if nc>2+h+maxfactor:continue
   keep.append((labelset,codim,upper,z,len(U)))
  labels=[x[0] for x in keep];rest=keep
  if not labels:break
 return rest,hist,maxs

if __name__=='__main__':
 import sys,ast,os
 fn=sys.argv[1];ks=tuple(map(int,sys.argv[2:])) or (5,)
 start=0;total=0;surv=0;allhist={};allmax={};
 for line in open(fn):
  if not line.startswith('REST'):continue
  w=line.split();h,i,mask=map(int,w[1:4]);rows=w[6:8]
  rest,hist,maxs=restrict_rank(h,mask,rows,ks)
  total+=1
  for x,y in hist.items():allhist[x]=allhist.get(x,0)+y
  for x,y in maxs.items():allmax[x]=max(allmax.get(x,0),y)
  if rest:
   surv+=1;print('REST2',h,i,mask,*rows,'count',len(rest),'sample',rest[:6],flush=True)
  if total%20==0:print('progress',total,'surv',surv,file=sys.stderr,flush=True)
 print('END',os.path.basename(fn),'tested',total,'surv',surv,'hist',sorted(allhist.items()),'max',sorted(allmax.items()))
