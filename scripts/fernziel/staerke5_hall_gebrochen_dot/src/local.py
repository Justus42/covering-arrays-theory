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

def ad(p,A,B):return tuple((a+b)%p for a,b in zip(A,B))
def sc(p,A,k):return tuple(a*k%p for a in A)
def encM(p,A):return ((A[0]*p+A[1])*p+A[2])*p+A[3]
def rankp(A,p):
 A=[list(x)for x in A];r=0
 for c in range(len(A[0])):
  z=next((k for k in range(r,len(A))if A[k][c]%p),None)
  if z is None:continue
  A[r],A[z]=A[z],A[r];v=pow(A[r][c]%p,-1,p);A[r]=[x*v%p for x in A[r]]
  for z in range(r+1,len(A)):
   f=A[z][c];A[z]=[(x-f*y)%p for x,y in zip(A[z],A[r])]
  r+=1
 return r
def run(p):
 F0=F(p);N=F0.n;I=(1,0,0,1);zero=(0,0,0,0)
 mats={D(p,F0,m):m for m in range(1,F0.q)if m%p};D0=D(p,F0,1)
 T=next(T for T in product(range(p),repeat=4)if mm(p,T,T)==sc(p,I,N) and ad(p,mm(p,T,D0),mm(p,D0,T))==zero)
 def emb(v):a,b=divmod(v,p);return ad(p,sc(p,I,a),sc(p,T,b))
 def norm(v):a,b=divmod(v,p);return (a*a-N*b*b)%p
 U=[a for a in range(1,F0.q)if norm(a)==1];assert len(U)==p+1
 B=[b for b in range(1,F0.q)if norm(b)!=1][:3];assert len(B)==3
 S=[];fam=[[]for _ in range(3)]
 for a in U:
  Dm=mm(p,emb(a),D0);m=mats[Dm];S.append(m)
  for r,b in enumerate(B):
   s=F0.inv(F0.s(a,b));C=mm(p,emb(s),Dm);fam[r].append(C)
 P=[families_check(p,2,S,C)for C in fam]
 # actual A_m in K; B_m in K D0; verify exactly one homogeneous field carrier for both
 KK={emb(v)for v in range(F0.q)}
 KKD={mm(p,a,D0)for a in KK}
 assert all(a in KK for seq in P for a in seq)
 assert all(b in KKD for seq in fam for b in seq)
 assert len(S)==p+1<=2*(p+1)
 print('p',p,'local carrier counts',len(S),'in both homogeneous carriers')
 # actual local code equation y+xD_m- sum t_r C^r_m=0
 cols=[[[int(j==2*i+k)for j in range(10)]for k in range(2)]for i in range(5)]
 for j,m in enumerate(S):
  d=D(p,F0,m);rs=[]
  for k in (0,1):
   rr=[d[k],d[2+k],int(k==0),int(k==1)]
   for C in fam:rr.extend((-C[j][k]%p,-C[j][2+k]%p))
   rs.append(rr)
  cols.append(rs)
 ct=0
 for ix in combinations(range(len(cols)),5):
  assert rankp([x for i in ix for x in cols[i]],p)==10;ct+=1
 flags=[rank1(p,S,x) for x in P];assert not any(flags)
 print('p',p,'N',N,'Theta',T,'b',B,'inherited',S,'length',len(cols),'all minors',ct,'rank1 flags',*flags)
 for C in fam:print('family',*[encM(p,x)for x in C])
for p in (5,7):run(p)
