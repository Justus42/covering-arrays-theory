#!/usr/bin/env python3
"""Independent physical-point masks and forced-edge matching."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from field import *
from pathlib import Path
from functools import lru_cache
F=[power(x,7)for x in range(49)]
J=tuple(m for m in range(50)if m==49 or m not in B)
ALL=(1<<49)-1
def getvals(p):
 x,y=divmod(p,49)
 return tuple(x if m==49 else sub(y,M[m][F[x] if m in B else x])for m in range(50))
VAL=tuple(getvals(p)for p in range(2401))
PTS={}
for m in range(50):
 for c in range(49):PTS[m,c]=0
for p,vs in enumerate(VAL):
 for m,c in enumerate(vs):PTS[m,c]|=1<<p
def bits(b):
 while b:
  x=b&-b;b^=x;yield x.bit_length()-1
def make(ls):
 u=v=0
 for a in ls:
  p=PTS[a]
  if p&v:return False
  v|=p&u;u|=p
 return True
def intersection(a,b):
 z=PTS[a]&PTS[b]
 assert z.bit_count()==1
 return z.bit_length()-1
def doubles(ls):
 D=[intersection(a,b) for a,b in combinations(ls,2)]
 assert len(D)==len(set(D));return D
def shift(ls,t):return [(m,A[c][VAL[t][m]])for m,c in ls]
def parse(l):return [tuple(map(int,p.split(':')))for p in l.split()if ':' in p]
def raw(ls,R):
 D=doubles(ls);chosen={m for m,c in ls};mask={m:ALL for m in R if m not in chosen}
 for p in D:
  for m in mask:mask[m]&=~(1<<VAL[p][m])
 return mask,D
def graph(anchor,dom):
 return {m:sum(1<<intersection(anchor,(m,c))for c in bits(v))for m,v in dom.items()}
def matching(ds):
 if any(not x for x in ds):return False
 match={}
 def aug(a,seen):
  for p in bits(ds[a]):
   if p in seen:continue
   seen.add(p)
   if p not in match or aug(match[p],seen):match[p]=a;return True
  return False
 return all(aug(a,set())for a in sorted(range(len(ds)),key=lambda i:ds[i].bit_count()))
def rawcheck(ls,dom):
 if not all(dom.values()):return 1
 for a in ls:
  if not matching(list(graph(a,dom).values())):return 2
 return 0
# Independently determine exact supported edges by fixing an individual
# edge and solving a fresh matching, not by using alternating reachability.
def fixpoint(ls,dom):
 dom=dom.copy()
 while True:
  changed=False
  for a in ls:
   gr=graph(a,dom);G=list(gr.values());dirs=list(gr)
   if not matching(G):return None
   for i,m in enumerate(dirs):
    if G[i].bit_count()<=1:continue
    keep=0
    for p in bits(G[i]):
     # All fixed-choice tests use the same old G; another pass applies updates.
     if matching([G[j]&~(1<<p)for j in range(len(G))if j!=i]):keep|=1<<VAL[p][m]
    assert keep and not keep&~dom[m]
    if keep!=dom[m]:dom[m]=keep;changed=True
  if not changed:return dom
def AH(ls,R):
 dom,D=raw(ls,R);r=rawcheck(ls,dom)
 if r:return r,None
 z=fixpoint(ls,dom)
 return (3,None) if z is None else (0,z)
# Independent complete small shape classes: exact shift enumeration by
# physical no-triple masks on the partial block, then only valid last offsets.
complete={int(l.split()[1]):parse(l)for l in Path('found.txt').read_text().splitlines()if l.startswith('COMPLETE ')}
testlines=Path('finalpilot.txt').read_text().splitlines()
prev={}
for line in testlines:
 if line.startswith('TRANSLATE '):
  a=line.split();d={'id':int(a[1]),**{k:int(v)for k,v in (p.split('=')for p in a[2:])}};prev[d['id'],d['internal'],d['shift']]=d
def energies(ls):
 a=[l for l in ls if norm[l[0]]==1];b=[l for l in ls if norm[l[0]]==2]
 d11=doubles(a);d22=doubles(b);d12=[intersection(x,y)for x in a for y in b];D=d11+d22+d12;assert len(set(D))==len(D)
 e12=emix=eall=ess=0
 for m in J:
  H=[Counter(VAL[p][m]for p in q)for q in (d11,d22,d12)]
  for c in range(49):
   x,y,z=(h[c]for h in H);e12+=comb(z,2);emix+=x*y+x*z+y*z+comb(z,2);eall+=comb(x+y+z,2);ess+=bool(z and not x and not y)
 return e12,emix,eall,ess
for id in (0,2):
 ll=complete[id];a=[l for l in ll if norm[l[0]]==1];b=[l for l in ll if norm[l[0]]==2];R=tuple([m for m,c in a+b]+list(J));assert len(R)==48
 partial=b[:-1];m=b[-1][0];res=set();t_count=0;status=Counter();children=Counter()
 for t in range(2401):
  p=a+shift(partial,t)
  if not make(p):continue
  t_count+=1
  for c in range(49):
   w=p+[(m,c)]
   if not make(w):continue
   e=sub(c,VAL[t][m]);res.add((id,e,t))
   h=prev[id,e,t];assert energies(w)==tuple(h[k]for k in ('E12','Emix','Eall','essential'))
   st,dom=AH(w,R);status[st]+=1;assert (st==0)==bool(h['AH'])
   if st:continue
   d=min(J,key=lambda d:(dom[d].bit_count(),d))
   for off in bits(dom[d]):
    assert make(w+[(d,off)])
    k,_=AH(w+[(d,off)],R);children[k]+=1
    assert k!=0
 assert res=={k for k in prev if k[0]==id}
 print('CLASS INDEPENDENT',id,'partial_valid',t_count,'full',len(res),'status',sorted(status.items()),'children',sorted(children.items()))
# Exact checks of each printed mixed-essential RH witness.
for i,line in enumerate(testlines):
 if not line.startswith('MIX_RH '):continue
 pre,rr=line.split(' R ');R=list(map(int,rr.split()));ls=parse(testlines[i+1]);D=doubles(ls)
 anchor=tuple(map(int,pre.split('anchor=')[1].split()[0].split(':')))
 x,y=pre.split(' points ')[1].split(' dirs ');T=set(map(int,x.split()));nei=set(map(int,y.split()))
 assert all(PTS[anchor]>>p&1 and p not in D for p in T)
 dom,_=raw(ls,R);gr=graph(anchor,dom)
 true={m for m,v in gr.items()if any(v>>p&1 for p in T)}
 assert true==nei and len(T)-len(true)>=3
 # Remove only D12 from forbidden projections, not the "free points" on anchor.
 other=[intersection(a,b)for a,b in combinations(ls,2)if not(a[0]in B and b[0]in B and norm[a[0]]!=norm[b[0]])]
 relax={m:ALL for m in dom}
 for m in relax:
  for p in other:relax[m]&=~(1<<VAL[p][m])
 free=PTS[anchor]
 for p in D:free&=~(1<<p)
 assert matching([v&free for v in graph(anchor,relax).values()])
 print('MIX_CERT',anchor,len(T),len(nei),'without mixed: matching')
# Recheck each old surviving endpoint and all its relative translations.
old=Counter();sources=Counter()
for line in Path('finalold.txt').read_text().splitlines():
 if not line.startswith('KEY_SOURCE '):continue
 pre,rs=line.split(' R ');R=tuple(map(int,rs.split()));ll=parse(pre);b=int(pre.split()[1].split('=')[1]);r=int(pre.split()[2].split('=')[1])
 a=[l for l in ll if l[0]in B and norm[l[0]]==1];bb=[l for l in ll if l[0]in B and norm[l[0]]==2];g=[l for l in ll if l[0]not in B]
 sources[b,r]+=1
 for t in range(2401):
  w=a+shift(bb,t)+g
  if not make(w):continue
  h,_=AH(w,R);old[b,r,h]+=1;assert h!=0
assert sum(sources.values())==29
print('OLD INDEPENDENT sources',sorted(sources.items()),'status',sorted(old.items()))
# Explicit counterprobe: dropping the translation changes the result while
# the global D12 energy (and even the number of unique mixed exclusions) stays fixed.
p=prev[0,16,12];q=prev[0,16,1747]
assert p['E12']==q['E12']==662 and p['essential']==q['essential']==491 and p['AH']==1 and q['AH']==0
print('COUNTERPROBE same internal shape same E12 and mixed unique hits, different AH',p['AH'],q['AH'])
