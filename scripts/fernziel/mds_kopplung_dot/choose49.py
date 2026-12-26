from itertools import product
p=7
S=[tuple(map(int,l.split()[1:])) for l in open('work/andre49.in').read().splitlines()[1:]]
def add(a,b,m=1):return tuple((a[i]+m*b[i])%p for i in range(4))
def mm(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%p for i in range(2) for j in range(2))
def det(a):return (a[0]*a[3]-a[1]*a[2])%p
def inv(a):return tuple(x*pow(det(a),-1,p)%p for x in (a[3],-a[1],-a[2],a[0]))
C=[(0,0,0,0),(0,0,0,0),(1,0,0,1)]
cand=[]
for v in product(range(p),repeat=4):
 if all(det(add(v,add(C[i],mm(mm(add(C[j],C[i],-1),inv(add(S[j],S[i],-1))),add(S[3],S[i],-1))),-1)) for i,j in [(0,1),(0,2),(1,2)]):
  if all(det(add(v,w,-1)) for w in cand):cand.append(v)
 if len(cand)==4:break
print(*[sum(x*p**(3-i) for i,x in enumerate(v)) for v in cand])
