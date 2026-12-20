from fractions import Fraction as F
from math import comb
K=104
def b2lin(q,t):
 u=t+1
 return F((q-1)*(u-q),q*comb(u,2)+u-q)
def b2exact(q,t):
 n=t+1;j=comb(n,2);s=q-1;B=q**t
 def ok(d):
  y=d//q;r=y%s
  return q*(t*d+(q*j-n*s)*y-j*r*(s-r))>=B*s*(n-q)
 x=B*b2lin(q,t);lo=x.numerator//x.denominator;hi=lo+q+q*q+2
 assert ok(hi)
 while lo<hi:
  m=(lo+hi)//2
  if ok(m):hi=m
  else:lo=m+1
 assert ok(lo) and not ok(lo-1)
 return F(lo,B)
def g(q,t):
 n=t+2
 return F((K+1)*(q-1)*(n-q-1),K*q*comb(n,2)+(K+1)*(n-1))
def ceilratio(a,b):return (a+b-1)//b
def coeff(a,b,h):
 # 2 q N - denominator, at n=a q+b and q=h+x.
 z=[-105*(b-1),210*(1-b)-52*b*(b-1)-105*a,
    210*(b-a)-52*a*(2*b-1),210*(a-1)-52*a*a]
 return [sum(c*comb(j,i)*h**(j-i) for j,c in enumerate(z) if j>=i) for i in range(4)]
for a,h,q0 in [(F(11,6),1200,1129),(F(15,8),512,283)]:
 assert all(c>0 for b in [2,3] for c in coeff(a,b,h))
 assert all(q*g(q,ceilratio(a.numerator*q,a.denominator))>=F(1,2) for q in range(q0,h))
 assert (q0-1)*g(q0-1,ceilratio(a.numerator*(q0-1),a.denominator))<F(1,2)
 print('threshold',a,q0,'polynomial shifts',*(coeff(a,b,h) for b in [2,3]))
for n in range(3,110):
 for k in range(n+1):
  assert F(comb(k,2))*(1+F(n-k,K*(n-2)))>=F(K+1,K)*(k-1)
for q in range(210,251):
 for t in range(q,2*q-1):
  n=t+2;J=comb(n,2);X=q*comb(n-1,2)+n-q-1;Y=K*q*J+(K+1)*(n-1)
  assert (K+1)*X-Y==q*n*(n-211)//2
  assert g(q,t)>(b2lin(q,t)+F(q+1,q**t)+F((q-1)**2,4*q**t))
for q in [100,283,500,1129,1200,5000]:
 for t in sorted({q,ceilratio(11*q,6),ceilratio(15*q,8),2*q-2}):
  print(q,t,*(f'{float(q*z):.9f}' for z in [b2lin(q,t),b2exact(q,t),g(q,t)]))
