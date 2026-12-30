#!/usr/bin/env python3
# Independent F49 operations and direct incidence; no C++ tables.
from itertools import combinations
from collections import Counter
from pathlib import Path
P=7
A=lambda a,b: (a%7+b%7)%7+7*((a//7+b//7)%7)
N=lambda a: (-a%7)%7+7*((-(a//7))%7)
S=lambda a,b:A(a,N(b))
M=lambda a,b: ((a%7)*(b%7)+3*(a//7)*(b//7))%7+7*(((a%7)*(b//7)+(a//7)*(b%7))%7)
def powf(a,n):
 r=1
 while n:
  if n&1:r=M(r,a)
  a=M(a,a);n//=2
 return r
I=[0]+[powf(a,47) for a in range(1,49)]
D=lambda a,b:M(a,I[b])
F=[powf(a,7) for a in range(49)]
norm=[powf(a,8) for a in range(49)]
B=[a for a in range(49) if norm[a] in (1,2)]
J=[a for a in range(50) if a not in B]
H=[(1,3),(1,4),(1,6),(1,9),(1,12),(1,14),(1,21),(1,22),(1,27)]
def val(m,P):
 x,y=P
 return x if m==49 else S(y,M(m,F[x] if m in B else x))
def points(m,c):
 return {(c,y) for y in range(49)} if m==49 else {(x,A(M(m,F[x] if m in B else x),c)) for x in range(49)}
def doubles(ls):
 pp=[points(*l) for l in ls];dd={}
 for i,j in combinations(range(len(pp)),2):
  q=pp[i]&pp[j];assert len(q)==1;dd[i,j]=next(iter(q))
 assert len(set(dd.values()))==len(dd)
 return dd,pp
def direction(P,Q):
 # Physical direction; unique without multiplicative inverse slope shortcut.
 ds=[m for m in range(50) if val(m,P)==val(m,Q)]
 assert len(ds)==1
 return ds[0]
def capcoords(ls):
 m0,m1,m2=[x[0] for x in ls[:3]];d=S(m0,m1);r=D(S(m2,m1),S(m2,m0));ret=[]
 for m,c in ls:
  if m==m0:l1,l2,a=1,0,D(M(c,r),d)
  elif m==m1:l1,l2,a=0,1,D(N(c),d)
  else:l1,l2,a=D(D(S(m,m1),S(m,m0)),r),1,D(c,S(m,m0))
  assert 0<=l1<7;ret.append([l1,l2,a%7,a//7])
 return ret
def rank(mat):
 a=[r[:] for r in mat];u=0
 for j in range(len(a[0])):
  k=next((k for k in range(u,len(a)) if a[k][j]%7),None)
  if k is None:continue
  a[u],a[k]=a[k],a[u];f=pow(a[u][j]%7,-1,7);a[u]=[v*f%7 for v in a[u]]
  for k in range(u+1,len(a)):
   f=a[k][j];a[k]=[(x-f*y)%7 for x,y in zip(a[k],a[u])]
  u+=1
 return u
def maxplane(ls):
 a=capcoords(ls)
 return max(len(S) for k in range(3,len(a)+1) for S in combinations(a,k) if rank(S)<=3)
def matching(lists):
 mate={}
 def aug(i,seen):
  for u in lists[i]:
   if u in seen:continue
   seen.add(u)
   if u not in mate or aug(mate[u],seen):mate[u]=i;return True
  return False
 return sum(aug(i,set()) for i in range(len(lists)))==len(lists)
def audit_anchors(ls,R):
 dd,pp=doubles(ls);D=set(dd.values());open_d=[m for m in R if m not in {m for m,c in ls}];forbid={m:{val(m,Q) for Q in D} for m in open_d};res=[]
 for i,g in enumerate(pp):
  free=g-D;assert len(free)==len(open_d)+2
  res.append(matching([{Q for Q in free if val(m,Q) not in forbid[m]} for m in open_d]))
 return res
roots=[(int(l.split()[0]),[tuple(map(int,t.split(':'))) for t in l.split()[1:]]) for l in Path('roots.txt').read_text().splitlines()]
first={int(l.split()[1]):[tuple(map(int,t.split(':'))) for t in l.split()[2:] if ':' in t] for l in Path('ref.txt').read_text().splitlines() if l.startswith('FIRST ')}
for id,ls in roots:
 R=[m for m in range(50) if m not in H[id]];cap=[l for l in ls if norm[l[0]]==1];r=len(cap);b=maxplane(cap);dd,pp=doubles(cap);aa=capcoords(cap)
 N4=0;ec=Counter();outside=[m for m in range(50) if m==49 or norm[m]!=1]
 for Q in combinations(range(r),4):
  a,i,j,k=Q;cop=rank([aa[x] for x in Q])==3;N4+=not cop
  for x,y,z in [(i,j,k),(j,i,k),(k,i,j)]:
   m=direction(dd[tuple(sorted((a,x)))],dd[tuple(sorted((y,z)))])
   assert (m!=49 and norm[m]==1)==cop
   ec[m]+=1
 e=sum(ec[m] for m in outside);assert e==3*N4
 # Direct projection counts, multiplicity on each affine F7-line in offset space.
 capenergy=0;los=0;lossJ=0;maxhyp=0
 aflines=[{A(c,M(t,v)) for t in range(7)} for v in [1]+[7+a for a in range(7)] for c in range(49)]
 for m in outside:
  hist=Counter(val(m,Q) for Q in dd.values());assert sum(v*(v-1)//2 for v in hist.values())==ec[m]
  capenergy+=sum(v*(v-1)//2 for v in hist.values());los+=sum(v-1 for v in hist.values());lossJ+=sum(v-1 for v in hist.values()) if m in J else 0
  for L in aflines:maxhyp=max(maxhyp,sum(hist[x] for x in L))
 assert capenergy==3*N4 and maxhyp<=r*(b-1)//2
 # direct verification of every first-cap 4-anchor witness on all raw chosen anchors.
 path=first[id];assert len(path)==4;checks=[]
 for k in range(1,5):
  q=audit_anchors(cap+path[:k],R);assert all(q[r:]);checks.append(sum(q))
 print('CAP',id,'r',r,'b',b,'noncop4',N4,'energy',capenergy,'ordinary_energy',sum(ec[m] for m in J),'loss',los,'ordinary_loss',lossJ,'maxhyper',maxhyp,'raw_match_all',','.join(map(str,checks)))
# Test planar/nichteben opposite connectors independently on a finite sample of quartets.
for nn in (1,2):
 fam=[m for m in B if norm[m]==nn];hist=Counter();cost={}
 for ms in combinations(fam,4):
  a=[(ms[0],0),(ms[1],0),(ms[2],S(ms[2],ms[0]))];dd,_=doubles(a);bad={val(ms[3],Q) for Q in dd.values()}
  for c in range(49):
   if c in bad:continue
   ls=a+[(ms[3],c)];co=capcoords(ls);cop=rank(co)==3;dd,_=doubles(ls);oth=0
   for j,k,l in ((1,2,3),(2,1,3),(3,1,2)):
    m=direction(dd[0,j],dd[tuple(sorted((k,l)))]);assert (m!=49 and norm[m]==nn)==cop;oth+=m!=49 and norm[m]==3-nn
   hist[int(cop),oth]+=1
   if not cop:cost[ms]=min(cost.get(ms,3),3-oth)
 print('FAMILY',nn,' '.join(f'{a},{b}:{n}' for (a,b),n in sorted(hist.items())))
 for r in (6,7,8):
  from math import comb
  for b in range(3,r+1):
   n4=comb(r,4)-(b-3)*comb(r,3)//4;rows=[sorted(cost[q] for q in combinations(mask,4)) for mask in combinations(fam,r)];e=min(sum(v[:n4]) for v in rows);loss=(2*e+r//2-1)//(r//2);bad=max(v.count(0) for v in rows);print(f'BOUND {nn} r={r} b={b} N4={n4} Eordinary>={e} loss>={loss} badmasks<={bad}')

# Independent explicit geometric obstruction certificates built from actual states.
ll=Path('ref.txt').read_text().splitlines();nc=0
for i,l in enumerate(ll):
 if not l.startswith(('CERT_HOLES','CERT_LARGE','CERT_EMPTY')):continue
 pre,rr=l.split(' R ');R=list(map(int,rr.split()));ls=[tuple(map(int,t.split(':'))) for t in ll[i+1].split()[3:]];dd,pp=doubles(ls);D=set(dd.values());open_d=[m for m in R if m not in {m for m,c in ls}];forbid={m:{val(m,Q) for Q in D} for m in open_d}
 if pre.startswith('CERT_EMPTY'):
  ds=list(map(int,pre.split(' dir ')[1].split()));assert all(len(forbid[m])==49 for m in ds);print('CERT EMPTY',ds,'doubles',len(D));nc+=1;continue
 anchor=tuple(map(int,pre.split('anchor=')[1].split()[0].split(':')));g=pp[ls.index(anchor)];part=pre.split(' points ')[1];nums=part.split(' dirs ')[0];T={divmod(int(z),49) for z in nums.split()};assert T<=g-D;nei={m for m in open_d if any(val(m,Q) not in forbid[m] for Q in T)}
 if ' dirs ' in part:assert nei==set(map(int,part.split(' dirs ')[1].split()))
 else:assert not nei
 assert len(T)-len(nei)>=3
 print('CERT',pre.split()[0], 'points',len(T),'directions',len(nei),'defect',len(T)-len(nei),'minimum_domain',min(49-len(d) for d in forbid.values()));nc+=1
assert nc==3
