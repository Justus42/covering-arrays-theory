#!/usr/bin/env python3
# Independent projective and F7-linear test; no original C++ tables.
from itertools import combinations
from collections import Counter
from math import comb
# Use independent arithmetic definitions, not quartet enumeration.
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from field import *
ordinary=tuple(m for m in range(50)if m==49 or norm[m]not in (1,2))
F=[power(x,7)for x in range(49)]
def div(a,b):assert b;return M[a][I[b]]
def chart(m,k,z):return 49 if z==k else div(sub(z,m),sub(k,z))
def unchart(m,k,z):
 if z==49:return k
 if z==N[1]:return 49
 return div(A[m][M[k][z]],A[1][z])
def act(m,k,s,t,P):
 u,y=P;d=sub(k,m)
 x=div(sub(M[k][u],y),d);z=div(sub(y,M[m][u]),d)
 x,z=div(z,t),M[s][x]
 return A[x][z],A[M[m][x]][M[k][z]]
def ondir(d,u):return (0,u)if d==49 else (u,M[d][F[u]])
def checkdir(d,P):return P[0]==0 if d==49 else P[1]==M[d][F[P[0]]]
H=Counter();Hby=Counter();rank2=[];price={};conditional={}
for m,k in combinations(fam[1],2):
 for n,l in combinations(fam[2],2):
  s=chart(m,k,n);t=chart(m,k,l);assert s not in (0,49) and t not in (0,49)
  rem=set(B)-{m,k,n,l}
  partner=lambda z:unchart(m,k,div(M[s][t],chart(m,k,z)))
  intersects=tuple(sorted(z for z in rem if partner(z)in rem))
  H[len(intersects)]+=1;price[m,k,n,l]=not intersects
  # projective involution independently predicts exact 2+2 mixed-pair minimum.
  # Check every F49 direction of the vector T (not the 46 offset reps).
  def img(z):
   if z==49:X,Y=0,1
   else:X,Y=1,z
   a=sub(Y,M[s][X]);b=sub(Y,M[t][X]);assert a or b
   return div(b,M[a][I[s]]) if a else 49
  # matrix in original (u,y) coordinates; rank of L_d cap M^-1 L_d.
  alpha,gamma=act(m,k,s,t,(1,0));beta,delta=act(m,k,s,t,(0,1))
  cnt=Counter()
  for d in ordinary:
   actual=sum(checkdir(d,act(m,k,s,t,ondir(d,u)))for u in range(49))
   if d==49:rr=2 if beta==0 else 0
   elif d==0:rr=2 if gamma==0 else 0
   else:
    a=sub(gamma,M[M[d][F[beta]]][F[d]])
    b=sub(M[delta][d],M[d][F[alpha]])
    if not(a or b):rr=2
    elif a and b and norm[div(a,b)]==1:rr=1
    else:rr=0
   assert actual==7**rr,(m,k,n,l,d,actual,rr)
   cnt[rr]+=1;Hby[rr]+=1
   if rr==2:rank2.append((m,k,n,l,d))
  conditional[m,k,n,l]=tuple(cnt[j]for j in range(3))
print('involution intersection sizes',sorted(H.items()),'empty',H[0])
print('all quartet-direction intersections',sorted(Hby.items()))
print('rank2 by normal pair',len(rank2),'first',rank2[:8])
for r,s in ((7,7),(6,8)):
 out=[];dis=[]
 for a in combinations(fam[1],r):
  for b in combinations(fam[2],s):
   q=[(m,k,n,l)for m,k in combinations(a,2)for n,l in combinations(b,2)]
   out.append(sum(price[x]for x in q));dis.append(tuple(sum(conditional[x][i]for x in q)for i in range(3)))
 print('UNIFORM',(r,s),'min mixed',min(out),'max minimum',max(out),'same direction intersection count bounds',tuple((min(x[i]for x in dis),max(x[i]for x in dis))for i in range(3)))
assert H[0]==288
# Two different candidate directions d,e; direct rank condition
# for M(L_d) cap L_e. Restricted set of 34 ordinary directions only.
Htwo=Counter();r2d=Counter();case2=[]
def dimde(alpha,beta,gamma,delta,d,e):
 if d==49:
  # input (0,u), output (beta*u,delta*u)
  if e==49:return 2 if not beta else 0
  if e==0:return 2 if not delta else 0
  a,b=delta,M[e][F[beta]]
 elif e==49:
  a,b=alpha,M[beta][d]
 elif e==0:
  a,b=gamma,M[delta][d]
 else:
  a=sub(gamma,M[M[e][F[beta]]][F[d]])
  b=sub(M[delta][d],M[e][F[alpha]])
 if not(a or b):return 2
 if a and b and norm[div(a,b)]==1:return 1
 return 0
for m,k in combinations(fam[1],2):
 for n,l in combinations(fam[2],2):
  s=chart(m,k,n);t=chart(m,k,l)
  alpha,gamma=act(m,k,s,t,(1,0));beta,delta=act(m,k,s,t,(0,1))
  for d in ordinary:
   for e in ordinary:
    rr=dimde(alpha,beta,gamma,delta,d,e);Htwo[rr]+=1
    if rr==2:r2d[d==e]+=1;case2.append((m,k,n,l,d,e))
    # independent direct check for all d,e on a deterministic 1/32 sample.
    if (m+3*k+5*n+7*l+11*d+13*e)%32==0:
     actual=sum(checkdir(e,act(m,k,s,t,ondir(d,u)))for u in range(49))
     assert actual==7**rr
print('two ordinary direction intersections',sorted(Htwo.items()),'rank2 same?',sorted(r2d.items()))
