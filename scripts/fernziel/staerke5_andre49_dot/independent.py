"""Independent completeness and extension test: pair-index masks, analytic intersections,
queue-style compatibility deletion, ordinary triple intersection by scalar equations."""
from audit import *
from collections import defaultdict
from functools import lru_cache
import ast
def orbit_reps():
 return [INF,0]+[next(m for m in range(1,Q)if norm[m]==c)for c in range(1,7)]
def conic(m,l):
 if l==INF:return M[m][m]
 return I[sub(m,l)]
@lru_cache(None)
def crossord(m,c,j,d):
 if m==INF:x=c;y=A[M[j][x]][d]
 elif j==INF:x=d;y=A[M[m][x]][c]
 else:x=div(sub(d,c),sub(m,j));y=A[M[m][x]][c]
 return x*Q+y
def build(C,lam):
 B=tuple(m for m in range(1,Q)if norm[m] in C and m!=lam)
 J=tuple(m for m in range(Q+1)if m==INF or norm[m] not in C)
 dic={m:0 for m in B};masks={j:[0]*Q for j in J};allmask=0
 for i,(m,j) in enumerate(combinations(B,2)):
  u=div(sub(conic(j,lam),conic(m,lam)),sub(m,j))
  y=A[M[m][u]][conic(m,lam)];z=F[u]*Q+y
  bit=1<<i;allmask|=bit;dic[m]|=bit;dic[j]|=bit
  for s in J:masks[s][value(s,z)]|=bit
 return B,J,dic,masks,allmask
def solve(B,C,lam,H,J,dic,masks,allmask):
 if lam!=INF and norm[lam] in C and lam not in H:return 'pole'
 keep=allmask
 for m in H:
  if m in dic:keep&=~dic[m]
 ds={j:{c for c in range(Q)if not b[c]&keep}for j,b in masks.items()if j not in H}
 if any(not s for s in ds.values()):return 'empty'
 BB=tuple(m for m in B if m not in H)
 @lru_cache(None)
 def onbaer(z):
  x,y=divmod(z,Q)
  return any(y==A[M[m][F[x]]][conic(m,lam)]for m in BB)
 @lru_cache(None)
 def compatible(m,c,j,d):return not onbaer(crossord(m,c,j,d))
 nodes=0
 def rec(dom,chosen,pairs):
  nonlocal nodes
  nodes+=1
  if nodes>1000000:raise OverflowError
  if not dom:return True
  # ordinary triple freedom: no new line through existing ordinary pair intersections
  dom={m:{c for c in cs if all(value(m,z)!=c for z in pairs) and all(compatible(m,c,j,d)for j,d in chosen)}for m,cs in dom.items()}
  if any(not cs for cs in dom.values()):return False
  todo=[(m,j)for m in dom for j in dom if m!=j]
  while todo:
   m,j=todo.pop()
   cnew={c for c in dom[m]if any(compatible(m,c,j,d)for d in dom[j])}
   if not cnew:return False
   if len(cnew)!=len(dom[m]):
    dom[m]=cnew
    todo.extend((k,m)for k in dom if k not in (j,m))
  m=min(dom,key=lambda j:(len(dom[j]),j));rest={j:cs for j,cs in dom.items()if j!=m}
  for c in sorted(dom[m]):
   pp=[crossord(m,c,j,d)for j,d in chosen]
   if rec(rest,chosen+[(m,c)],pairs+pp):return True
  return False
 try:return 'pass' if rec(ds,[],[]) else 'excluded'
 except OverflowError:return 'cap'
def main():
 expected={}
 for line in open('conics.txt'):
  if line.startswith('CONICS '):
   left,right=line.split(' total ',1)
   expected[left]=dict(ast.literal_eval(right.split(' nodes ',1)[0]))
 allhist=Counter()
 for base in TYPES:
  for flip in (0,1):
   C=tuple(c for c in range(1,7)if c not in base)if flip else base
   for lam in orbit_reps():
    B,J,dic,masks,allmask=build(C,lam)
    hist=Counter(solve(B,C,lam,H,J,dic,masks,allmask)for H in combinations(range(Q+1),2))
    key=f'CONICS {base} {flip} replaced {C} pole {lam}'
    assert dict(hist)==expected.pop(key),(key,hist)
    print('INDEPENDENT',key,sorted(hist.items()),flush=True)
    allhist.update(hist)
 assert not expected
 print('INDEPENDENT TOTAL',sorted(allhist.items()))
if __name__=='__main__':main()
