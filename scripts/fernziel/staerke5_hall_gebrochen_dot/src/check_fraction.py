from itertools import product,combinations
from collections import Counter
def mm(p,A,B):
 a,b,c,d=A;e,f,g,h=B
 return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)
def add(p,A,B):return tuple((a+b)%p for a,b in zip(A,B))
def sc(p,A,t):return tuple(t*a%p for a in A)
def sub(p,A,B):return add(p,A,sc(p,B,-1))
def det(p,A):a,b,c,d=A;return (a*d-b*c)%p
def inv(p,A):
 a,b,c,d=A;k=pow(det(p,A),-1,p);return (d*k%p,-b*k%p,-c*k%p,a*k%p)
def tr(p,A):return (A[0]+A[3])%p
def rk(p,A):
 M=[list(r)for r in A];k=0
 for j in range(len(M[0])):
  z=next((i for i in range(k,len(M))if M[i][j]%p),None)
  if z is None:continue
  M[z],M[k]=M[k],M[z];f=pow(M[k][j]%p,-1,p)
  M[k]=[x*f%p for x in M[k]]
  for i in range(k+1,len(M)):
   f=M[i][j];M[i]=[(a-f*b)%p for a,b in zip(M[i],M[k])]
  k+=1
 return k
def direct_DD(p,abc):
    # row variables (x,y,u), stack coefficient blocks (D,I,-B).
    rows=[]
    for group in range(3):
        for j in range(2):
            row=[]
            for A,B,D in abc:
                X=(D,I,sc(p,B,-1))[group]
                row.extend(X[2*j:2*j+2])
            rows.append(row)
    return rk(p,rows)==6
I=(1,0,0,1);O=(0,0,0,0);tau=(1,0,0,-1)
def run(p):
 n=next(n for n in range(2,p)if pow(n,(p-1)//2,p)==p-1);mu=pow(n,-1,p);rho=-mu%p
 def K(a,b):return (a,b*n%p,b,a)
 F=[K(a,b)for a,b in product(range(p),repeat=2)]
 Ds=[v for v in product(range(p),repeat=4)if tr(p,v)==0 and det(p,v)==rho];assert len(Ds)==p*(p-1)
 assert all(det(p,sub(p,a,b))for a,b in combinations(Ds,2))
 # Both axes derived: general fractional carrier = all graphs of irreducible charpoly.
 # Verify parametrization by original regular lines with axes beta0=Fp^2 and beta1=lambda Fp^2.
 for s,d in product(range(p),repeat=2):
  if not d or pow((s*s-4*d)%p,(p-1)//2,p)!=p-1:continue
  # lambda^2 - t lambda + N=0, t=-s/d, N=1/d.
  t=-s*pow(d,-1,p)%p;N=pow(d,-1,p);C=set()
  for a,b in product(range(p),range(1,p)):
   # line y_field=(a+b lambda)x_field, real/imag coordinates (x,y) of axes.
   # X2=a X1 - b N Y1, Y2=b X1+(a+b t)Y1.
   # solve Y1=(a X1-X2)/(bN), Y2=b X1+(a+b t)Y1.
   k=pow(b*N%p,-1,p)
   A=(a*k%p,(b+(a+b*t)*a*k)%p,-k%p,-(a+b*t)*k%p)
   assert tr(p,A)==s and det(p,A)==d
   C.add(A)
  V={v for v in product(range(p),repeat=4)if tr(p,v)==s and det(p,v)==d}
  assert C==V and len(C)==p*(p-1)
 print('p',p,'irreducible charpolys',(p*p-p)//2,'full standardized derived-derived carrier checks')
 # DD/DD counterexample: B=lambda D+mu I, common full q-p labels
 AB=[(add(p,D,I),add(p,D,sc(p,I,mu)),D)for D in Ds]
 assert all(det(p,A)and det(p,B)and mm(p,inv(p,A),B)==D for A,B,D in AB)
 assert len(set(det(p,A)for A,B,D in AB))==len(set(det(p,B)for A,B,D in AB))==1
 assert all(det(p,sub(p,a[0],b[0]))and det(p,sub(p,a[1],b[1]))for a,b in combinations(AB,2))
 # actual geerbte triple DD: B differences times inverse D difference are fixed I.
 assert all(mm(p,sub(p,a[1],b[1]),inv(p,sub(p,a[2],b[2])))==I for a,b in combinations(AB,2))
 assert all(not direct_DD(p,v)for v in combinations(AB,3))
 print('both-derived counterexample',len(AB),'all geerbte triples fail DD')
 # One derived each: A=M_a+tau, B=J A with J=j tau, Norm j=mu.
 J=mm(p,next(a for a in F if det(p,a)==mu),tau)
 assert tr(p,J)==0 and det(p,J)==rho
 # tau in Fp coordinate reduced
 T=sc(p,tau,1)
 distinct={};collisions=Counter()
 for a in F:
  A=add(p,a,T)
  if not det(p,A):continue
  B=mm(p,J,A);D=mm(p,inv(p,A),B)
  assert D in Ds
  distinct[D]=(A,B,D);collisions[D]+=1
 assert len(distinct)==p*p-2*p
 AB=list(distinct.values())
 assert all(det(p,sub(p,a[0],b[0]))and det(p,sub(p,a[1],b[1]))for a,b in combinations(AB,2))
 bad=0
 for a,b,c in combinations(AB,3):
  C=mm(p,sub(p,a[1],b[1]),inv(p,sub(p,a[2],b[2])))
  ok=bool(det(p,sub(p,sub(p,c[1],a[1]),mm(p,C,sub(p,c[2],a[2])))))
  assert ok==direct_DD(p,(a,b,c))
  if not ok:bad+=1
 print('one-derived same-mark counterexample',len(AB),'multiplicities',sorted(Counter(collisions.values()).items()),'DD triple fails',bad,'/',len(list(combinations(AB,3))))
 # local RS obstruction checked by old independent constructor separately
 # Test determinant levels of affine and inverse affine complete carriers (all nonzero shifts).
 for c in F:
  if c==O:continue
  Kc=mm(p,c,T);V=[add(p,a,Kc)for a in F];V=[a for a in V if det(p,a)]
  assert len(V)==p*p-p-1
  assert max(Counter(det(p,v)for v in V).values())<=p+1
  assert max(Counter(det(p,inv(p,v))for v in V).values())<=p+1
 print('affine and reciprocal determinant levels',p*p-1,'shifts, max <=',p+1)
 # independent projective conjugacy partition, with explicit orbit representatives
 GL=[v for v in product(range(p),repeat=4)if det(p,v)]
 def proj(v):return min(sc(p,v,k)for k in range(1,p))
 left={proj(v)for v in GL};orbits=[]
 while left:
  z=min(left);seen={proj(mm(p,mm(p,inv(p,t),z),t))for t in GL}
  assert seen<=left;left-=seen;orbits.append(len(seen))
 print('projective conjugacy partition',len(orbits),sorted(orbits),'total',sum(orbits))
for p in (5,7):run(p)
