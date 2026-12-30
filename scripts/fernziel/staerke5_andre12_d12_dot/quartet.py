import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from field import *
cost={}; hist=Counter();pat=Counter();rows=Counter()
for ms in combinations(B,4):
 n1=sum(norm[m]==1 for m in ms)
 if n1 in (0,4):continue
 # Translation puts first two offsets at 0. A common dilation
 # of (u,y) fixes the third offset to m2-m0, preserves norm types.
 c3=sub(ms[2],ms[0]);ls=list(zip(ms[:3],(0,0,c3)))
 p=[hit(*ls[i],*ls[j])for i,j in combinations(range(3),2)]
 bad={val(ms[3],P)for P in p};assert len(bad)==3
 E=[];E12=[];mixed_pairs=[]
 for i,j,k,l in ((0,1,2,3),(0,2,1,3),(0,3,1,2)):
  mixed_pairs.append(norm[ms[i]]!=norm[ms[j]] and norm[ms[k]]!=norm[ms[l]])
 for c in range(49):
  if c in bad:continue
  ll=ls+[(ms[3],c)];q={(i,j):hit(*ll[i],*ll[j])for i,j in combinations(range(4),2)};assert len(set(q.values()))==6
  ty=tuple(typ(q[i,j],q[k,l])for i,j,k,l in ((0,1,2,3),(0,2,1,3),(0,3,1,2)))
  e=ty.count(0);e12=sum(m and t==0 for m,t in zip(mixed_pairs,ty));E.append(e);E12.append(e12);hist[n1,e,e12]+=1;pat[n1,tuple(sorted(ty))]+=1
 cost[ms]=(min(E),max(E),min(E12),max(E12));rows[n1,cost[ms]]+=1
print('quartets',len(cost),'normalized instances',sum(hist.values()))
for k,v in sorted(rows.items()):print('LOCAL',k,v)
for k,v in sorted(hist.items()):print('COUNTS',k,v)
for r,s in ((7,7),(6,8)):
 out=[]
 for a in combinations(fam[1],r):
  for b in combinations(fam[2],s):
   x=[cost[q] for q in combinations(sorted(a+b),4)if q in cost]
   assert len(x)==comb(r,2)*comb(s,2)+comb(r,3)*s+r*comb(s,3)
   out.append(tuple(sum(t[i] for t in x)for i in range(4)))
 print('UNIFORM',r,s,'masks',len(out),'mixed_ordinary_min',min(x[0]for x in out),'mixed_ordinary_max',max(x[1]for x in out),'D12pair_min',min(x[2]for x in out),'D12pair_max',max(x[3]for x in out))
 # sharper distribution across direction masks for further checks:
 print('MASK BOUNDS',r,s,sorted(Counter(out).items()))
