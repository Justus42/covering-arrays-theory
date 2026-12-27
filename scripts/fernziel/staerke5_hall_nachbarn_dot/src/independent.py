from itertools import product,combinations
import random,json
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
assert len(D)==42
# Independently verify all branch normalization certificates, using literal matrix operations.
def certcheck(original,normalized,cert):
 orig={int(a[0]):list(map(dec,a[5:])) for a in map(lambda l:list(map(int,l.split())),open(original))}
 norm={int(a[0]):list(map(dec,a[5:])) for a in map(lambda l:list(map(int,l.split())),open(normalized))}
 seen=set();count=0
 for line in open(cert):
  i,a,g,r=map(int,line.split());a,g=dec(a),dec(g);S=orig[i]
  assert a in S
  assert mm(mm(inv(g),D[0]),g) in (D[0],sc(D[0],-1))
  assert sorted(mm(mm(inv(g),mm(inv(a),x)),g) for x in S)==norm[r]
  seen.add((i,a));count+=1
 assert seen=={(i,x) for i,S in orig.items() for x in S}
 print('normalization certificates',original,count,'distinct',len(norm))
certcheck('allmarks7.txt','normalized7.txt','normalize-cert.txt')
certcheck('exceptional-marks7.txt','exceptionalwork/exceptional-norm7.txt','exceptionalwork/normalize-cert.txt')
def rank(M):
 a=[list(r) for r in M];k=0
 for j in range(len(a[0])):
  i=next((i for i in range(k,len(a)) if a[i][j]%p),None)
  if i is None:continue
  a[k],a[i]=a[i],a[k];b=pow(a[k][j]%p,-1,p);a[k]=[(x*b)%p for x in a[k]]
  for i in range(k+1,len(a)):
   b=a[i][j];a[i]=[(x-b*y)%p for x,y in zip(a[i],a[k])]
  k+=1
  if k==len(a):break
 return k
def direct(E):
 a,b,d=zip(*E)
 # unknown row x,y,u, equations xD+y-uB=0
 R=[]
 for mats in (d,(I,I,I),tuple(sc(x,-1) for x in b)):
  for k in range(2):R.append([z for X in mats for z in X[2*k:2*k+2]])
 return rank(R)==6
# compare literal rank to extrapolation test, including singular and nonsingular instances.
rng=random.Random(2741)
A=list(map(dec,next(list(map(int,l.split()[5:])) for l in open('allmarks7.txt') if l.split()[1:4]==['3','0','2401'])))
ct=Counter=__import__('collections').Counter()
for _ in range(1500):
 ds=rng.sample(D,3);a=rng.sample(A,3);E=[(x,mm(x,d),d) for x,d in zip(a,ds)]
 ai,bi,di=E[0];aj,bj,dj=E[1];ak,bk,dk=E[2]
 T=mm(sub(bj,bi),inv(sub(dj,di)));U=sub(bi,mm(T,di))
 assert direct(E)==bool(det(sub(ak,add(T,mm(U,inv(dk))))))
 ct[direct(E)]+=1
print('independent block checks',dict(sorted(ct.items())))
assert ct[False] and ct[True]
# Independent actual small positive model for regulus probe.
lines=open('regulus_probe.out').read().splitlines();i=next(i for i,l in enumerate(lines) if l.startswith('partial Hall-H/DD'))
E=[tuple(map(dec,map(int,l.split()))) for l in lines[i+1:]]
assert len(E)==9 and all(a in A and mm(a,d)==b for a,b,d in E)
assert all(all(det(sub(x,y)) for x,y in zip(e,f)) for e,f in combinations(E,2))
assert all(direct(Q) for Q in combinations(E,3))
print('positive partial model direct 6x6',len(E),'triples',len(list(combinations(E,3))))
# Check negative mutation on a bad triple; A,B,D distinct yet DD false.
bad=None
for _ in range(10000):
 ds=rng.sample(D,3);a=rng.sample(A,3);e=[(x,mm(x,d),d) for x,d in zip(a,ds)]
 if all(all(det(sub(x,y)) for x,y in zip(i,j)) for i,j in combinations(e,2)) and not direct(e):bad=e;break
assert bad
print('negative DD witness',[[enc(x) for x in e] for e in bad])
# Direct point evaluation verifies size of singular neighborhoods for ANY target in this spread.
S=[O,*A];hist=__import__('collections').Counter()
for T in F:
 hit=[a for a in S if not det(sub(a,T))]
 assert len(hit)==(1 if T in S else p+1)
 hist[len(hit)]+=1
print('full spread singular neighborhoods',sorted(hist.items()))
