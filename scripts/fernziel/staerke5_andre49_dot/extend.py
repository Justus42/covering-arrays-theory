"""Conic Baer blocks: complete extension test, independent direct incidence."""
from audit import *
from collections import defaultdict
POINTS=range(Q*Q)
# bit masks of all inherited lines, and offset maps
LINE={(m,c):sum(1<<p for p in pts(m,c))for m in range(Q+1)for c in range(Q)}
VAL={m:[value(m,z)for z in POINTS]for m in range(Q+1)}
def bits(mask):
 while mask:
  g=mask&-mask;yield g.bit_length()-1;mask^=g
def extension(C,H,cap=1000000):
 B=[m for m in range(1,Q)if norm[m] in C and m not in H]
 J=[m for m in range(Q+1)if m not in H and (m==INF or norm[m] not in C)]
 one=two=0
 for m in B:
  L=sum(1<<z for z in pts(m,M[m][m],True))
  assert not two&L;two|=one&L;one|=L
 # independent exact no triple filter from actual point sets
 cand={m:tuple(c for c in range(Q)if not LINE[m,c]&two)for m in J}
 alt,_=candidate_masks(C,H,B,[m for m in range(Q+1)if m==INF or norm[m]not in C])
 assert alt==cand
 if any(not v for v in cand.values()):return 'empty',0,0,None
 hit={(m,c):LINE[m,c]&one for m,cs in cand.items()for c in cs}
 # arc consistency on any two inherited lines: neither may meet at a Baer point.
 nodes=0;acs=0
 def dfs(cand,seen,doub,chosen):
  nonlocal nodes,acs
  nodes+=1
  if nodes>cap:raise OverflowError
  if not cand:return chosen
  # prior triples and pair compatibility (fixed Baer incidences) using raw bitsets
  cand={m:tuple(c for c in v if not LINE[m,c]&doub)for m,v in cand.items()}
  if any(not cs for cs in cand.values()):return None
  changed=True
  while changed:
   changed=False
   for m,cs in list(cand.items()):
    nc=tuple(c for c in cs if all(m==j or any(not hit[m,c]&hit[j,d]for d in ds)for j,ds in cand.items()))
    if not nc:return None
    if len(nc)<len(cs):cand[m]=nc;changed=True;acs+=len(cs)-len(nc)
  m=min(cand,key=lambda j:(len(cand[j]),j));C0={j:ds for j,ds in cand.items()if j!=m}
  for c in cand[m]:
   L=LINE[m,c];R=dfs(C0,seen|L,doub|(seen&L),chosen+[(m,c)])
   if R is not None:return R
  return None
 try:R=dfs(cand,one,two,[])
 except OverflowError:return 'cap',nodes,acs,None
 return ('pass' if R is not None else 'excluded'),nodes,acs,R
if __name__=='__main__':
 for C in TYPES:
  hist=defaultdict(Counter)
  for H in combinations(range(Q+1),2):
   ds=distribution(C,H);k,n,ac,R=extension(C,H)
   hist[ds][k]+=1;hist[ds]['nodes']+=n;hist[ds]['AC_removed']+=ac
   if R: print('WITNESS',C,H,R,flush=True)
  for ds,cs in sorted(hist.items()):print('EXTEND',C,ds,sorted(cs.items()),flush=True)
