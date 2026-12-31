#!/usr/bin/env python3
"""Independent rank and field checks; no spread catalogue."""
from itertools import product,combinations
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import second as s

def run(p,red,res,marks):
 s.init(p)
 q=p*p;N=s.N
 def encode(a):return s.enc(a)
 def rank(m):return s.rank(m)
 F=[];rows=[]
 for l in open(red):
  a=l.split()
  if not a:continue
  if a[0]=='F':F.append(set(map(int,a[2:])))
  else:rows.append((int(a[0]),int(a[1]),tuple(map(int,a[3:]))))
 # Independent construction of all field generators from a^2+bc=N,
 # without walking GL_2 or using the C++ standard generator enumeration.
 F2=set();I=(1,0,0,1)
 for a,b,c in product(range(p),repeat=3):
  if (a*a+b*c-N)%p:continue
  T=(a,b,c,-a%p)
  assert s.mul(T,T)==(N,0,0,N)
  F2.add(frozenset(encode(tuple((u*x+v*y)%p for x,y in zip(I,T))) for u,v in product(range(p),repeat=2) if u or v))
 assert set(map(frozenset,F))==F2 and len(F)==p*(p-1)//2
 print('independent trace-zero field audit',p,len(F))
 # Every norm-class set with <=2 switches is scaling equivalent to a listed type.
 def fm(t,u):
  a,b=t; c,d=u;return ((a*c+N*b*d)%p,(a*d+b*c)%p)
 def nm(t):return (t[0]*t[0]-N*t[1]*t[1])%p
 units=list(range(1,p));primitive=next(x for x in units if len({pow(x,k,p) for k in range(p-1)})==p-1)
 types=[set(),{1}]+[{1,pow(primitive,d,p)} for d in range(1,(p-1)//2+1)]
 if p==7:types += [{1,2,3},{1,2,4},{1,2,5},{1,2,6}]
 for r in range(4 if p==7 else 3):
  for U in combinations(units,r):
   assert any({a*x%p for x in U} in types for a in units)
 print('all switched norm sets covered',sum(1 for r in range(4 if p==7 else 3) for _ in combinations(units,r)))
 def line(f,sw):
  if f==q:return ((0,0,1,0),(0,0,0,1))
  a,b=f%p,f//p; e=-1 if nm((a,b)) in sw else 1
  return ((1,0,a,b),(0,1,e*N*b%p,e*a%p))
 def to_chart(P,Q,L):
  # Literal row reduction on the ordered 4-basis, independently solve
  # coordinates of two columns of L and invert the source projection.
  A=[list(v) for v in zip(*(P+Q))]; aug=[a+list(b) for a,b in zip(A,zip(*L))]
  for j in range(4):
   k=next(k for k in range(j,4) if aug[k][j]%p)
   aug[j],aug[k]=aug[k],aug[j]; t=pow(aug[j][j],-1,p);aug[j]=[t*x%p for x in aug[j]]
   for k in range(4):
    if k==j:continue
    t=aug[k][j];aug[k]=[(x-t*y)%p for x,y in zip(aug[k],aug[j])]
  A=tuple(x for r in aug[:2] for x in r[4:]);B=tuple(x for r in aug[2:] for x in r[4:])
  return encode(s.mul(B,s.inv(A)))
 # Independently generate each extremal local spread, check actual line disjointness
 # by literal Gaussian rank, compare the selected coset with the exact chart.
 cnt=0
 for l in open(marks):
  a=l.split()
  if not a:continue
  if a[0]=='type':sw=set(map(int,a[1:a.index('raw_marks')]));S=[line(f,sw) for f in range(q+1)]
  if a[0]=='max_witness':
   i,j,f,g,m=map(int,a[-5:]);assert i!=j
   assert all(rank(a+b)==4 for a,b in combinations(S,2))
   cnt+=len(S)*(len(S)-1)//2
   C={to_chart(S[i],S[j],L) for k,L in enumerate(S) if k not in (i,j)}
   P={encode(s.mul(s.mul(s.dec(x),s.dec(m)),s.dec(y))) for x in F[f] for y in F[g]}
  if a[0]=='slopes':assert sorted(C&P)==list(map(int,a[1:]))
 print('literal spread pair checks and exact chart/coset comparison',p,cnt)
 # Every positive DD completion is checked independently via Gaussian rank,
 # rather than the relative-determinant test. A,B are actual matrix fields.
 positives=0
 for l in open(res):
  if not l.startswith('survivor '):continue
  a=l.split();n=int(a[1]);h=int(a[3]); H,cap,S=rows[n-1];assert h==H
  records=[tuple(map(int,t)) for t in re.findall(r'\((\d+),(\d+),(\d+)\)',l)]
  pts=[]
  for a,b,c in records:
   assert a in F[0] and b in F[h] and c in S
   A,B=s.dec(a),s.dec(b);assert encode(s.mul(B,s.inv(A)))==c
   pts.append((A,B,c))
  n=s.literal(pts);positives+=1
  print('literal positive incompatible partial normalform',p,'spaces',n,'DD triples',n*(n-1)*(n-2)//6)
 print('literal positive count',positives)
 # Full regular q-point pseudo-arc. This exact compatible case must NOT
 # be thrown into the nondegenerate product search.
 def kline(a):
  t,b=a; m=fm(a,a); v=(1,0,t,b,m[0],m[1]); th=(0,1,b*N%p,t,m[1]*N%p,m[0]);return (v,th)
 B=[kline((i%p,i//p)) for i in range(q)];n=0
 for t in combinations(B,3):
  assert rank(sum(t,()))==6;n+=1
 # Same field product collapses to a field; exactly q-1 not (p-1)(p+1)^2.
 assert len({encode(s.mul(s.dec(a),s.dec(b))) for a in F[0] for b in F[0]})==q-1
 print('full compatible regular control',p,'stars',q,'literal DD triples',n)

if __name__=='__main__':run(int(sys.argv[1]),*sys.argv[2:])
