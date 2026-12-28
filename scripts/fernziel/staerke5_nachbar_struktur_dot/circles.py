from itertools import combinations
from collections import Counter
import sys
p=int(sys.argv[1]) if len(sys.argv)>1 else 7
q=p*p
n=next(i for i in range(1,p) if pow(i,(p-1)//2,p)==p-1)
def add(a,b):return (a%p+b%p)%p+p*((a//p+b//p)%p)
def neg(a):return (-a%p)+p*(-(a//p)%p)
def mul(a,b):return (a%p*(b%p)+n*(a//p)*(b//p))%p+p*((a%p*(b//p)+(a//p)*(b%p))%p)
def power(a,k):
 r=1
 while k:
  if k&1:r=mul(r,a)
  a=mul(a,a);k//=2
 return r
def inv(a):assert a;return power(a,q-2)
def div(a,b):return mul(a,inv(b))
g=next(i for i in range(2,q) if len({power(i,k) for k in range(q-1)})==q-1)
classes={mul(power(g,t),s):t for t in range(p+1) for s in range(1,p)}
def vec(m):return (1,m) if m<q else (0,1)
def scale(s,v):return tuple(mul(s,x) for x in v)
def plus(v,w):return tuple(add(a,b) for a,b in zip(v,w))
def det(v,w):return add(mul(v[0],w[1]),neg(mul(v[1],w[0])))
def circle(a,b,c):
 v,w,z=vec(a),vec(b),vec(c);d=det(v,w)
 v=scale(div(det(z,w),d),v);w=scale(div(det(vec(a),z),d),w)
 rec={}
 for t in range(p+1):
  x,y=plus(v,scale(t,w)) if t<p else w
  m=div(y,x) if x else q;rec[m]=classes[x or y]
 assert len(rec)==p+1
 # choose phase zero on least point; renormalization only
 z=rec[min(rec)];return tuple(sorted((m,(s-z)%(p+1)) for m,s in rec.items()))
def make():
 circles={}
 for a,b,c in combinations(range(q+1),3):
  rec=circle(a,b,c);key=tuple(m for m,s in rec)
  if key in circles:assert circles[key]==rec
  else:circles[key]=rec
 assert len(circles)==p*(p*p+1)
 return list(circles.values())
if __name__=='__main__':
 cs=make();print('p',p,'circles',len(cs),'generator',g,'n',n)
 for i,c in enumerate(cs):print(i,sum(1<<m for m,s in c),*sum(([m,s] for m,s in c),[]))
