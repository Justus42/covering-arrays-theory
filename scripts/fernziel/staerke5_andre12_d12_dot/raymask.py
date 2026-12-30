#!/usr/bin/env python3
"""All relative translations simultaneously, via 2401-bit strip masks."""
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from field import *
from pathlib import Path
F=[power(x,7)for x in range(49)]
J=tuple(m for m in range(50)if m==49 or m not in B)
def f(x,y):
 return tuple(x if m==49 else sub(y,M[m][F[x] if m in B else x])for m in range(50))
VAL=tuple(f(x,y)for x in range(49)for y in range(49))
plane=[[0]*49 for _ in range(50)]
for z,vs in enumerate(VAL):
 for m,c in enumerate(vs):plane[m][c]|=1<<z
ALL=(1<<2401)-1
def inter(a,b):
 P=plane[a[0]][a[1]]&plane[b[0]][b[1]]
 assert P.bit_count()==1
 return P.bit_length()-1
complete={int(l.split()[1]):[tuple(map(int,p.split(':')))for p in l.split()if ':' in p]for l in Path('found.txt').read_text().splitlines()if l.startswith('COMPLETE ')}
for id in (0,2):
 ll=complete[id];a=[l for l in ll if norm[l[0]]==1];b=[l for l in ll if norm[l[0]]==2]
 r,s=len(a),len(b);raw=[[0]*49 for _ in J]
 # Independent direct intersections for every translation (even inadmissible).
 for t in range(2401):
  bb=[(m,A[c][VAL[t][m]])for m,c in b];P=[inter(x,y)for x in a for y in bb];flag=1<<t
  for i,d in enumerate(J):
   for c in set(VAL[p][d]for p in P):raw[i][c]|=flag
 # From witness strips, with exact intersection across the SAME t parameter.
 D11=[inter(x,y)for x,y in combinations(a,2)]
 lo=2401;hi=0;good=0;total=0
 bound=2401-49*r*s+(s-1)*r*r
 for i,d in enumerate(J):
  first={VAL[P][d]for P in D11}
  for c in range(49):
   points=[inter((d,c),l)for l in a];mask=0
   for m,e in b:
    for p in points:mask|=plane[m][sub(VAL[p][m],e)]
   assert mask==raw[i][c]
   if c not in first:
    # Each mixed line contributes r disjoint strips for this ray.
    uncovered=(ALL^mask).bit_count();assert uncovered>=bound
    lo=min(lo,uncovered);hi=max(hi,uncovered);good+=1;total+=uncovered
 print('RAYMASK',id,'r,s',r,s,'all_rays',len(J)*49,'first_clear',good,'min_clear_translations',lo,'max',hi,'sum',total,'uniform_lower',bound)

 # Cross-correlation along each ordinary ray's translation fibre.
 # The representative shift t0 has pi_d(t0)=delta. On a vertical ray
 # use y as coordinate, otherwise x. The other component follows d.
 fibres=0;min_clear=49;colhit=0;tile=0;noncol=0;noncol_min=49
 def coord(d,p):return p%49 if d==49 else p//49
 def collinear(x):
  if len(x)<3:return True
  a,b=x[:2];u=((b%7-a%7)%7,(b//7-a//7)%7)
  return all((u[0]*(c//7-a//7)-u[1]*(c%7-a%7))%7==0 for c in x)
 for i,d in enumerate(J):
  first={VAL[P][d]for P in D11};D22=[inter(x,y)for x,y in combinations(b,2)]
  bproj={VAL[P][d]for P in D22}
  for c in range(49):
   if c in first:continue
   X=[coord(d,inter((d,c),l))for l in a];assert len(set(X))==r
   # Only fibres where both internal hit sets are simple.
   for delta in range(49):
    if sub(c,delta)in bproj:continue
    t0=49*delta if d==49 else delta
    bb=[(m,A[e][VAL[t0][m]])for m,e in b]
    Y=[coord(d,inter((d,c),l))for l in bb];assert len(set(Y))==s
    h=Counter(sub(x,y)for x in X for y in Y)
    actual=0
    for v in range(49):
     t=A[t0//49][0 if d==49 else v]*49+A[t0%49][v if d==49 else M[d][v]]
     assert VAL[t][d]==delta
     assert bool(raw[i][c]>>t&1)==bool(h[v])
     actual+=not h[v]
    # independent additive difference energy
    ux=Counter(sub(x,y)for x in X for y in X if x!=y)
    uy=Counter(sub(x,y)for x in Y for y in Y if x!=y)
    assert 2*sum(comb(h[v],2)for v in h)==sum(u*uy[k]for k,u in ux.items())
    assert actual==49-len(h)
    fibres+=1;min_clear=min(min_clear,actual)
    cx,cy=collinear(X),collinear(Y)
    colhit+=cx or cy;tile+=actual==0
    if not(cx or cy):
     noncol+=1;noncol_min=min(noncol_min,actual)
     if r==s==7:assert actual>=2
    if (r,s)==(6,8):assert actual>=3
 print('FIBRES',id,'both_clear',fibres,'min_clear',min_clear,'collinear_one_or_both',colhit,'tilings',tile,'noncol',noncol,'noncol_min',noncol_min)
