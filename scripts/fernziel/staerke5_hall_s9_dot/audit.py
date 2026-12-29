"""Independent scalar F9/F81 tables, direct point incidences, NumPy Gaussian rank."""
from pilot import *
from itertools import combinations

def points(A):
 c={}
 for t,a in A.items():
  for p0 in coset(t,a):c[p0]=c.get(p0,0)+1
 assert max(c.values())<=2
 P=sorted(p0 for p0,v in c.items()if v==1)
 assert len(P)==len(A)*(81-len(A)+1)
 return P

def rk9(rows):
 M=np.array(rows,dtype=int);r=0
 for j in range(M.shape[1]):
  I=np.flatnonzero(M[r:,j]);
  if not len(I):continue
  k=r+I[0];M[[r,k]]=M[[k,r]];f=next(a for a in range(1,9)if m9[a,M[r,j]]==1);M[r]=m9[M[r],f]
  for i in range(r+1,len(M)):M[i]=a9[M[i],n9[m9[M[i,j],M[r]]]]
  r+=1
  if r==len(M):break
 return r

def conic6(A):
 for T in combinations(sorted(A),6):
  # independent plane equation found by rank in PG(3,9)
  rows=[[int(n9[t]),1,*A[t]] for t in T]
  if rk9(rows)!=3:continue
  # build conic through rank-3 points and E=[0:0:1] using rank on all ten quadric monomials in 4 coordinates;
  # in a plane, the restriction has dimension 6. E is the unique intersection of plane with axis J.
  for e in [(0,0,1,f)for f in range(9)]+[(0,0,0,1)]:
   if rk9(rows+[e])==3:break
  else:raise AssertionError('no E')
  Q=[[m9[v[i],v[j]]for i in range(4)for j in range(i,4)]for v in rows+[e]]
  if rk9(Q)<6:return True
 return False

if __name__=='__main__':
 import sys
 for l in open(sys.argv[1]):
  if not l.startswith('AUDIT '):continue
  _,i,a,b,ext,*rest=l.split();v={k:z for k,z in (p.split('=')for p in rest)}
  A=dict(enumerate([(0,0),(0,0)]+list(zip(map(int,a),map(int,b)))))
  P7=points(A);A[7]=tuple(map(int,ext));P8=points(A);gone=set(coset(7,A[7]));assert len(set(P7)&gone)==7
  r7=rank(evalmat(P7,31));rd=rank(evalmat([p for p in P7 if p not in gone],31));r8=rank(evalmat(P8,31));r32=rank(evalmat(P8,32));co=int(conic6(A))
  assert (r7,rd,r8,r32,co)==tuple(int(v[x])for x in ('r7','rdel','r8','r8D32','conic6'))
  print('INDEPENDENT',i,r7,rd,r8,r32,co,flush=True)
 # Verify the new curve and the infinity contribution for s=9, in F81.
 theta=9;assert mul[theta,theta]==4
 def pw(x,n):
  y=1
  for _ in range(n):y=mul[y,x]
  return int(y)
 assert pw(theta,9)==neg[theta]
 n=0
 for t in range(9):
  for x,y in coset(t,(0,m9[t,t])):
   if x==0:continue
   u=pw(x,8);v=add[1,u];w=add[mul[u,y],neg[pw(y,9)]];r0=add[1,neg[u]]
   F=add[mul[theta,mul[v,w]],neg[mul[r0,r0]]];assert F==0;n+=1
 print('CURVE_9 nonzero x',n)
 # projective equation near [0:1:0]: exponent pairs for (x,z)
 terms={(16,0):theta,(8,8):theta,(8,0):int(neg[theta]),(0,8):int(neg[theta]),(0,17):int(neg[1]),(8,9):2,(16,1):int(neg[1])}
 assert min(a+b for (a,b),c in terms.items()if c)==8
 for h in (1,2):
  n=81-9-h;finite=6*(n-9+5);infty=8+9;bez=17*2*(10+h);assert finite+infty>bez
  print('BEZOUT',h,finite,infty,finite+infty,bez)
