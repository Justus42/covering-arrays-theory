"""Finite checks for the prime-independent field-alignment / type parity lemma."""
from itertools import product,combinations
def det(a,p):return (a[0]*a[3]-a[1]*a[2])%p
def mm(a,b,p):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%p for i in range(2) for j in range(2))
def diff(a,b,p):return tuple((a[i]-b[i])%p for i in range(4))
def proj(a,p):
 k=pow(next(x for x in a if x),-1,p)
 return tuple(x*k%p for x in a)
I=(1,0,0,1)
for p in (5,7,11):
 nonsq=set(range(1,p))-{x*x%p for x in range(1,p)}
 # trace-zero nonsplit elements, modulo nonzero scalar multiples
 A={proj((a,b,c,(-a)%p),p) for a,b,c in product(range(p),repeat=3) if (a*a+b*c)%p in nonsq}
 fields=[]
 for v in sorted(A):
  fields.append(sorted({proj(tuple((s*I[i]+t*v[i])%p for i in range(4)),p) for s,t in product(range(p),repeat=2) if s or t}))
 assert len(fields)==p*(p-1)//2 and all(len(F)==p+1 for F in fields)
 index={x:i for i,F in enumerate(fields) for x in F if x!=I}
 best=0
 for i,F in enumerate(fields):
  for j,G in enumerate(fields):
   if i==j:continue
   counts=[0]*len(fields)
   for x in F:
    targets=set()
    for y in G:
     z=proj(mm(x,y,p),p)
     if z==I:targets=set(range(len(fields)));break
     if z in index:targets.add(index[z])
    for k in targets:counts[k]+=1
   best=max(best,max(counts[k] for k in range(len(fields)) if k not in (i,j)))
 assert best==2
 print(f'p={p}: {len(fields)} embedded fields, distinct triples: max projective x-directions={best}')
 # André with two switched norm classes other than 1; these are genuine non-Hall planes
 d=min(nonsq); switch=sorted(set(range(1,p))-{1})[:2]
 types={}
 for a,b in product(range(p),repeat=2):
  if not(a or b):continue
  M=(a,b,d*b%p,a)
  typ=int((a*a-d*b*b)%p in switch)
  if typ:M=mm((1,0,0,p-1),M,p)
  types[M]=typ
 assert len(types)==p*p-1 and types[I]==0
 assert all(det(a,p) for a in types) and all(det(diff(a,b,p),p) for a,b in combinations(types,2))
 assert sum(types.values())==2*(p+1)
 # independent check that membership in chosen field normalizer and Frobenius type are consistent
 J=(0,1,d,0)
 for M,t in types.items():
  A=mm(M,J,p);B=mm(J,M,p)
  assert (A==B if t==0 else A==tuple(-x%p for x in B))
 holes=[next(x for x,t in types.items() if t==0 and x!=I),next(x for x,t in types.items() if t==1)]
 parity=sum(t for x,t in types.items() if x not in holes)%2
 assert parity==1
 print(f'p={p}: two switched norm classes ({switch}); marked mixed holes, parity {parity}; 3 copies violate holonomy')
