#!/usr/bin/env python3
"""Independent complete product test for both seven-point planar families.
Direct bitsets of affine points; no C++ domain matrices or Gauss."""
from itertools import product
import re
Q=49
A=[[ (x%7+y%7)%7+7*((x//7+y//7)%7) for y in range(Q)]for x in range(Q)]
M=[[(x%7*(y%7)+3*(x//7)*(y//7))%7+7*((x%7*(y//7)+x//7*(y%7))%7)for y in range(Q)]for x in range(Q)]
N=[next(y for y in range(Q)if A[x][y]==0)for x in range(Q)]
F=[x%7+7*((7-x//7)%7)for x in range(Q)]
nm=[M[x][F[x]]for x in range(Q)]
B=[m for m in range(49)if nm[m] in (1,2)];J=[m for m in range(50)if m not in B]
L={(m,c):sum(1<<(c*49+x if m==49 else x*49+A[M[m][F[x]if m in B else x]][c])for x in range(49))for m in range(50)for c in range(49)}
def extend(o,t,line):
 return None if t&line else (o|line,t|(o&line))
def planar(ms):
 k=[A[m][N[ms[0]]]for m in ms];sol=[]
 def go(cs,o,t):
  if len(cs)==len(ms):sol.append(cs);return
  j=len(cs);vs=(0,)if j<2 else((k[2],)if j==2 else tuple(M[k[j]][r]for r in range(1,7)))
  for c in vs:
   x=extend(o,t,L[ms[j],c])
   if x:go(cs+[c],*x)
 go([],0,0);return sol

def ac(o,t):
 dom={m:[(c,L[m,c]&o)for c in range(49)if not L[m,c]&t]for m in J}
 if any(not cs for cs in dom.values()):return 'initial'
 while True:
  changed=False
  for m in J:
   cs=[(c,h)for c,h in dom[m]if all(m==j or any(not h&g for _,g in dom[j])for j in J)]
   if not cs:return 'AC'
   if len(cs)!=len(dom[m]):dom[m]=cs;changed=True
  if not changed:return 'pass'
for h in ((1,3),(1,4),(1,14),(1,22),(1,27)):
 a=[m for m in B if nm[m]==1 and m not in h];b=[m for m in B if nm[m]==2 and m not in h]
 aa,bb=planar(a),planar(b);assert len(aa)==len(bb)==1
 acs=(0,0)
 for m,c in zip(a,aa[0]):acs=extend(*acs,L[m,c]);assert acs
 tot=0;counts={'initial':0,'AC':0,'pass':0}
 for x,y,g in product(range(49),range(49),range(1,49)):
  z=acs
  for m,c in zip(b,bb[0]):
   d=A[A[M[x][m]][y]][M[g][c]];z=extend(*z,L[m,d])
   if z is None:break
  if z is not None:tot+=1;counts[ac(*z)]+=1
 print('RAWPAIR',h,'relative',49**2*48,'full',tot,counts)
 assert counts['pass']==0
 # Compare total directly to corresponding C++ ref row.
 expect=next(int(re.search(r'FULL (\d+)',r).group(1))for r in open('planar.txt')if f'H={h[0]},{h[1]} ' in r)
 assert tot==expect
# Independent first near-planar family input counts, all visible subsets.
# Once a block is normalized, the single outside-plane offset is free among
# 42 values. This uses direct point incidence, not the determinant test.
for co in (1,2):
 ms=[m for m in B if nm[m]==co]
 for r in (6,7,8):
  from itertools import combinations
  count=0;hist={}
  for s in combinations(ms,r):
   for e in s:
    block=[m for m in s if m!=e];k=A[e][N[block[0]]];plane={M[k][u]for u in range(7)};v=0
    for f in planar(block):
     o,t=0,0
     for m,c in zip(block,f):o,t=extend(o,t,L[m,c])
     for c in range(49):
      if c not in plane and extend(o,t,L[e,c])is not None:v+=1
    hist[v]=hist.get(v,0)+1;count+=1
  print('NEAR_INPUT',co,r,'marked blocks',count,'hist',sorted(hist.items()))
  assert hist=={(294 if r==6 else 84 if r==7 else 42):count}
# Counterprobe against replacing full AC by just a pair with no compatible pair.
r=next(l for l in open('diagnose.txt')if l.startswith('PAIR_PASS_AC_FAIL'));ls=[tuple(map(int,x.split(':')))for x in r.split()[3:]]
o=t=0
for m,c in ls:
 z=extend(o,t,L[m,c]);assert z is not None;o,t=z
d={m:[L[m,c]&o for c in range(49)if not L[m,c]&t]for m in J}
assert all(d.values())
assert all(any(not x&y for x in d[i]for y in d[j])for i,j in combinations(J,2))
assert ac(o,t)=='AC'
print('PAIR-ONLY negative: all 561 direction pairs have a compatible pair, full AC fails; domain min/max',min(map(len,d.values())),max(map(len,d.values())))
