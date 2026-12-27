from itertools import product,combinations
import random
p=7
def mat(a,b,c,d):return tuple(x%p for x in (a,b,c,d))
I=mat(1,0,0,1);O=(0,0,0,0)
def add(a,b):return tuple((x+y)%p for x,y in zip(a,b))
def sc(a,t):return tuple(x*t%p for x in a)
def sub(a,b):return add(a,sc(b,-1))
def mm(x,y):
 a,b,c,d=x;e,f,g,h=y
 return mat(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def det(x):a,b,c,d=x;return (a*d-b*c)%p
def inv(x):a,b,c,d=x;return sc(mat(d,-b,-c,a),pow(det(x),-1,p))
def tr(x):return (x[0]+x[3])%p
def dec(x):return tuple((x//p**j)%p for j in (3,2,1,0))
def enc(x):return sum(x[j]*p**(3-j) for j in range(4))
F=[mat(*x) for x in product(range(p),repeat=4)]
mu=pow(3,-1,p);rho=-mu%p
D=[x for x in F if tr(x)==0 and det(x)==rho]
S=next(list(map(dec,map(int,l.split()[5:]))) for l in open('allmarks7.txt') if l.split()[1:4]==['3','0','2401'])
# graph at infinity is represented by None; regular field subspace through a,b,c:
# coordinate change with zero=a, infinity=b: (x,y)=(u+v,uA+vB).
# normalized graph w = (X-a)(b-X)^-1? row multiplication:
# y = x C -> u(C-a)+v(C-b)=0 -> v=u(C-a)(b-C)^-1.
def reg(a,b,c):
 M=mm(sub(c,a),inv(sub(b,c)))
 out=[None] if False else [a,b]
 for l in range(1,p):
  T=sc(M,l)
  J=add(I,T)
  X=add(a,mm(T,b))
  if det(J):out.append(mm(inv(J),X))
  elif J==O:out.append(None)
  else:out.append(('nongraph',J,X))
 return out
def dd(e,f,g):
 a,b,d=e;A,B,D=f;x,y,z=g
 return det(sub(sub(y,b),mm(mm(sub(B,b),inv(sub(D,d))),sub(z,d))))!=0
def pairok(e,f):
 a,b,d=e;A,B,D=f
 return det(sub(a,A)) and det(sub(b,B)) and det(sub(d,D))
rng=random.Random(274)
found=None
for _ in range(20000):
 a,b,c=rng.sample(S,3);R=reg(a,b,c);missing=[x for x in R if x is not None and x not in S and x!=O]
 if not missing:continue
 ds=rng.sample(D,3);es=[(x,mm(x,d),d) for x,d in zip([a,b,c],ds)]
 if all(pairok(e,f) for e,f in combinations(es,2)) and dd(*es):
  found=es,missing[0],R;break
assert found
E,m,R=found
# Extend greedily to the longest found extension, all actual A rights in same André plane.
for _ in range(100):
 opts=[(a,mm(a,d),d) for a in S for d in D if all(pairok((a,mm(a,d),d),e) for e in E)]
 rng.shuffle(opts)
 z=next((x for x in opts if all(dd(e,f,x) for e,f in combinations(E,2))),None)
 if z is None:break
 E.append(z)
print('p',p,'two switches N=1,2; fixed graph spread count',len(S))
print('regulus triple A',*[enc(e[0]) for e in E[:3]],'missing',m if len(m)!=4 else enc(m))
print('regulus',*[None if x is None else enc(x) if len(x)==4 else x for x in R])
print('partial Hall-H/DD witness size',len(E))
for a,b,d in E:print(enc(a),enc(b),enc(d))
assert all(mm(a,d)==b and tr(d)==0 and det(d)==rho for a,b,d in E)
assert all(pairok(e,f) for e,f in combinations(E,2))
assert all(dd(e,f,g) for e,f,g in combinations(E,3))
