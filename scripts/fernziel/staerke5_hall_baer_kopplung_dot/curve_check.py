# Direct independent field enumeration for (Q),(C) and the top form, no rank code.
from math import comb
for p in (7,11,13):
 N=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1);q=p*p
 def add(a,b):return ((a%p+b%p)%p)+p*((a//p+b//p)%p)
 def neg(a):return (-a%p)+p*(-(a//p)%p)
 def mul(a,b):return ((a%p)*(b%p)+N*(a//p)*(b//p))%p+p*(((a%p)*(b//p)+(a//p)*(b%p))%p)
 def powf(a,n):
  z=1
  while n:
   if n&1:z=mul(z,a)
   a=mul(a,a);n//=2
  return z
 nzero=0
 for x in range(1,q):
  xp=powf(x,p-1);a=add(1,xp);b=add(1,neg(xp));rhs=mul(b,b)
  for y in range(q):
   val=add(mul(p,mul(a,add(mul(xp,y),neg(powf(y,p))))),neg(rhs))
   target=bool(x%p) and ((y//p-(x//p)*pow(x%p,-1,p)*(y%p)-(x//p*pow(x%p,-1,p))**2)%p==0)
   assert (val==0)==target
   nzero+=val==0
 # p directions each with p-1 nonzero x and p y intersections.
 assert nzero==p*p*(p-1)
 print('curve equality outside x=0',p,nzero,'top x multiplicity',p-1)
 for h,b in [(0,p-1),(1,p),(2,p)]:assert b*(q-p-h-p+b-1)>(2*p-1)*2*(p+1+h)
# Counterprobe: for p=7,h=2 and only six planar Baer cosets the stated Bezout inequality does NOT follow.
assert 6*(49-7-2-7+6-1)==228<13*20
print('small block counterprobe 7 hh six: 228 <= 260')
