import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from field import *
from pathlib import Path
def div(a,b):return M[a][I[b]]
def capcoords(ls):
 m0,m1,m2=[x[0]for x in ls[:3]];d=sub(m0,m1);r=div(sub(m2,m1),sub(m2,m0));ret=[]
 for m,c in ls:
  if m==m0:l1,l2,a=1,0,div(M[c][r],d)
  elif m==m1:l1,l2,a=0,1,div(N[c],d)
  else:l1,l2,a=div(div(sub(m,m1),sub(m,m0)),r),1,div(c,sub(m,m0))
  assert l1<7;ret.append((l1,l2,a%7,a//7))
 return ret
def maxp(ls):
 v=capcoords(ls);ret=0
 # All nonzero projective normal forms of F7^4; no enumeration of caps.
 for f in __import__('itertools').product(range(7),repeat=4):
  if not any(f)or next(x for x in f if x)!=1:continue
  ret=max(ret,sum(not sum(x*y for x,y in zip(f,z))%7 for z in v))
 return ret
complete={int(l.split()[1]):[tuple(map(int,p.split(':')))for p in l.split()if ':' in p]for l in Path('found.txt').read_text().splitlines()if l.startswith('COMPLETE ')}
h=Counter();shapes={}
for line in Path('finalpilot.txt').read_text().splitlines():
 if not line.startswith('TRANSLATE '):continue
 a=line.split();id=int(a[1]);d={k:int(v)for k,v in (p.split('=')for p in a[2:])};e=d['internal']
 if (id,e) not in shapes:
  ll=complete[id];aa=[l for l in ll if norm[l[0]]==1];bb=[l for l in ll if norm[l[0]]==2];bb[-1]=(bb[-1][0],e);shapes[id,e]=maxp(aa),maxp(bb)
 p=shapes[id,e];h[id,p,d['AH']]+=1
print('planes of actual valid states / AH',sorted(h.items()))
