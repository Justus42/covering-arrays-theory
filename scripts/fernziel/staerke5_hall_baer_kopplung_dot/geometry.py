from itertools import combinations
from math import comb
import random

def rank(mat,p):
 a=[list(v) for v in mat];r=0
 if not a:return 0
 for j in range(len(a[0])):
  ks=[k for k in range(r,len(a)) if a[k][j]%p]
  if not ks:continue
  k=ks[0];a[r],a[k]=a[k],a[r];a[r]=[(v*pow(a[r][j]%p,-1,p))%p for v in a[r]]
  for k in range(len(a)):
   if k==r:continue
   c=a[k][j]%p;a[k]=[(v-c*w)%p for v,w in zip(a[k],a[r])]
  r+=1
 return r

def projective2(p):return [(1,x) for x in range(p)]+[(0,1)]
def dot(x,y,p):return sum(a*b for a,b in zip(x,y))%p

def cap_test(p,r,seed):
 rng=random.Random(seed);ls=projective2(p)[:r]
 while True:
  aa=[(rng.randrange(p),rng.randrange(p)) for _ in ls]
  S=[l+a for l,a in zip(ls,aa)]
  if rank(S,p)==4 and all(rank([S[i] for i in I],p)==3 for I in combinations(range(r),3)):break
 def ell(l,z):return ((l[0]*z[0]+l[1]*z[2])%p,(l[0]*z[1]+l[1]*z[3])%p)
 # affine point z is two real rows. Exact Baer membership and holes (arbitrary artificial holes).
 from itertools import product
 pts=list(product(range(p),repeat=4));C=[set(z for z in pts if ell(l,z)==a) for l,a in zip(ls,aa)]
 assert all(len(x)==p*p for x in C)
 assert all(len(C[i]&C[j])==1 for i,j in combinations(range(r),2))
 holes=[set(sorted(C[i]-set.union(*(C[j] for j in range(r) if j!=i)))[:2]) for i in range(r)]
 assert all(len(v)==2 for v in holes)
 # Projected ordinary real lines; a plane corresponds to a nonzero v and b=(b0,b1) in F_p².
 planes=0;trip=0;hist={};loads=[[0]*2 for i in range(r)];counts=[[0]*2 for i in range(r)];dbl=[0]*r
 for v in projective2(p):
  for b in product(range(p),repeat=2):
   I=[i for i in range(r) if (dot(v,aa[i],p)-dot(ls[i],b,p))%p==0];k=len(I)
   if k<3:continue
   # direct incidence count on the affine line v(z)=(b0,b1)
   line={z for z in pts if (dot(v,z[:2],p),dot(v,z[2:],p))==b}
   for i in range(r): assert len(line&C[i])==(p if i in I else 0)
   union_count={z:sum(z in C[i] for i in I) for z in line}
   hits=0
   for i in I:
    singly={z for z in line&C[i] if union_count[z]==1}
    assert len(singly)==p-k+1
    hs=sorted(holes[i]);num=sum(z in line for z in hs);hits+=num
    for a,z in enumerate(hs):
     if z in line:loads[i][a]+=k-1;counts[i][a]+=1
    if num==2:dbl[i]+=1
    assert len(singly-holes[i])==p-k+1-num
   planes+=1;trip+=comb(k,3);hist[k]=hist.get(k,0)+1
 assert trip==comb(r,3)
 assert max(max(x) for x in loads)<=r-1 and max(max(x) for x in counts)<=(r-1)//2 and max(dbl)<=1
 # These are genuine nonplanar Baer caps, not full Hall-arc witnesses.
 print('cap',p,r,'planes',planes,'hist',sorted(hist.items()),'triples',trip,'max hole weighted',max(max(x) for x in loads),'max both',max(dbl))

for p,r,seed in [(7,6,1),(7,8,2),(11,12,3)]:cap_test(p,r,seed)
# Two candidate scalar families with distinct hidden tangent directions can have rank 8,
# hence requiring a common tangent (or third family) is indispensable.
for p in (7,11,13):
 t=list(range(1,5));same=[[1,x,x*x,2*x*x+3*x+1] for x in t];different=[[1,x,x*x,pow(x,-1,p)] for x in t]
 assert rank(same,p)==3 and rank(different,p)==4
 print('two-channel rank',p,2*rank(same,p),2*rank(different,p))
# arithmetic margins for the uniform proof, including extension to composite s.
for s in (17,19,25,27,81,125):
 for h in range(3):
  r=s-1+h;t=s+1+h;L=2*t-1-(1-h%2)
  assert all(k*(s-k-1)>L for k in range(3,s-3))
  assert (s-4)*(s+9)<3*r*(r-1) and 3*comb(s-3,2)>s+9
 print('uniform',s,'all h')
