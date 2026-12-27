"""Small independent exact checks of closed formula F and DD.
No external packages; fixed seed."""
from itertools import product,combinations
from random import Random
rng=Random(311)
p=11
def vecsum(*terms):return tuple(sum(s*v[i] for s,v in terms)%p for i in range(11))
def norm(x):return vecsum((pow(x[1]-x[0],-1,p),x),(-x[0]*pow(x[1]-x[0],-1,p),(1,)*11))
def randperm():
 x=list(range(11));rng.shuffle(x);return norm(x)
def dot(a,b):return sum(x*y for x,y in zip(a,b))%p
def eval(a,d):return (a[d[1]]-a[d[0]])%p
def subtract(a,b):return vecsum((1,a),(-1,b))
def formcheck():
 X=tuple(range(11));num=0;good=0;pairs=0
 for _ in range(200):
  Y=randperm()
  while not dot(X,Y):Y=randperm()
  j=next(i for i in range(2,11) if X[i]!=Y[i])
  for _ in range(10):
   u=randperm()
   s=(u[j]-u[1]*X[j])*pow(Y[j]-X[j],-1,p)%p;r=(u[1]-s)%p
   q=vecsum((1,u),(-r,X),(-s,Y))
   if not any(q):continue
   # same fixed quotient q. v need not be normalized, but is a permutation.
   for r2,s2 in product(range(11),repeat=2):
    if r2==r or s2==s:continue
    v=vecsum((1,q),(r2,X),(s2,Y))
    if len(set(v))!=11:continue
    t=(s-s2)*pow(r-r2,-1,p)%p
    m=vecsum((1,X),(t,Y))
    pairs+=1
    for d in combinations(range(11),2):
     xi,eta,de1,de2=eval(X,d),eval(Y,d),eval(u,d),eval(v,d)
     assert de1 and de2
     closed=de2==eta*(s2-s)%p or de2==xi*(r2-r)%p
     ud=vecsum((pow(de1,-1,p),u));vd=vecsum((pow(de2,-1,p),v))
     md=eval(m,d)
     if not md:
      x=vecsum((pow(xi,-1,p),X),(-pow(eta,-1,p),Y))
      direct=subtract(ud,vd)==x or subtract(vd,ud)==x
     else:
      sigma=t*eta*pow(md,-1,p)%p
      target=vecsum((pow(md,-1,p),m))
      direct=vecsum((1-sigma,ud),(sigma,vd))==target or vecsum((1-sigma,vd),(sigma,ud))==target
     assert closed==direct
     num+=1;good+=closed
 print('F formula',pairs,'pairs',num,'checks',good,'true')
def add(A,B):return tuple((a+b)%7 for a,b in zip(A,B))
def sub(A,B):return tuple((a-b)%7 for a,b in zip(A,B))
def scale(A,k):return tuple(a*k%7 for a in A)
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B
 return ((a*e+b*g)%7,(a*f+b*h)%7,(c*e+d*g)%7,(c*f+d*h)%7)
def det(A):a,b,c,d=A;return (a*d-b*c)%7
def inv(A):
 a,b,c,d=A;return scale((d,-b,-c,a),pow(det(A),-1,7))
I=(1,0,0,1);tau=(1,0,0,6)
def rref(rows):
 R=[list(x) for x in rows];r=0
 for k in range(len(R[0])):
  i=next((i for i in range(r,len(R)) if R[i][k]),None)
  if i is None:continue
  R[r],R[i]=R[i],R[r];R[r]=[x*pow(R[r][k],-1,7)%7 for x in R[r]]
  for j in range(len(R)):
   if j!=r:
    f=R[j][k];R[j]=[(a-f*b)%7 for a,b in zip(R[j],R[r])]
  r+=1
  if r==len(R):break
 return r
def dd6(D,B):
 rows=[]
 for d,b in zip(D,B):
  rows.append([d[0],d[2],1,0,-b[0]%7,-b[2]%7])
  rows.append([d[1],d[3],0,1,-b[1]%7,-b[3]%7])
 return rref(rows)==6
def ddcheck():
 D=[(a,b,c,d) for a,b,c,d in product(range(7),repeat=4) if (a+d)%7==0 and det((a,b,c,d))==2]
 assert len(D)==42
 A=lambda n:[mul(tau,(a,b,n*b%7,a)) if (a*a-n*b*b)%7 in {1,2,4} else (a,b,n*b%7,a) for a,b in product(range(7),repeat=2) if a or b]
 # t_3 maps to 3*t_5, so row coordinate transform T=diag(1,3)
 T=(1,0,0,3)
 assert {mul(mul(inv(T),x),T) for x in A(3)}==set(A(5))
 GL=[x for x in product(range(7),repeat=4) if det(x)]
 positives=0
 for _ in range(5000):
  ds=rng.sample(D,3);as_=rng.sample(A(5),3);bs=[mul(a,d) for a,d in zip(as_,ds)]
  S=[mul(sub(bs[k],bs[0]),inv(sub(ds[k],ds[0]))) for k in (1,2)]
  u=dd6(ds,bs);assert u==(det(sub(S[1],S[0]))!=0)
  assert u==dd6(ds,[scale(a,5) for a in as_])
  P,Q=rng.choice(GL),rng.choice(GL)
  assert u==dd6([mul(mul(inv(Q),d),Q) for d in ds],[mul(mul(P,b),Q) for b in bs])
  positives+=u
 print('DD rank6/steep/swap/mark',5000,'checks',positives,'true')
if __name__=='__main__':formcheck();ddcheck()
