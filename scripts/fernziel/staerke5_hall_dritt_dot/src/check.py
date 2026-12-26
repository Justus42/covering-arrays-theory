"""Independent finite-field point checks and the missing-holonomy counterexample."""
from itertools import combinations, product
from pathlib import Path
import subprocess
class F:
 def __init__(self,p):
  self.p=p;self.q=p*p;self.n=next(n for n in range(2,p)if pow(n,(p-1)//2,p)==p-1)
 def a(self,x,y):p=self.p;return ((x//p+y//p)%p)*p+(x%p+y%p)%p
 def neg(self,x):p=self.p;return ((-(x//p))%p)*p+(-x%p)%p
 def s(self,x,y):return self.a(x,self.neg(y))
 def m(self,x,y):
  p=self.p;a,b=divmod(x,p);c,d=divmod(y,p)
  return ((a*c+self.n*b*d)%p)*p+(a*d+b*c)%p
 def inv(self,x):
  assert x;p=self.p;a,b=divmod(x,p);t=pow((a*a-self.n*b*b)%p,p-2,p)
  return (a*t%p)*p+(-b*t)%p
 def div(self,x,y):return self.m(x,self.inv(y))
 def det(self,A):
  n=len(A);z=self.p
  for i in range(n):
   j=next((k for k in range(i,n)if A[k][i]),None)
   if j is None:return 0
   A[i],A[j]=A[j],A[i]
   if i!=j:z=self.neg(z)
   d=A[i][i];z=self.m(z,d)
   inv=self.inv(d)
   for j in range(i+1,n):
    t=self.m(A[j][i],inv)
    for k in range(i,n):A[j][k]=self.s(A[j][k],self.m(t,A[i][k]))
  return z

def mat(p,c):
 d=c%p;c//=p;e=c%p;c//=p;b=c%p;a=c//p
 return (a,b,e,d)
def mm(p,A,B):
 a,b,c,d=A;e,f,g,h=B
 return ((a*e+b*g)%p,(a*f+b*h)%p,(c*e+d*g)%p,(c*f+d*h)%p)
def md(p,A,B):return tuple((a-b)%p for a,b in zip(A,B))
def det(p,A):a,b,c,d=A;return (a*d-b*c)%p
def inv(p,A):
 a,b,c,d=A;t=pow(det(p,A),p-2,p);assert t
 return (d*t%p,-b*t%p,-c*t%p,a*t%p)
def row(p,u,A):
 a,b,c,d=A;x,y=u;return ((x*a+y*c)%p,(x*b+y*d)%p)
def D(p,F,m):
 a,b=divmod(m,p);bi=pow(b*F.n%p,p-2,p)
 return (a*bi%p,(a*a*bi-b)%p,-bi%p,-a*bi%p)

def case(p,mode,which):
 P=subprocess.check_output(['python3',str(Path(__file__).with_name('mkin.py')),str(p),str(mode),which]).decode().split()
 assert int(P[0])==p and int(P[1])==mode
 return [int(a)*p+int(b)for a,b in zip(P[3::2],P[4::2])]

def families_check(p,mode,M,C):
 F0=F(p);mats=[D(p,F0,m)for m in M]
 # C = Psi*D, consistent with beta0/1 anchor coordinates.
 P=[mm(p,c,inv(p,d))for c,d in zip(C,mats)]
 for t in [(1,k)for k in range(p)]+[(0,1)]:
  Q=[row(p,t,x)for x in P]
  assert len(set(Q))==len(Q)
  if mode==2:
   R=[row(p,t,x)for x in C]
   assert len(set(R))==len(R) and (0,0)not in Q and (0,0)not in R
  cs=[F0.s(y*p,F0.m(m,x*p))for m,(x,y)in zip(M,Q)]
  allPts=[]
  for i,j in combinations(range(len(M)),2):
   x=F0.div(F0.s(cs[j],cs[i]),F0.s(M[i],M[j]))
   y=F0.a(F0.m(M[i],x),cs[i])
   assert all(F0.a(F0.m(M[k],x),cs[k])!=y for k in range(len(M))if k not in(i,j))
 return P

def rank1(p,M,P):
 F0=F(p)
 for t in range(p**4):
  T=mat(p,t);z=None;ok=True
  for m,A in zip(M,P):
   a,b,c,d=md(p,A,T)
   u=F0.s(b*p,F0.m(m,a*p));v=F0.s(d*p,F0.m(m,c*p))
   if not u and not v:continue
   if not u or not v:ok=False;break
   r0=F0.div(v,u)
   if r0%p==0 or z is not None and r0!=z:ok=False;break
   z=r0
  if ok:return True
 return False

# Independent K25minus witness and any complete short family from the coupled run.
a=next(l for l in open('ref/k25-minus.txt')if l.startswith('solution '))
M=case(5,1,'K25minus');C=[mat(5,int(x))for x in a.split()[1:]]
P=families_check(5,1,M,C);print('K25minus independent point check',len(M),'rank1 up to beta0-translation',rank1(5,M,P))
# scalar ternary example: Vandermonde after choosing four distinguished axes.
for p in (5,7):
 F0=F(p);one=p;two=2*p
 A=[]
 for t in range(F0.q):
  if t in (0,one,two):continue
  # projective cubic in the basis (infinity,0,1,2), first coordinate normalized.
  A.append((F0.inv(F0.m(two,t)), F0.neg(F0.inv(F0.s(t,one))), F0.inv(F0.m(two,F0.s(t,two)))))
 assert len(A)==F0.q-3
 seq=[list(s)for s in zip(*A)]
 assert all(len(set(s))==len(s)and 0 not in s for s in seq)
 ratios={}
 for a,b in [(0,1),(1,2),(0,2)]:
  R=[F0.div(x,y)for x,y in zip(seq[a],seq[b])];assert len(set(R))==len(R);ratios[a,b]=R
 for i in range(len(A)):assert F0.m(ratios[0,1][i],ratios[1,2][i])==ratios[0,2][i]
 for X in combinations(A,3):assert F0.det([list(r)for r in X])
 miss=[set(range(1,F0.q))-set(s)for s in seq]
 mr=set(range(1,F0.q))-set(ratios[0,1])
 assert len(miss[0])==len(miss[1])==len(mr)==2
 x,y=sorted(miss[0]);u,v=sorted(miss[1])
 assert {F0.div(x,u),F0.div(y,v)}!=mr and {F0.div(x,v),F0.div(y,u)}!=mr
 print('regular Q/H/G counterexample',p,'labels',len(A),'hidden A,B,Q',sorted(miss[0]),sorted(miss[1]),sorted(mr),'no paired completion')
# exact polynomial obstruction P-Q=(conj(theta)-theta)*(U^p V-U V^p).
for p in (5,7,11):
 F0=F(p);alpha=1;bar=p-1
 P={ (p+1,0):p,(p,1):F0.neg(alpha),(1,p):F0.neg(bar),(0,p+1):F0.m(alpha,bar)}
 Q={ (p+1,0):p,(p,1):F0.neg(bar),(1,p):F0.neg(alpha),(0,p+1):F0.m(alpha,bar)}
 diff={k:F0.s(P[k],Q[k])for k in P}
 assert diff[p,1] and diff[1,p]==F0.neg(diff[p,1])
 for u,v in [(1,k)for k in range(p)]+[(0,1)]:
  def power(a,e):
   z=p
   for _ in range(e):z=F0.m(z,a)
   return z
  def val(A):
   z=0
   for (i,j),a in A.items():z=F0.a(z,F0.m(a,F0.m(power(u*p,i),power(v*p,j))))
   return z
  assert val(P)==val(Q) and val(P)
 print('Segre congruence is not a polynomial identity',p)
