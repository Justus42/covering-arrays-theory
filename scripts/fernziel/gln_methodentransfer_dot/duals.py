from core import *
from ledger import subs,coeff
from collections import Counter,defaultdict
from functools import lru_cache

EPS=(1,2,3)
def cross(a,b):
 return (((a>>1&1)*(b>>2&1)^(a>>2&1)*(b>>1&1)) | (((a>>2&1)*(b&1)^(a&1)*(b>>2&1))<<1) | (((a&1)*(b>>1&1)^(a>>1&1)*(b&1))<<2))
P=range(1,8)
FR=[(p,q,p^q) for p in P for q in P if p!=q]
def keils(c,d):
 # normalized normals n1=1,n2=2; null colors c,d
 w1=tuple(0 if i==c else 1 for i in range(3));w2=tuple(0 if i==d else 2 for i in range(3))
 return [(0,0,0),w1,w2,tuple(a^b for a,b in zip(w1,w2))]
def keys(c,d):
 W=keils(c,d);out=[]
 for p,q,r in FR:
  for t in (1,2,3):
   Ns=[N for N in range(8)if tuple(cross(l,N)for l in (p,q,r))==W[t]]
   if Ns:
    assert len(Ns)==1
    out.append((p,q,t,Ns[0]))
 return tuple(out)
def delta(ks):
 D=[[]for _ in range(8)]
 for p,q,t,N in ks:
  for f in P:
   if not(dot(f,p)or dot(f,q)):continue
   c=next(i for i,l in enumerate((p,q,p^q))if not dot(f,l))
   D[f].append(tensor(N,EPS[c],2))
 return tuple(basis(x)for x in D)
def ev(z,a,d=2):
 return reduce(xor,((z>>(i*d))&((1<<d)-1)for i in range(3)if a>>i&1),0)
def eval_c(z,c,d=2):
 return sum(dot((z>>(i*d))&((1<<d)-1),c)<<i for i in range(3))
def coords(B):
 return {reduce(xor,(v for j,v in enumerate(B)if s>>j&1),0):s for s in range(1<<len(B))}
def lifts(L,D):
 t=len(L);F=coords(L);rows=[]
 for f in P:
  for z,s in F.items():
   if not z or any(dot(z,v)for v in D[f]):continue
   for a in (1,2,4):
    R=tensor(f,ev(z,a),2)
    if R not in F:return None
    r=F[R]
    # linear equations in g_i (three bits/person)
    for j in range(3):
     row=sum(1<<(3*i+j)for i in range(t)if r>>i&1)
     if f>>j&1:row^=sum(a<<(3*i)for i in range(t)if s>>i&1)
     rows.append(row)
 G=basis(null(rows,3*t))
 I=basis(sum(eval_c(z,c)<<(3*i)for i,z in enumerate(L))for c in (1,2))
 assert all(rem(i,G)==0 for i in I)
 # choose complement of I in G
 extra=[];B=I
 for g in G:
  if rem(g,B):extra.append(g);B=basis((*B,g))
 return I,tuple(extra)
def local_spaces(c,d):
 D=delta(keys(c,d));S=subs(tuple(1<<i for i in range(6)))
 for Ls in S:
  L=basis(Ls);res=lifts(L,D)
  if res is not None:yield L,*res
if __name__=='__main__':
 for c,d in ((0,0),(0,1)):
  H=Counter();examples={}
  print('colors',c,d,'keys',len(keys(c,d)),'delta ranks',[len(x)for x in delta(keys(c,d))])
  for L,I,G in local_spaces(c,d):
   H[len(L),len(I),len(G)]+=1;examples.setdefault((len(L),len(I),len(G)),(L,I,G))
  for k,v in sorted(H.items()):print(k,v,examples[k])
