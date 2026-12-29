"""Unsquared tangent-product equations with two unknown hole coefficients per inherited line."""
from audit import *
import random
from extend import LINE
def rank(rows,d):
 R=[]
 for row in rows:
  row=list(row)
  for j,v in R:
   if row[j]:
    a=row[j];row=[sub(x,M[a][y])for x,y in zip(row,v)]
  j=next((k for k,x in enumerate(row[:d])if x),None)
  if j is not None:
   a=I[row[j]];R.append((j,[M[a][x]for x in row]))
 return len(R)
def A_B(m,c,j,d):
 # param finite x=u; vertical y=u
 aa=coeffs(j,d)
 z=c*Q if m==INF else c
 z1=z+1 if m==INF else Q+A[m][c]
 a=evala(aa,z);b=sub(evala(aa,z1),a)
 return a,b
def factor(own,other,baer,missing):
 m,c=own;j,d=other
 a,b=A_B(m,c,j,d)
 v=Dval(m,c,missing)
 aa=coeffs(j,d)
 for z in baer:v=M[v][evala(aa,z)]
 return (M[v][M[a][a]],M[v][M[a][b]],M[v][M[b][b]])
def equations(lines,bs,missing):
 B=[pts(m,c) for m,c in lines]
 intersections=[]
 for L in B:
  hits=[L&S for S in bs]
  assert all(len(h)==1 for h in hits)
  I0=[next(iter(h))for h in hits];assert len(I0)==len(set(I0));intersections.append(I0)
 t=len(missing);assert t==len(bs)+2
 sign=1 if (t+1)%2==0 else N[1]
 rows=[]
 for i,j in combinations(range(len(lines)),2):
  assert len(B[i]&B[j])==1
  X=factor(lines[i],lines[j],intersections[i],missing)
  Y=factor(lines[j],lines[i],intersections[j],missing)
  row=[0]*(2*len(lines)+1)
  row[2*i:2*i+2]=X[1:]
  row[2*j:2*j+2]=[N[M[sign][y]]for y in Y[1:]]
  row[-1]=sub(M[sign][Y[0]],X[0])
  rows.append(row)
 return rows
def check_sol(rows,s):
 return all(fsum(M[a][b]for a,b in zip(row[:-1],s))==row[-1]for row in rows)
def fsum(seq):
 v=0
 for a in seq:v=A[v][a]
 return v
def hcoeff(m,h):
 a,b=[z%Q if m==INF else z//Q for z in sorted(h)]
 return (A[a][b],M[a][b])
def control(lam,r):
 if lam==INF:lines=[(m,M[m][m])for m in range(1,Q)];missing0={0,INF}
 else:lines=[(m,I[m])for m in range(2,Q)]+[(INF,0)];missing0={0,1}
 assert len(lines)==48
 B0=[pts(m,c)for m,c in lines];cnt=Counter(z for S in B0 for z in S);assert max(cnt.values())==2
 bs=B0[:r];small=lines[r:];missing=missing0|{m for m,c in lines[:r]}
 R=equations(small,bs,sorted(missing))
 s=[];holes=[]
 for i,(m,c) in enumerate(small,r):
  h={z for z in B0[i]if cnt[z]==1};assert len(h)==2
  holes.append(h);s.extend(hcoeff(m,h))
 assert check_sol(R,s)
 ss=s[:];ss[0]=A[ss[0]][1]
 assert not check_sol(R,ss)
 print('SEGRE positive',lam,'known tangents',r,'lines',len(small),'equations',len(R),'rank',rank(R,len(s)),'changed hole coefficient fails',True)
def find_bad():
 C=(1,3);H=(15,20)
 B=[m for m in range(1,Q)if norm[m] in C and m not in H]
 bs=[pts(m,M[m][m],True)for m in B]
 missing=sorted(m for m in range(1,Q)if norm[m] in C)
 ca,_=candidate_masks(C,H,B,[m for m in range(Q+1)if m==INF or norm[m]not in C])
 rng=random.Random(3107)
 one=two=0
 for S in bs:
  L=sum(1<<z for z in S);two|=one&L;one|=L
 for attempt in range(200):
  lines=[];o=one;w=two;cs=list(ca);rng.shuffle(cs)
  for m in cs:
   vals=[c for c in ca[m]if not LINE[m,c]&w]
   if not vals:continue
   c=rng.choice(vals);L=LINE[m,c];w|=o&L;o|=L;lines.append((m,c))
   if len(lines)<6:continue
   R=equations(lines,bs,missing);r=rank(R,2*len(lines));r1=rank(R,2*len(lines)+1)
   if r<r1:
    assert max(Counter(z for S in bs+[pts(m,c) for m,c in lines] for z in S).values())<=2
    print('SEGRE negative partial (no triple)',C,H,'lines',lines,'rows',len(R),'rank',r,'augmented',r1);return
 print('SEGRE negative no instance found')
if __name__=='__main__':
 for lam in (INF,0):
  for r in (14,15,16,22,23,24):control(lam,r)
 find_bad()
