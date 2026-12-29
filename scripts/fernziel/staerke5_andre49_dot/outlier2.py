"""One exceptional switched offset in small K=2 group; exact same necessary test,
parallel by pole. Set JOBS=1 for serial repeat."""
from independent import *
import math,os
from concurrent.futures import ProcessPoolExecutor
def one(job):
 base,lam=job;C=base;B0=[m for m in range(1,Q)if norm[m] in C]
 B,J,dic,masks,allmask=build(C,lam)
 hist=Counter();rest=[]
 for b in (1,2,3):
  hi=3-b
  for R in combinations(B0,b):
   if lam in B0 and lam not in R:
    hist['pole']+=math.comb(len(J),hi);continue
   keep=allmask
   for m in R:
    if m in dic:keep&=~dic[m]
   empty=tuple(j for j,bs in masks.items()if all(x&keep for x in bs))
   if len(empty)>hi:
    hist['empty']+=math.comb(len(J),hi);continue
   J0=[j for j in J if j not in empty]
   hist['empty']+=math.comb(len(J),hi)-math.comb(len(J0),hi-len(empty))
   for G in combinations(J0,hi-len(empty)):
    H=tuple(sorted(R+empty+G))
    k=solve(B,C,lam,H,J,dic,masks,allmask)
    hist[k]+=1
    if k in ('pass','cap'):rest.append(('REST',base,lam,R,tuple(sorted(empty+G)),k))
 expected=sum(math.comb(len(B0),b)*math.comb(len(J),3-b)for b in (1,2,3))
 assert sum(hist.values())==expected
 return rest,(base,lam,sorted(hist.items()))
if __name__=='__main__':
 jobs=[(base,lam)for base in TYPES if len(base)==2 for lam in orbit_reps()]
 with ProcessPoolExecutor(max_workers=int(os.environ.get('JOBS','4')))as pool:
  for rest,row in pool.map(one,jobs):
   for r in rest:print(*r,flush=True)
   print('SMALL',*row,flush=True)
