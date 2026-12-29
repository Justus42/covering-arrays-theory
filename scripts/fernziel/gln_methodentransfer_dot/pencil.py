import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from itertools import product
from collections import Counter
from core import rank
from random import Random

def rankp(rows,p):
 a=[list(r) for r in rows]; n=len(a[0]) if a else 0; r=0
 for j in range(n):
  i=next((i for i in range(r,len(a)) if a[i][j]%p),None)
  if i is None:continue
  a[i],a[r]=a[r],a[i]; c=pow(a[r][j]%p,-1,p);a[r]=[(x*c)%p for x in a[r]]
  for i in range(r+1,len(a)):
   c=a[i][j]%p
   if c:a[i]=[(x-c*y)%p for x,y in zip(a[i],a[r])]
  r+=1
 return r

def probe(A,B,r,p):
 m,n=len(A),len(A[0]);e=rankp(B[r:],p);ep=rankp([row[r:] for row in B],p);d=rankp([row[r:] for row in B[r:]],p)
 vals=[rankp([[(x+t*y)%p for x,y in zip(row,arow)]for row,arow in zip(B,A)],p)for t in range(p)]
 # finite-pencil bound including rank drops and both quotient dimensions
 l=sum(max(0,r-z+d)for z in vals); assert l<=r+d-max(e,ep),(A,B,l,r,d,e,ep,vals)
 # exact doubled nilpotent probe
 top=[a+b for a,b in zip(A,B)];bot=[[0]*n+a for a in A]
 assert rankp(top+bot,p)==2*r+d
 if all(z<=r for z in vals) and d*p==r and d:
  assert all(z==r for z in vals) and e==ep==d
 return d,tuple(vals),e,ep
for n,r in [(3,2),(4,2),(4,3)]:
 A=[[int(i==j and i<r)for j in range(n)]for i in range(n)]; am=sum(1<<(i*n+i)for i in range(r)); H=Counter()
 for v in range(1<<(n*n)):
  R=lambda b:[(b>>(i*n))&((1<<n)-1)for i in range(n)]
  B=R(v); rr=(rank(B),rank(R(v^am)));d=rank([x>>r for x in B[r:]]);e=rank(B[r:]);ep=rank([x>>r for x in B]);l=sum(max(0,r-x+d)for x in rr)
  assert l<=r+d-max(e,ep)
  if max(rr)<=r:
   H[d]+=1
   if d==r//2 and r==2 and d:assert rr==(2,2) and e==ep==1
 print('F2 all',n,r,dict(sorted(H.items())))
# independent prime mod test with full finite rank pencils, arbitrary B (not only bounded).
rng=Random(2026)
for p in (2,3,5,7):
 for r in range(1,5):
  n=r+2;A=[[int(i==j and i<r) for j in range(n)]for i in range(n)]
  for _ in range(150):
   B=[[rng.randrange(p) for j in range(n)]for i in range(n)];probe(A,B,r,p)
 # equality construction: r=p, delta=1
 r=p;n=p+1;A=[[int(i==j and i<r) for j in range(n)]for i in range(n)];B=[[(i if i<r else 1) if i==j else 0 for j in range(n)]for i in range(n)]
 print('sharp pencil F',p,probe(A,B,r,p))
print('2400 random exact probes and nilpotent-block rank identities OK')
# F2 exceptional rank-two extension: 3x4 and 4x4; compare complete rank tests
for m,n in ((3,3),(3,4),(4,3),(4,4)):
 A=(1<<0)|(1<<(n+1));B=(1<<0)|(1<<(2*n+2));D=(0,A,B,A^B)
 def rs(x):return [(x>>(i*n))&((1<<n)-1)for i in range(m)]
 keep=[x for x in range(1<<(m*n)) if all(rank(rs(x^d))<=2 for d in D)]
 assert len(keep)==104
 assert all(not any((x>>(i*n+j))&1 for i in range(m)for j in range(n)if i>=3 or j>=3) for x in keep)
 print('exceptional',m,n,'all extensions',len(keep),'outside 3x3',0)
 if (m,n)==(3,3):
  C=set(keep);P=frozenset(D);seen={P};todo=[P];maxs=[]
  while todo:
   S=todo.pop();added=False
   for c in C-S:
    V={x^c for x in S}
    if V<=C:
     T=frozenset(S|V);added=True
     if T not in seen:seen.add(T);todo.append(T)
   if not added:maxs.append(S)
  print('spaces by dim',sorted(Counter(len(s).bit_length()-1 for s in seen).items()))
  print('maxima (dim,#rank1,#rank2)', sorted(Counter((len(s).bit_length()-1,sum(rank(rs(x))==1 for x in s),sum(rank(rs(x))==2 for x in s))for s in maxs).items()))
  assert max(map(len,maxs))==32
# Actual 79er negative control: no nontrivial upper rank 2 for full aligned transporter.
from core import load,aligned,span,full_check
m,terms=load('pappus79.json');R=full_check(m,terms);H=aligned(m,terms)
hr=Counter(rank((x>>(i*m))&((1<<m)-1)for i in range(3))for x in span(H));assert len(R)==79 and hr=={0:1,3:31};print('actual binary 79er: product span',len(R),'aligned H dim',len(H),'ranks',dict(sorted(hr.items())))
# Complete small residual classification, normalized by one nonzero rank-2 map.
A=17;rs=lambda x:[x&7,x>>3&7,x>>6&7];RR={x for x in range(512)if rank(rs(x))<=2};C=RR&{x^A for x in RR};P=frozenset((0,A));todo=[P];seen={P};M=[]
while todo:
 S=todo.pop();added=False
 for x in C-S:
  if x!=min(x^y for y in S):continue
  T={x^y for y in S}
  if T<=C:
   added=True;TT=frozenset(S|T)
   if TT not in seen:seen.add(TT);todo.append(TT)
 if not added:M.append(S)
print('all normalized 3x3 spaces by dim',sorted(Counter(len(s).bit_length()-1 for s in seen).items()))
print('maximal normalized 3x3 spaces by dim',sorted(Counter(len(s).bit_length()-1 for s in M).items()))
maxrank2=max(len(s).bit_length()-1 for s in seen if all(rank(rs(x))==2 for x in s if x));assert maxrank2==4
for s in M:
 if len(s)<64:continue
 assert len(s)==64
 rows=rank(y for x in s for y in rs(x));cols=rank(sum(((x>>(3*i+j))&1)<<i for i in range(3))for x in s for j in range(3))
 assert sorted((rows,cols))==[2,3]
print('dim >=6 reduced 3x3 impossible; constant rank 2 dim <=4')
