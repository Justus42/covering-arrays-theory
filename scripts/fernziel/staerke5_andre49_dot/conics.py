"""All common nondegenerate conics through V_infty in either same-type dual arc.
Normalize via affine translations, scalar and norm-one multiplication; enumerate all hidden pairs."""
from extend import *
from functools import lru_cache
def conic_offset(m,lam):
 return M[m][m] if lam==INF else I[sub(m,lam)]
@lru_cache(None)
def prepare(C,lam,Hb):
 B=[m for m in range(1,Q)if norm[m] in C and m not in Hb]
 if lam in B:return None
 one=two=0
 raw={m:pts(m,conic_offset(m,lam),True)for m in B}
 crosses=[]
 for m,j in combinations(B,2):
  u=div(sub(conic_offset(j,lam),conic_offset(m,lam)),sub(m,j))
  z=F[u]*Q+A[M[m][u]][conic_offset(m,lam)]
  assert raw[m]&raw[j]=={z}
  crosses.append(z)
 assert len(crosses)==len(set(crosses))
 for m in B:
  L=sum(1<<z for z in raw[m]);assert not two&L;two|=one&L;one|=L
 J=[m for m in range(Q+1)if m==INF or norm[m]not in C]
 cand={m:tuple(c for c in range(Q)if not LINE[m,c]&two)for m in J}
 # independent closed-form crossing check of every offset-domain.
 assert all(cand[m]==tuple(c for c in range(Q)if c not in {VAL[m][z]for z in crosses})for m in J)
 return one,two,cand
def extend_prepared(pre,H,cap=1000000):
 if pre is None:return 'pole',0,0,None
 one,two,cand=pre
 cand={m:cs for m,cs in cand.items()if m not in H}
 if any(not cs for cs in cand.values()):return 'empty',0,0,None
 hit={(m,c):LINE[m,c]&one for m,cs in cand.items()for c in cs}
 nodes=acs=0
 def dfs(cand,seen,doub,chosen):
  nonlocal nodes,acs
  nodes+=1
  if nodes>cap:raise OverflowError
  if not cand:return chosen
  cand={m:tuple(c for c in cs if not LINE[m,c]&doub)for m,cs in cand.items()}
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
def audit_symmetry(C):
 # Verify norm-one multiplicative group transitive on each norm class and maps hidden labels.
 G=[x for x in range(1,Q)if norm[x]==1]
 assert len(G)==8
 for c in range(1,7):
  rep=next(x for x in range(1,Q)if norm[x]==c)
  assert {M[rep][g]for g in G}=={x for x in range(Q)if norm[x]==c}
 assert all({M[m][g]for m in range(1,Q)if norm[m] in C}=={m for m in range(1,Q)if norm[m] in C}for g in G)
 return (INF,0,*[next(x for x in range(1,Q)if norm[x]==c)for c in range(1,7)])
if __name__=='__main__':
 for base in TYPES:
  for flip in (0,1):
   C=tuple(c for c in range(1,7)if c not in base)if flip else base
   for lam in audit_symmetry(C):
    Hs=Counter();hist=defaultdict(Counter)
    for H in combinations(range(Q+1),2):
     Hb=tuple(m for m in H if m!=INF and norm[m] in C)
     pre=prepare(C,lam,Hb)
     k,n,ac,R=extend_prepared(pre,H)
     ds=distribution(C,H)
     hist[ds][k]+=1;hist[ds]['nodes']+=n;hist[ds]['AC_removed']+=ac;Hs[k]+=1
     if k in ('pass','cap'):print('REST',base,flip,lam,H,k,R,flush=True)
    for ds,cs in sorted(hist.items()):
     h,vs=ds;expected=math.comb(50-8*len(C),h)*math.prod(math.comb(8,v)for v in vs)
     assert sum(cs[k]for k in ('empty','excluded','pole','pass','cap'))==expected
    assert sum(Hs.values())==1225
    print('CONICS',base,flip,'replaced',C,'pole',lam,'total',sorted(Hs.items()),'nodes',sum(cs['nodes']for cs in hist.values()),'hist',[(ds,sorted(cs.items()))for ds,cs in sorted(hist.items())],flush=True)
   prepare.cache_clear()
