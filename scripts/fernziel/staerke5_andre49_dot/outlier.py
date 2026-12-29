"""One exceptional switched offset: necessary test deleting exceptional line.
All presentations with >=3 switched norm classes. No claim for K=2 small group."""
from independent import *
import math
for base in TYPES:
 for flip in (0,1):
  C=tuple(c for c in range(1,7)if c not in base)if flip else base
  if len(C)<3:continue
  B0=[m for m in range(1,Q)if norm[m] in C]
  for lam in orbit_reps():
   B,J,dic,masks,allmask=build(C,lam)
   hist=Counter()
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
      if k in ('pass','cap'):print('OUTLIER REST',base,flip,lam,'removed',R,'hiddenI',tuple(sorted(empty+G)),k,flush=True)
   expected=sum(math.comb(len(B0),b)*math.comb(len(J),3-b)for b in (1,2,3))
   assert sum(hist.values())==expected
   print('OUTLIER',base,flip,lam,sorted(hist.items()),flush=True)
