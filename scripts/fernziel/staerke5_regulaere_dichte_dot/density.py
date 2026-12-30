#!/usr/bin/env python3
"""Exact local probes for compatible triples, reguli and sharpened exterior bound.
No spread catalogue and no cap register. Field arithmetic from the previous
own checker. All selected partial pseudo-arcs are verified by literal rank 6.
"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import check as c
from itertools import product,combinations
from collections import Counter
from math import comb
import random
plus,sub,neg,scale,det,mm,inv=c.plus,c.sub,c.neg,c.scale,c.det,c.mm,c.inv
fm,fi,fd,field,rank=c.fm,c.fi,c.fd,c.field,c.rank
mul,invn=c.mul,c.invn

def init(pp):
 global p,q,N,F,I,O,Kmat,ONE,Z,Frob
 c.init(pp);p=c.p;q=c.q;N=c.N;F=c.F;I=c.I;O=c.O;Kmat=c.Kmat;ONE=c.J0;Z=c.Z;Frob=c.CJ

def matkey(A):
 t=next(x for x in A if x);return scale(pow(t,-1,p),A)
def fields():
 # Literal field operators, T^2=N I. Each field has exactly the two T's.
 D={}
 for a,b,d in product(range(p),repeat=3):
  T=(a,b,d,-a%p)
  if mm(T,T)!=scale(N,I):continue
  H=frozenset(plus(scale(x,I),scale(y,T)) for x,y in F)
  assert all(det(M) for M in H-{O})
  D.setdefault(H,T)
 assert len(D)==p*(p-1)//2
 return sorted(D,key=lambda H:tuple(sorted(H)))
def triangle_patterns():
 K=fields();reps=[sorted({matkey(A) for A in H-{O}}) for H in K];scalar=matkey(I)
 # Compute all projective product patterns for three distinct fields using
 # a single lookup, not separate loops over all matrices cubed.
 owner={A:i for i,H in enumerate(reps) for A in H if A!=scalar}
 assert len(owner)==len(K)*p
 pat={};dep=ind=0
 for ia,ic in product(range(len(K)),repeat=2):
  if ia==ic:continue
  for X,Z0 in product(reps[ic],reps[ia]):
   if X==scalar or Z0==scalar:continue
   Y=matkey(mm(Z0,X));ib=owner.get(Y)
   if ib is None or ib in (ia,ic):continue
   k=(ia,ib,ic);pat.setdefault(k,[]).append((X,Z0))
 for ia,ib,ic in product(range(len(K)),repeat=3):
  if len({ia,ib,ic})!=3:continue
  dirs=[next(A for A in K[i] if A!=O and (A[0]+A[3])%p==0) for i in (ia,ib,ic)]
  r=rank(dirs);assert r in (2,3)
  P=pat.get((ia,ib,ic),[])
  assert len(P)==int(r==3),(r,P)
  if r==2:dep+=1
  else:ind+=1
 # Exhaust all partial complete-mapping supports on Fp*, <= 6 rows.
 def search(s,used_t,used_u):
  if s==p:return 0
  best=search(s+1,used_t,used_u)
  for t in range(1,p):
   u=s*t%p
   if not (used_t>>t&1 or used_u>>u&1):best=max(best,1+search(s+1,used_t|1<<t,used_u|1<<u))
  return best
 val=search(1,0,0);assert val==p-2
 print('triangle fields',len(K),'ordered distinct triples: dependent',dep,'independent',ind,'nontrivial patterns',len(pat),'max support per pattern',val)
 # A genuine incompatible triangle with all three local carriers: a,b,c
 # axes, fourth diagonal. Add points from the two projective patterns.
 ia,ib,ic=next(iter(sorted(pat)))
 X,Z0=pat[(ia,ib,ic)][0];Y=mm(Z0,X)
 assert X in K[ic] and Z0 in K[ia] and Y in K[ib]
 axes=[block(I,O,O),block(O,I,O),block(O,O,I)]
 diag=block(I,I,I)
 candidates=[(kind,block(I,scale(s,X0),scale(s*t%p,Y0)))
   for kind,(X0,Y0) in enumerate([(I,I),(X,Y)]) for s,t in product(range(1,p),repeat=2)
   if (kind,s,t)!=(0,1,1)]
 rng=random.Random(920+p);best=(0,[])
 for trial in range(25):
  pool=candidates[:];rng.shuffle(pool);pool.sort(key=lambda z:z[0]!=1) if trial==0 else None
  L=axes+[diag];kinds=[0]
  for kind,H in pool:
   if all(rank(join(A,B,H))==6 for A,B in combinations(L,2)):
    L.append(H);kinds.append(kind)
  if 1 in kinds and len(L)>best[0]:best=(len(L),L)
 assert best[0]>=5
 L=best[1];assert all(rank(join(*T))==6 for T in combinations(L,3))
 fields_found=triangle_chart(L,(0,1,2),3)
 counts=[]
 for j in range(3,len(L)):
  x,y,z=fields_found[j];assert x in K[ic] and y in K[ib] and z in K[ia]
  counts.append(int(matkey(x)!=scalar))
 assert any(counts) and len(L)-3<=2*p-4
 print('incompatible genuine PARTIAL triangle: total components',len(L),'literal triples',comb(len(L),3),'projective types',dict(sorted(Counter(counts).items())))
 # Write exact coordinates in reference output for reconstruction.
 print('partial witness (X,Y):',[(tuple(A[2]+A[3]),tuple(A[4]+A[5])) for A in L[3:]])

def block(A,B,C):return [A[:2],A[2:],B[:2],B[2:],C[:2],C[2:]]
def join(*L):return [sum((A[i] for A in L),()) for i in range(len(L[0]))]
def triangle_chart(L,abc,h):
 G=invn(join(*(L[i] for i in abc)))
 H=mul(G,L[h]);D=[inv(H[i]+H[i+1]) for i in (0,2,4)]
 out={}
 for j in range(len(L)):
  if j in abc:continue
  H=mul(G,L[j]);W=[mm(D[i],H[2*i]+H[2*i+1]) for i in range(3)]
  X,Y=mm(W[1],inv(W[0])),mm(W[2],inv(W[0]));out[j]=(X,Y,mm(Y,inv(X)))
 return out

def real_normalforms():
 c.test_regular() # real q-local N, real q+1 RS common G/CT/MR/W (three holes)
 L=[block(I,field(t),field(fm(t,t))) for t in F]
 assert all(rank(join(*T))==6 for T in combinations(L,3))
 rng=random.Random(1033+p);GL=[A for A in product(range(p),repeat=4) if det(A)]
 # Independent random basis per column (does not change any component).
 L=[mul(A,[M[:2],M[2:]]) for A,M in zip(L,[rng.choice(GL) for _ in L])]
 for _ in range(14):
  a,b,d,h=rng.sample(range(q),4);W=triangle_chart(L,(a,b,d),h)
  sets=[{A[i] for A in W.values()} for i in range(3)]
  assert all(len(s)==q-3 for s in sets)
  U=set.union(*sets);assert len(c.span_basis(U))==2
  assert any(U<=K for K in fields())
 print('q-element K-parabola: literal triples',comb(q,3),'14 arbitrary normalized triangles, all three fields equal')

def graph_to_pt(M):return (M[1],M[0]),(M[3],M[2])
def outer_bound():
 # Normalize R not containing W0. Test all nonsquare Nprime, including
 # Nprime different from original quadratic coordinate N.
 for Np in range(1,p):
  if pow(Np,(p-1)//2,p)!=p-1:continue
  G=set()
  for a,b in product(range(p),range(1,p)):
   real=(1,0,a,Np*b%p);imag=(0,1,b,a);M=mm(real,inv(imag));G.add(M)
   assert (M[0]+M[3])%p==0 and det(M)==-Np%p
  assert len(G)==q-p
  cnt=Counter((y[1]+x[0]*pow(N,-1,p))%p for x,y in map(graph_to_pt,G))
  assert sorted(cnt.values())==[1,1]+[p+1]*(p-2)
  print('outer trace fibers Nprime',Np,sorted(cnt.items()),'cap bound',2*p-2)
 # Independent affine chart audit, find actual K-direction of the
 # hyperplane rather than using the explicit canonical fiber coordinate.
 G=c.graph_nonvertical();GL=[A for A in product(range(p),repeat=4) if det(A)]
 rng=random.Random(1034+p);hits=[];points=c.parabola_points();P={c.graph_of_Kpoint(u) for u in points}
 for _ in range(30):
  L,R=rng.choice(GL),rng.choice(GL);D=tuple(rng.randrange(p) for _ in range(4))
  H={plus(D,mm(mm(L,A),R)) for A in G}
  Hlin={A for A in product(range(p),repeat=4) if sum(mm(mm(inv(L),sub(A,D)),inv(R))[i] for i in (0,3))%p==0}
  assert H<=Hlin and len(Hlin)==p**3
  Q={graph_to_pt(A) for A in Hlin};x0,y0=next(iter(Q));V={(sub(x,x0),sub(y,y0)) for x,y in Q}
  dirs=[(ONE,z) for z in F]+[(Z,ONE)]
  good=[(x,y) for x,y in dirs if all((fm(x,z),fm(y,z)) in V for z in F)]
  assert len(good)==1
  dx,dy=good[0]
  cnt=Counter(sub(fm(x,dy),fm(y,dx)) for x,y in map(graph_to_pt,H));assert sorted(cnt.values())==[1,1]+[p+1]*(p-2)
  hit=len(P&H);hits.append(hit);assert hit<=2*p-2
 print('outer affine charts',len(hits),'fiber distribution invariant; actual partial arc maximum hit',max(hits))
 # Counterprobe: square Nprime has no two degenerate fibers and its
 # trace/constant-det locus is not a regular spread chart.
 bad={A for A in product(range(p),repeat=4) if (A[0]+A[3])%p==0 and det(A)==-1%p}
 cnt=Counter((y[1]+x[0]*pow(N,-1,p))%p for x,y in map(graph_to_pt,bad))
 assert len(bad)==q+p and sorted(cnt.values())==[p+1]*p
 print('counterprobe square parameter: fibers',sorted(cnt.values()),'size',len(bad),'not regular')

def linear_constraints(Ms):
 # T=[[P,Q],[R,S]] stabilizes graph M iff R+SM-MP-MQM=0.
 # Form independent 4 x 16 equations per graph by testing unit matrices.
 rows=[]
 for M in Ms:
  cols=[]
  for j in range(16):
   U=[int(i==j) for i in range(16)];P,Q,R,S=(tuple(U[i:i+4]) for i in (0,4,8,12))
   cols.append(sub(sub(plus(R,mm(S,M)),mm(M,P)),mm(mm(M,Q),M)))
  rows.extend(zip(*cols))
 return [tuple(x) for x in rows]
def commute_constraints():
 T=field((0,1));cols=[]
 for j in range(16):
  U=[int(i==j) for i in range(16)];v=()
  for i in (0,4,8,12):
   A=tuple(U[i:i+4]);v+=sub(mm(A,T),mm(T,A))
  cols.append(v)
 return list(zip(*cols))
def opp(nu,shift=(0,0)):
 return {plus(field(shift),mm(field(t),Frob)) for t in F if c.norm(t)==nu}
def orig(nu,shift=(0,0)):return {field(plus(t,shift)) for t in F if c.norm(t)==nu}
def spread_check(S):
 assert len(S)==q+1
 assert all(det(sub(A,B)) for A,B in combinations(sorted(S-{None}),2))
def test_reguli():
 # Direct common stabilizer dimensions, including conjugated (translated)
 # opposite reguli. No candidate plane is enumerated.
 eqc=commute_constraints();dims=[]
 for nu in range(1,p):
  Ms=opp(nu);L=linear_constraints(Ms)
  assert len(Ms)==p+1 and rank(L)==12 and rank(L+eqc)==12
  dims.append(16-rank(L))
 print('opposite regulus stabilizer dimensions',dims,'all operators K-linear')
 U,V=orig(1),orig(2);A,B=opp(1),opp(2)
 assert not U&V
 L=linear_constraints(A|B);assert rank(L)==14
 R0={None}|Kmat;R1={None}|{mm(H,Frob) for H in Kmat}
 S=(R0-U-V)|A|B;spread_check(S)
 assert len(S&R1)==2*p+4 and len(R0&R1)==2
 print('coaxial two switches: intersection with alternate',len(S&R1),'common stabilizer dimension',16-rank(L))
 # Different centers need not mean noncoaxial: test a disjoint translated
 # pair, then every center/radius of a second circle in this chart.
 W=None
 for sh,nu in product(F[1:],range(1,p)):
  V=orig(nu,sh)
  if not U&V:
   B=opp(nu,sh);L=linear_constraints(A|B)
   if rank(L)==14:W=(sh,nu,V,B);break
 assert W is not None
 sh,nu,V,B=W;S=(R0-U-V)|A|B;spread_check(S)
 print('different-center disjoint regulus witness shift',sh,'norm',nu,'common stabilizer dimension',16-rank(linear_constraints(A|B)))
 # Independently enumerate local stabilizer of one opposite regulus, only
 # p^4 possibilities in a four-dimensional algebra. Every irreducible
 # T^2=N fixes exactly two original K-lines. Test literal matrices.
 count=0;both_count=0;operators=[]
 for a,b in product(F,repeat=2):
  aa=(a[0],-a[1]%p);bb=(b[0],-b[1]%p)
  P,Q,R,D=field(a),field(b),field(bb),field(aa)
  if plus(mm(P,P),mm(Q,R))!=scale(N,I) or plus(mm(P,Q),mm(Q,D))!=O or plus(mm(R,P),mm(D,R))!=O or plus(mm(R,Q),mm(D,D))!=scale(N,I):continue
  # literal condition for every line of R0
  assert all(sub(sub(plus(R,mm(D,M)),mm(M,P)),mm(mm(M,Q),M))==O for M in A)
  hits=sum(sub(sub(plus(R,mm(D,M)),mm(M,P)),mm(mm(M,Q),M))==O for M in Kmat)+int(Q==O)
  assert hits==2;count+=1;operators.append((P,Q,R,D))
  if all(sub(sub(plus(R,mm(D,M)),mm(M,P)),mm(mm(M,Q),M))==O for M in B):both_count+=1
 assert count>0 and both_count==2
 print('one opposite: irreducible local operators',count,'always two K-components; preserving different-center second',both_count)
 # Verify the circle discriminant and the simultaneous field criterion.
 counts=Counter()
 for sh,nu in product(F[1:],range(1,p)):
  V=orig(nu,sh);B=opp(nu,sh);D0=c.norm(sh)
  delta=((1-nu+D0)**2-4*D0)%p
  disjoint=not U&V
  assert disjoint==(pow(delta,(p-1)//2,p)==1)
  good=sum(all(sub(sub(plus(R,mm(D,M)),mm(M,P)),mm(mm(M,Q),M))==O for M in B) for P,Q,R,D in operators)
  assert good==2*int(disjoint),(sh,nu,good)
  counts[(len(U&V),good)]+=1
 print('different-center circle pairs: (original intersection, common irreducible operators)',sorted(counts.items()))

def graph_obstruction():
 # Graph-only relaxation with complete local two-color choices: split
 # vertices into 24+25, two copies per vertex on opposite sides. Coherent
 # triangles are impossible. Minor degrees <=16.
 n=49;a=24;b=n-a;minor=[[False]*n for _ in range(n)]
 for lo,m in ((0,a),(a,b)):
  for i,j in combinations(range(m),2):
   d=(j-i)%m;who=i if 2*d<=m else j
   minor[lo+who][lo+(j if who==i else i)]=True
 for i in range(a):
  for d in range(4):
   j=a+(i+d)%b;minor[i][j]=minor[j][i]=True
 deg=[sum(row) for row in minor];assert max(deg)<=16
 for i,j in combinations(range(n),2):
  assert ((i>=a)^minor[i][j])!=((j>=a)^minor[j][i])
 count=sum(all(minor[i][j]==minor[i][k] and minor[j][i]==minor[j][k] and minor[k][i]==minor[k][j] for _ in [0]) for i,j,k in combinations(range(n),3))
 assert count==0
 print('49-vertex graph-only counterprobe: minor degrees',dict(sorted(Counter(deg).items())),'coherent triangles',count,'mutual major edges',sum(not minor[i][j] and not minor[j][i] for i,j in combinations(range(n),2)))

def thresholds():
 print('table p,r,N,lower mutual edges,Mantel,lower common,Fbound,block,Rbound,uniform conclusion')
 for P in (5,7,11,13,17,19,23,29):
  Q=P*P
  for r in (1,2):
   d=r*(P+1)
   for n in (Q-2,Q):
    E=comb(n,2)-n*d;m=n*n//4;C=Q-3-3*d;B=Q-(3*d//2);out=2*P-2+d
    print(P,r,n,E,m,C,2*P-4,B,out,E>m and C>2*P-4 and B>out)
 for t in (2,3,4,5):print('p7 d16 matched anchors',t,'block lower',49-(t*16)//(t-1))
 # Rigidity bootstrap at b>=20: all block stars match their dominant
 # field (local 2-switch intersection <=18), then exact incidence price.
 remain=[B for B in range(20,50) if B*(34-B)<=49];assert remain==list(range(33,50))
 print('p7 2-switch bootstrap b>=20:',remain,'then exterior bound 28')

if __name__=='__main__':
 for pp in (5,7):
  init(pp);print('p',p,'q',q)
  real_normalforms();triangle_patterns();outer_bound();test_reguli()
 graph_obstruction();thresholds()
