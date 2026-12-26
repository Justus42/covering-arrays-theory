from itertools import permutations
from collections import Counter
import sys
p=int(sys.argv[1]) if len(sys.argv)>1 else 7
rows=[r for r in permutations(range(p)) if len({(i+r[i])%p for i in range(p)})==p]
print('rows',len(rows),flush=True)
nf=0; aff=0; example=None; hist=Counter()
def dfs(R,A,B,D):
 global nf,aff,example
 x=len(R)
 if x==p:
  nf+=1
  a=R[1][0]; b=R[0][1]
  linear=all(R[i][j]==(a*i+b*j)%p for i in range(p) for j in range(p))
  aff+=linear
  if not linear and example is None: example=tuple(R); print('nonlinear',example,flush=True)
  hist[sum(1 for r in R if all((r[i]-r[0])%p==i*(r[1]-r[0])%p for i in range(p)))]+=1
  return
 for r in rows:
  if x==0 and r[0]!=0:continue
  ar=[1<<r[y] for y in range(p)]
  br=[1<<((x+y+r[y])%p) for y in range(p)]
  if any(A[y]&ar[y] or B[y]&br[y] or D[(x+y)%p]&ar[y] for y in range(p)):continue
  dfs(R+[r],[A[y]|ar[y] for y in range(p)],[B[y]|br[y] for y in range(p)],[D[z]|ar[(z-x)%p] for z in range(p)])
dfs([], [0]*p,[0]*p,[0]*p)
print(nf,aff,hist,example)
