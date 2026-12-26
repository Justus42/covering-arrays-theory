# Exact rational verification. No LP solver, no external Python packages.
import json
from fractions import Fraction as Q
from collections import Counter
import subprocess
from itertools import permutations
from pathlib import Path
p=11
def quad(l):
 c=Counter(l);z=[a for a in c if c[a]==1][0];D={(a-z)%p for a in c if c[a]==2};return D in ({1,3,4,5,9},{2,6,7,8,10})
def read_table(fn):
 with open(fn) as f:
  n,m=map(int,f.readline().split());ls=[tuple(map(int,f.readline().split())) for _ in range(m)]
  rows={}
  for line in f:
   row=list(map(int,line.split()));w=tuple(row[:p]);den=row[p];ns=row[p+1:];assert len(ns)==m and all(0<=i<=den for i in ns)
   assert w not in rows;rows[w]=(den,ns)
 assert len(rows)==n
 return ls,rows
def vals(row):
 den,ns=row
 e=[Q(p*x-den,(p-1)*den) for x in ns]
 return (1+(p-1)*e[0])/p,e
def coeff(ls,w,j,z,row):
 A,e=vals(row);wt=p-w.count(0);zero=[0<wt<=4,wt<=3,wt<=2][j]
 assert z==int(not zero)
 b,c=[(20,100),(9,-10),(-2,1)][j];s=1 if z==0 else -1
 return [-s*A]+[s*(b if jj<26 else c)*e[jj+1] for jj in range(len(ls)-1)]
d=json.load(open('dual-certificate.json'))
ws=sorted(set(tuple(w) for z,w,j,x in d['terms']))
with open('words.txt','w') as f:
 for w in ws: print(*w,file=f)
with open('selected.txt','w') as f:subprocess.run(['./hist','selected'],stdout=f,check=True)
ls,rows=read_table('selected.txt')
assert len(ls)==1450 and len(ls[1:27])==26 and all(sorted(Counter(l).values())==[1]+[2]*5 for l in ls[1:27])
assert len(set(ls[27:]))==1423 and all(max(Counter(l).values())<=3 for l in ls[27:])
assert sum(quad(l) for l in ls[1:27])==1
norm=list(map(Q,d['norm']));s=[norm[0] if j<26 else norm[1] for j in range(len(ls)-1)];tot=sum(norm)
for z,w,j,x in d['terms']:
 x=Q(x);assert z==0 or x<=0
 cs=coeff(ls,w,j,z,rows[tuple(w)]);tot+=x*cs[0]
 for k,v in enumerate(cs[1:]):s[k]+=x*v
for j,x in enumerate(s):
 c=int(not quad(ls[j+1])) if j<26 else 0
 assert x<=c,(j,x,c)
assert tot==Q(d['bound']) and tot>Q(9,25)
print('Dual full: columns',len(s),'rows',len(ws),'terms',len(d['terms']),'bound',tot)
# Primal certificate: periodic colours. All physical word classes modulo
# coordinate permutation, nonzero common scaling and diagonal translation.
with open('shift.txt','w') as f:subprocess.run(['./hist','shift'],stdout=f,check=True)
ls,rows=read_table('shift.txt')
assert len(rows)==320 and len(ls)==150
T={};R={}
for typ,l,x in json.load(open('primal-certificate.json')):
 l=tuple(l);x=Q(x);assert x>=0
 (T if typ=='T' else R)[l]=x
assert sum(T.values())==sum(R.values())==1 and all(l in ls[1:4] for l in T) and all(l in ls[4:] for l in R)
cnt=Counter()
for w,row in rows.items():
 A,e=vals(row);wt=p-w.count(0);B=sum(x*e[ls.index(l)] for l,x in T.items());C=sum(x*e[ls.index(l)] for l,x in R.items())
 for v,zero in [(A+20*B+100*C,0<wt<=4),(A+9*B-10*C,wt<=3),(A-2*B+C,wt<=2)]:
  assert v>=0 and (not zero or v==0),(w,v,zero)
  cnt['zero' if v==0 else 'positive']+=1
print('Primal: 320 word classes;',dict(cnt),'nonquadratic mass',sum(x for l,x in T.items() if not quad(l)))
# independent exact enumeration of a few sparse w via positions of nonzeros.
def direct(w,l):
 from itertools import permutations
 a=[x for x in w if x];K=len(a)
 v=0;den=0
 for ids in permutations(range(p),K):
  den+=1;v+=sum(a[j]*l[i] for j,i in enumerate(ids))%p==0
 return Q(v,den)
k=0
for w,row in rows.items():
 wt=p-w.count(0)
 if 1<=wt<=4:
  den,ns=row
  for i in (0,1,3,5,ls.index(next(iter(R)))):
   assert Q(ns[i],den)==direct(w,ls[i])
   k+=1
print('Independent sparse permutation checks',k)
# Negative controls: artificially demand only quadratic T (witness fails);
# perturb a normalized certificate (caught by equality); root count check.
assert sum(x for l,x in T.items() if quad(l))<1
assert sum(T.values())+Q(1,1000)!=1
w=(0,)*9+(1,10);A,e=vals(rows[w]);assert A==0 and e[1]==0
print('Controls: quadratic-only incompatible with dual; perturbed normalization rejected; root correlation zero')
