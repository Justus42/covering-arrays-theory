import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from stressbase import *
from itertools import product

def vsum(xs):
    z=Z
    for x in xs:z=add(z,x)
    return z

def null(A,n):
 R,r,piv=rref(A,n);B=[]
 for i in range(n):
  if i in piv:continue
  v=[Z]*n;v[i]=ONE
  for j,p in enumerate(piv):v[p]=neg(R[j][i])
  B.append(v)
 return B

def coeff_interp(xs,ys):
 n=len(xs);R,r,p=rref([[power(x,j) for j in range(n)]+[y] for x,y in zip(xs,ys)],n);assert r==n
 return [R[i][-1] for i in range(n)]

def stress_case(lines,b,regular=False,enumerate_stress=True):
 rows,_=equations(lines,b,regular);k=len(lines)-b;d=16-b;n=k*d;m=len(rows);Eds=list(combinations(range(k),2))
 R,rank,p=rref(rows,n);_,ra,_=rref(rows,n+1)
 print('case',b,k,'rank/aug',rank,ra,'left kernel',m-rank)
 if not enumerate_stress:return
 basis=null([[row[i] for row in rows] for i in range(n)],m);assert len(basis)==m-rank
 assert all(vsum(mul(x,row[i])for x,row in zip(v,rows))==Z for v in basis for i in range(n))
 hist=Counter();best=None;bd=len(basis)
 for i in range(bd):
  for rest in product(F,repeat=bd-i-1):
   cs=[Z]*i+[ONE]+list(rest)
   lam=[vsum(mul(c,v[j])for c,v in zip(cs,basis))for j in range(m)]
   s=vsum(mul(x,row[-1])for x,row in zip(lam,rows));w=sum(x!=Z for x in lam)
   if s!=Z:
    hist[w]+=1
    if best is None or w<best[0]:best=w,lam,s
 print('inconsistent projective certificates by support',sorted(hist.items()))
 assert (best is not None)==(ra>rank)
 if not best:return
 w,lam,s=best;ls=[];print('min support',w,'edge multipliers',[(i,j,num(x)) for (i,j),x in zip(Eds,lam) if x!=Z], 'rhs',num(s))
 assert d>=2
 for i in range(k):
  # local weights at each endpoint: λ_e G_ij; x=r_ij determined by ratio first two coefficients.
  a=[]
  for j,(u,v) in enumerate(Eds):
   if lam[j]==Z or i not in (u,v):continue
   g=rows[j][i*d];assert g!=Z
   x=mul(rows[j][i*d+1],inv(g));a.append((x,mul(lam[j],g)))
  if not a:ls.append(Z);continue
  assert len(a)>=d+1
  xs=[x for x,w in a];assert len(set(xs))==len(a)
  ys=[mul(w,prod(sub(x,y)for y in xs if x!=y)) for x,w in a]
  co=coeff_interp(xs,ys);degree=len(xs)-d-1
  assert all(c==Z for c in co[degree+1:]);ls.append(co[degree]);print('vertex',i,'support degree',len(a),'numerator',list(map(num,co[:degree+1])))
 assert neg(vsum(ls))==s
 print('leading-coefficient sum',num(vsum(ls)))

negL=[(4,6),(6,19),(9,24),(12,3),(14,41),(21,14),(22,11),(27,23),(28,28),(29,43),(34,19),(35,33),(44,46),(47,23),(30,30),(11,41),(8,47),(39,35),(46,39),(43,29)]
stress_case(negL,14)
stress_case(negL[:-1],14)
h=(B[0],next(m for m in B if N[m]==2));bd=[m for m in B if m not in h];ofs=lambda m:0 if m==INF else num(inv(sub(E(m),E(h[0]))))
full=[(m,ofs(m))for m in bd+J[:6]]
# regular conic control; may have larger stress space: check via direct basis, not projective enumeration.
rows,_=equations(full,14,True);n=12;m=len(rows);bas=null([[row[i]for row in rows]for i in range(n)],m)
assert all(vsum(mul(x,row[-1])for x,row in zip(v,rows))==Z for v in bas)
print('regular positive all left-kernel basis vectors annihilate RHS, dim',len(bas))
