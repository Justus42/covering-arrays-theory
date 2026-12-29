#!/usr/bin/env python3
"""Independent exact incidence, hidden-orbit, and Segre checks. No external libs."""
from itertools import combinations
from collections import Counter
P=7;Q=49;INF=49
# tuples over F7, independent of flattened C++ lookup implementation.
def E(z):return (z%7,z//7)
def num(z):return z[0]+7*z[1]
def add(a,b):return ((a[0]+b[0])%7,(a[1]+b[1])%7)
def neg(a):return (-a[0]%7,-a[1]%7)
def sub(a,b):return add(a,neg(b))
def mul(a,b):return ((a[0]*b[0]+3*a[1]*b[1])%7,(a[0]*b[1]+a[1]*b[0])%7)
def power(z,n):
 r=(1,0)
 while n:
  if n&1:r=mul(r,z)
  z=mul(z,z);n//=2
 return r
def inv(a):assert a!=(0,0);return power(a,47)
Z=(0,0);ONE=(1,0);MINUS=(6,0)
F=list(map(E,range(49)))
N={m:num(power(E(m),8)) for m in range(49)}
B=[m for m in range(49)if N[m] in (1,2)]
J=[m for m in range(50)if m not in B]
assert Counter(N.values())=={0:1,**{j:8 for j in range(1,7)}}
# Direct affine incidence, no slope-inverse table.
def pts(m,c,regular=False):
 c=E(c)
 if m==INF:return {(c,y)for y in F}
 return {(x,add(mul(E(m),power(x,7)if m in B and not regular else x),c))for x in F}
def slope(m,x):return mul(E(m),power(x,7)if m in B else x)
def val(m,xy,regular=False):
 x,y=xy
 return x if m==INF else sub(y,mul(E(m),power(x,7)if m in B and not regular else x))
# Rank-revealing independent row reduction (full RREF).
def rref(rows,n):
 rows=[r[:]for r in rows];rank=0;piv=[]
 for k in range(n):
  p=next((i for i in range(rank,len(rows))if rows[i][k]!=Z),None)
  if p is None:continue
  rows[rank],rows[p]=rows[p],rows[rank];q=inv(rows[rank][k]);rows[rank]=[mul(q,x)for x in rows[rank]]
  for i in range(len(rows)):
   if i!=rank and rows[i][k]!=Z:
    q=rows[i][k];rows[i]=[sub(x,mul(q,y))for x,y in zip(rows[i],rows[rank])]
  piv.append(k);rank+=1
 return rows,rank,piv

def prod(xs):
 v=ONE
 for x in xs:v=mul(v,x)
 return v

def coeff(m,c):return (ONE,Z,neg(E(c)))if m==INF else(E(m),MINUS,E(c))
def eva(co,xy):return add(add(mul(co[0],xy[0]),mul(co[1],xy[1])),co[2])
def Dval(m,c):
 co=coeff(m,c);return prod(add(co[0],mul(co[1],E(j)))for j in B)
def parameter(m,xy):return xy[1]if m==INF else xy[0]
def parameter_point(m,c,u):return (E(c),u)if m==INF else(u,add(mul(E(m),u),E(c)))

def equations(lines,b,regular=False):
 bdir=lines[:b];ordinary=lines[b:];d=16-b;k=len(ordinary)
 S=[pts(m,c,regular)for m,c in lines]
 counts=Counter(xy for s in S for xy in s);assert max(counts.values())<=2
 def half(i,j):
  m,c=ordinary[i];co=coeff(*ordinary[j]);a=eva(co,parameter_point(m,c,Z));bb=sub(eva(co,parameter_point(m,c,ONE)),a)
  G=mul(Dval(m,c),prod(eva(co,next(iter(S[b+i]&S[l])))for l in range(b)))
  # Residual monic root polynomial, evaluate a_j(P(u)) = A+B u.
  # B^d H(-A/B), common sign (-1)^d cancels.
  r=mul(neg(a),inv(bb));scale=mul(G,power(bb,d))
  return [mul(scale,power(r,h))for h in range(d+1)]
 rows=[]
 for i,j in combinations(range(k),2):
  a=half(i,j);c=half(j,i);row=[Z]*(k*d+1);row[i*d:(i+1)*d]=a[:-1];row[j*d:(j+1)*d]=c[:-1];row[-1]=neg(add(a[-1],c[-1]));rows.append(row)
 return rows,S

