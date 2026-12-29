from itertools import product,combinations
from functools import reduce
from operator import xor
from pathlib import Path
import json

def dot(a,b):return (a&b).bit_count()&1
def basis(vs):
 B={}
 for v in vs:
  while v:
   p=v.bit_length()-1
   if p in B:v^=B[p]
   else:B[p]=v;break
 return tuple(B[i] for i in sorted(B,reverse=True))
def rank(vs):return len(basis(vs))
def rem(x,B):
 for v in B:
  if x>>(v.bit_length()-1)&1:x^=v
 return x
def null(rows,d):
 B=list(basis(rows));piv={x.bit_length()-1 for x in B}
 out=[]
 for j in range(d):
  if j in piv:continue
  x=1<<j
  for v in reversed(B):
   if dot(v,x):x^=1<<(v.bit_length()-1)
  out.append(x)
 return tuple(out)
def inter(B,C,d):
 return null((*null(B,d),*null(C,d)),d)
def span(B):
 R={0}
 for v in B:R|={x^v for x in R}
 return R
def tensor(p,x,d):
 return sum(x<<(d*i) for i in range(p.bit_length()) if p>>i&1)
def bits(xs):return sum((int(x)&1)<<i for i,x in enumerate(xs))
def load(fn):
 j=json.load(open(fn));m=j['format'][2] if 'format' in j else j['m']
 terms=[]
 for t in j.get('summanden',j.get('products',[])):
  p,q=(bits(row[c]for row in t['u']) for c in range(2)); x,y=map(bits,t['v'])
  terms.append((p,q,y,x))
 return m,terms
def prodv(p,q,x,y,m):return tensor(p|(q<<3),x|(y<<m),2*m)
def path(p,q,x,y,m):
 return tensor(p,x,m)|(tensor(q,y,m)<<(3*m))|(tensor(p^q,x^y,m)<<(6*m))
def aligned(m,terms):
 rows=[]
 for p,q,x,y in terms:
  for P,z in ((p,x),(q,y),(p^q,x^y)):
   if P:
    rows.extend(tensor(f,z,m)for f in range(1,8)if not dot(f,P))
 return null(rows,3*m)
def eval_rows(H,m):
 return tuple(sum(dot(h>>(a*m),1<<j)<<i for i,h in enumerate(H)) for a in range(3)for j in range(m))
def projright(x,H,m):
 h=len(H);out=0
 for a in range(3):
  v=sum(dot(e>> (a*m),x)<<i for i,e in enumerate(H))
  out|=v<<(a*h)
 return out
def tau(A,x,m):
 return tensor(A,x<<m,2*m)^tensor(A<<3,x,2*m)
def full_check(m,terms):
 # independent check of 3x2*m target tensor membership and all Brent coefficients via separate w in main.
 R=basis(prodv(*t,m)for t in terms)
 assert all(not rem(tau(1<<a,1<<j,m),R) for a in range(3)for j in range(m))
 return R
def left_fibres(R,m):
 # R_ell right factors: annihilator rows, contracted with each left form. R_ell is nullspace.
 D=null(R,12*m);out={}
 for ell in range(1,64):
  rows=[reduce(xor,((r>>(2*m*a))&((1<<(2*m))-1)for a in range(6)if ell>>a&1),0)for r in D]
  out[ell]=null(rows,2*m)
 return out
def label_relation_stats(R,m,H):
 h=len(H);d=3*h
 F=left_fibres(R,m)
 zker=null(tuple(sum(dot(e>>(a*m),1<<j)<<j for j in range(m))for a in range(3)for e in H),m)
 ker2=tuple(zker)+tuple(x<<m for x in zker)
 PR=basis(prodv(p,q,projright(x,H,m),projright(y,H,m),d)for p,q,x,y in TERMS)
 S=basis(tensor(ell,w,2*m)for ell,B in F.items()for w in inter(B,ker2,2*m))
 v=rank(path(p,q,projright(x,H,m),projright(y,H,m),d)for p,q,x,y in TERMS)
 # projected fibre sum and common overlap defect
 Q={ell:basis(projright(w&((1<<m)-1),H,m)|(projright(w>>m,H,m)<<d)for w in B)for ell,B in F.items()}
 assert rank(tensor(ell,w,2*d)for ell,B in Q.items()for w in B)==len(PR)
 cross_kernel=len(R)-len(PR)-len(S)
 # S is rank-one generated.  Compute output deficit using exact intersection with tau.
 tauK=basis(tau(1<<a,x,m) for a in range(3)for x in zker)
 b=rank((*S,*tauK))-len(S)
 p=cross_kernel-b
 return len(PR),v,len(R)-len(PR),len(S),cross_kernel,len(zker),b,p,b-p
if __name__=='__main__':
 global TERMS
 fn=Path('../methodentransfer-2812/pappus79.json')
 m,TERMS=load(fn)
 R=full_check(m,TERMS);H=aligned(m,TERMS)
 print('m',m,'r',len(R),'aligned H',len(H),'rank eval',m-len(null([sum(dot(e>>(a*m),1<<j)<<j for j in range(m))for a in range(3)for e in H],m)))
 print('H basis',H)
 print('rank V',rank(path(*t,m)for t in TERMS))
 F=left_fibres(R,m);print('full fibers',sum(len(B)for B in F.values()),'types',sum(bool(B)for B in F.values()))
 for i in range(1,len(H)+1):
  print('h',i,'projrank,pathrank,kerrank,purekernel,obstruction,kerwidth',label_relation_stats(R,m,H[:i]),flush=True)
