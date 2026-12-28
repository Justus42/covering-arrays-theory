# Direct finite-field experiment: cyclic arc, all tangents, random Baer sections.
import itertools,random,sys,collections
p=int(sys.argv[1]);q=p*p;N=p**6-1;proj=q*q+q+1
# Polynomial arithmetic of Fp[X]/(X^6 + ...), search primitive monic sparse polynomial.
def digits(a,k=6):
 return [(a//p**i)%p for i in range(k)]
def enc(a):return sum((x%p)*p**i for i,x in enumerate(a))
def mul0(a,b,poly):
 aa=digits(a);bb=digits(b);r=[0]*11
 for i,x in enumerate(aa):
  for j,y in enumerate(bb):r[i+j]=(r[i+j]+x*y)%p
 for i in range(10,5,-1):
  t=r[i]
  for j,c in enumerate(poly):r[i-6+j]=(r[i-6+j]-t*c)%p
 return enc(r[:6])
def pow0(a,k,poly):
 z=1
 while k:
  if k&1:z=mul0(z,a,poly)
  a=mul0(a,a,poly);k//=2
 return z
def primes(n):
 out=[];k=2
 while k*k<=n:
  if n%k==0:
   out.append(k)
   while n%k==0:n//=k
  k+=1
 if n>1:out.append(n)
 return out
for poly in itertools.product(range(p),repeat=3):
 if not poly[0]:continue
 poly=list(poly)+[0,0,0]
 if pow0(p,N,poly)==1 and all(pow0(p,N//r,poly)!=1 for r in primes(N)):break
else:raise AssertionError('no primitive polynomial')
# multiply by generator X; primitive test ensures cycle, independently check exhaustive.
ex=[];log=[-1]*(N+1);x=1
for i in range(N):
 assert log[x]<0;ex.append(x);log[x]=i
 a=digits(x);t=a[-1];x=enc([(-t*poly[0])%p]+[(a[i-1]-t*poly[i])%p for i in range(1,6)])
assert x==1 and all(v>=0 for v in log[1:]);
def add(a,b):return enc([x+y for x,y in zip(digits(a),digits(b))])
def mul(a,b):return ex[(log[a]+log[b])%N] if a and b else 0
def power(a,k):return ex[(k*log[a])%N] if a else 0
def traceF(a):return add(add(a,power(a,q)),power(a,q*q))
def traceL(a):return add(add(a,power(a,p)),power(a,p*p))
def pr(a):assert a;return log[a]%proj
K=[ex[i*(p*p+p+1)] for i in range(p*p-p+1)]
assert len(set(map(pr,K)))==len(K)
# E/F trace gives all projective lines a, and intersection with K.
counts=collections.Counter();T=set()
for i in range(proj):
 a=ex[i];s=sum(traceF(mul(a,x))==0 for x in K);counts[s]+=1
 if s==1:T.add(i)
assert max(counts)==2 and len(T)==p**3+1
# independently construct the tangent pencil b*x^(p^3)
L=[ex[i*(p**3+1)] for i in range(p**3-1)]
bs={log[b]%(N//(p-1)):b for b in L if traceL(b)==0};assert len(bs)==p+1
T2={pr(mul(b,power(x,p**3))) for b in bs.values() for x in K};assert T2==T
# projective norm class into PG(2,p), compare tangent quartic criterion (square trace-zero b)
Lproj=N//(p-1);C={log[power(b,2)]%Lproj for b in bs.values()};assert len(C)==p+1
T3={i for i in range(proj) if log[power(ex[i],p**3+1)]%Lproj in C};assert T3==T
# A 3-dimensional Fp-subspace with F-independent basis spans a Baer subplane.
# independence over F verified by distinct normalized points for all projective F coefficient triples.
# For a cheap exact test use determinant via Moore automorphisms of E/F (Vandermonde style).
def detF(v):
 z=0
 for perm in itertools.permutations(range(3)):
  r=1
  for i,j in enumerate(perm):r=mul(r,power(v[j],q**i))
  if sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))%2:r=mul(r,p-1)
  z=add(z,r)
 return z
Fcoeff=[(1,a,b) for a in range(p) for b in range(p)]+[(0,1,a) for a in range(p)]+[(0,0,1)]
def section(v):
 S=set()
 for a,b,c in Fcoeff:
  S.add(pr(add(add(mul(a,v[0]),mul(b,v[1])),mul(c,v[2]))))
 assert len(S)==p*p+p+1
 return S
rng=random.Random(418);results=[];trials=80
# L is an F-basis of E, since L and F linearly disjoint.
basis=(1,ex[p**3+1],ex[2*(p**3+1)])
assert detF(basis)
for v in [basis]+[tuple(rng.randrange(1,N+1) for _ in range(3)) for _ in range(trials)]:
 if not detF(v):continue
 S=section(v);n=len(T&S);assert n<=4*p+1;results.append(n)
# bad control: an F-dependent triple is not a Baer plane
assert detF((1,ex[proj],p))==0
print('p',p,'primitive polynomial lower coefficients',poly,'arc size',len(K),'line intersections',sorted(counts.items()))
print('tangent trace-pencil and norm-conic equal all exact tangent lines:',len(T))
print('Baer sections',len(results),'tangent counts min/max',min(results),max(results),'bound',4*p+1,'dependent-basis mutation rejected')
# conic bound check by actual projective enumeration for sample conics through Vinf in two Baer planes.
# Fq arithmetic: use actual F subfield of E. normalize coefficient triples in F.
F=[0]+[ex[proj*i] for i in range(q-1)];theta=next(z for z in F[1:] if power(z,p)==mul(p-1,z));assert theta not in range(p)
def div(a,b):return mul(a,power(b,q-2))
def normalize(v):
 z=next(t for t in v if t);return tuple(div(t,z) for t in v)
P=[(a,b,1) for a in F for b in F]+[(1,a,0) for a in F]+[(0,1,0)]
real=[(a,b,1) for a in range(p) for b in range(p)]+[(1,a,0) for a in range(p)]+[(0,1,0)]
planes=[set(real),{normalize((a,mul(theta,b),c)) for a,b,c in real}]
lines=[set(real),{normalize((a,div(b,theta),c)) for a,b,c in real}]
def dot(a,b):return add(add(mul(a[0],b[0]),mul(a[1],b[1])),mul(a[2],b[2]))
# c=m^2 parameter graph transformed by random collineations fixing Vinf
for k in range(20):
 f=[rng.choice(F) for _ in range(3)];a,b,c=f
 if not a:a=1
 C={(m,add(add(mul(a,power(m,2)),mul(b,m)),c),1) for m in F}|{(0,1,0)}
 # choose plane in which nonreal polynomial coefficients guarantee not defined over Fp
 j=next(j for j,scale in enumerate([1,theta]) if any(div(x,scale) not in range(p) for x in (a,b,c)))
 cin=len(C&planes[j]);assert cin<=4
 t=s=0
 for line in lines[j]:
  v=sum(dot(line,z)==0 for z in C)
  t+=v==1;s+=v==2
 assert t<=4 and 2*s+t==q+1+p*cin
print('conics: 20 exact counts 2S+T=q+1+pN, T<=4')
# Hermitian Veronese rank in a concrete F-basis of E.
coord={pr(add(add(mul(v[0],basis[0]),mul(v[1],basis[1])),mul(v[2],basis[2]))):v for v in [(1,a,b) for a in F for b in F]+[(0,1,a) for a in F]+[(0,0,1)]}
assert len(coord)==proj
Freal={add(a,mul(theta,b)):(a,b) for a in range(p) for b in range(p)}
def hrow(v):
 return [power(x,p+1) for x in v]+[t for i,j in [(0,1),(0,2),(1,2)] for t in Freal[mul(v[i],power(v[j],p))]]
def rankp(rows):
 A=[list(r) for r in rows];n=0
 for k in range(len(A[0])):
  z=next((i for i in range(n,len(A)) if A[i][k]%p),None)
  if z is None:continue
  A[n],A[z]=A[z],A[n];c=pow(A[n][k],-1,p);A[n]=[c*x%p for x in A[n]]
  for i in range(n+1,len(A)):
   c=A[i][k];A[i]=[(x-c*y)%p for x,y in zip(A[i],A[n])]
  n+=1
 return n
rows=[hrow(coord[pr(x)]) for x in K];r=rankp(rows);assert r==7
external=next(i for i in coord if i not in set(map(pr,K)))
assert rankp(rows+[hrow(coord[external])])==8
print('cyclic Hermitian Veronese rank 7; adding an external point raises to 8')
