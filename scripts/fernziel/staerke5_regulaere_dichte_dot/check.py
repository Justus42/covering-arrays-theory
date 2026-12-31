#!/usr/bin/env python3
"""Carrier tests in genuine local pseudo-arcs and constructed regular spreads.
No cap registers, no plane-catalog enumeration."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from itertools import product,combinations
from collections import Counter
import random
import base as b
plus,sub,neg,scale,det,mm,inv,col=b.plus,b.sub,b.neg,b.scale,b.det,b.mm,b.inv,b.col
fm,fi,fd,field,rank=b.fm,b.fi,b.fd,b.field,b.rankmod
def init(pp):
 global p,q,N,F,I,O,Z,J0,Kmat,CJ,INF
 p=b.p=pp;q=p*p;N=b.N=next(x for x in range(2,p)if pow(x,(p-1)//2,p)==p-1)
 F=b.F=list(product(range(p),repeat=2));Z=b.Z=(0,0);J0=b.J0=(1,0);I=b.I=field(J0);O=b.Zmat=field(Z);Kmat=b.Kmat={field(x)for x in F}
 CJ=(1,0,0,p-1);INF=None
def tr(a):return a[0],a[2],a[1],a[3]
def norm(x):return (x[0]*x[0]-N*x[1]*x[1])%p
def dd(A,B,i,j,k):
 return b.blockrank([[sub(A[j],A[i]),sub(A[k],A[i])],[sub(B[j],B[i]),sub(B[k],B[i])]])==4
def exact(A,B):
 n=len(A)
 for i,j in combinations(range(n),2):
  assert det(sub(A[i],A[j])) and det(sub(B[i],B[j]))
 for i,j,k in combinations(range(n),3):assert dd(A,B,i,j,k)
 Q=[[None]*n for _ in range(n)]
 for i,j in combinations(range(n),2):Q[i][j]=Q[j][i]=neg(mm(sub(A[j],A[i]),inv(sub(B[j],B[i]))))
 # The two-star reconstruction, exact common gauge.
 for i in range(2,n):
  bj=mm(inv(sub(Q[0][i],Q[1][i])),sub(Q[0][1],Q[1][i]))
  assert bj==mm(sub(B[i],B[0]),inv(sub(B[1],B[0])))
  assert neg(mm(Q[0][i],bj))==mm(sub(A[i],A[0]),inv(sub(B[1],B[0])))
 return Q
def span_basis(vectors):
 B=[]
 for v in vectors:
  if any(v) and rank(B+[v])>len(B):B.append(v)
 return B
def span(B):
 return {tuple(sum(t*v[i]for t,v in zip(a,B))%p for i in range(len(B[0])))for a in product(range(p),repeat=len(B))} if B else {()}
def qform(v):
 a,b,c,d,e,f,g,h=v
 # columns of symplectic stacked block: (a,c,e,g), (b,d,f,h)
 return (a*f+c*h-e*b-g*d)%p
def quadtest(A,B):
 T=span_basis([sub(A[i],A[0])+sub(B[i],B[0]) for i in range(1,len(A))])
 assert all(qform(v)==0 for v in T)
 assert all(qform(plus(v,w))==0 for v,w in combinations(T,2))
 ranks=[rank([tuple((v[2*i]*x[0]+v[2*i+1]*x[1])%p for i in range(4))for v in T])for x in [(1,t)for t in range(p)]+[(0,1)]]
 return len(T),ranks
def mul(A,B):
 return [tuple(sum(x*y for x,y in zip(r,c))%p for c in zip(*B)) for r in A]
def invn(A):
 n=len(A);H=[list(r)+[int(i==j)for j in range(n)]for i,r in enumerate(A)]
 for i in range(n):
  j=next(j for j in range(i,n)if H[j][i]);H[i],H[j]=H[j],H[i];H[i]=list(scale(pow(H[i][i],-1,p),H[i]))
  for j in range(n):
   if j!=i:H[j]=list(sub(H[j],scale(H[j][i],H[i])))
 return [tuple(r[n:])for r in H]
def smallblocks(M):
 return [M[0]+M[1],M[2]+M[3]]
def dual(a,b0):return [tuple(I[:2]),tuple(I[2:]),tuple(a[:2]),tuple(a[2:]),tuple(b0[:2]),tuple(b0[2:])]
def reanchor(A,B):
 L=[dual(a,b0)for a,b0 in zip(A,B)];T=[L[0][i]+L[1][i]+L[2][i]for i in range(6)];G=invn(T)
 # All these blocks are K-lines in a common structure with action
 # e1 -> e2, e2 -> N e1. Hence relative graph matrices commute with R.
 R=(0,N,1,0);K={plus(scale(a,I),scale(b,R))for a,b in F}
 for i in range(3,len(L)):
  W=mul(G,L[i]);C=[tuple(W[j]+W[j+1])for j in (0,2,4)]
  assert all(det(c)for c in C)
  M=mm(C[1],inv(C[0]));D=mm(C[2],inv(C[0]))
  assert M in K and D in K
 return len(L)-3
def test_regular():
 X=[x for x in F if x not in (Z,J0)]
 A=[field(x)for x in X];B=[field(fi(x))for x in X];Q=exact(A,B)
 H=span_basis([Q[i][j]for i,j in combinations(range(len(A)),2)])
 assert len(H)==2 and span(H)==Kmat
 print('genuine q-Fastebene: visible',len(X),'all DD',len(list(combinations(X,3))),'common carrier rank',len(H))
 # Genuine common three-family RS code length q+1, not q+2.
 S,C,V=b.rs_model();D,E=b.edge_data(S,C);assert all(x in Kmat for fam in D+E for row in fam for x in row if x is not None)
 c=b.exact_common_transport(S,C,D,E);w=b.check_pivots(S,C,D)
 rng=random.Random(44+p);n=len(S);nmr=Counter()
 for k in (1,2,3):
  for _ in range(100):
   L=tuple(rng.sample(range(n),k+2))
   for R in combinations(range(3),k):assert b.check_rank(D,R,L);nmr[k]+=1
 print('genuine RS q+1, G/CT/MR/W (three holes):',c,w,sorted(nmr.items()))
def parabola_points():
 # A Baer subline of forbidden slopes. A real K-arc, with all pairs and
 # triples with the non-K star also independent.
 return [(t,fm(t,t))for t in F if 1<=t[1]<=(p-1)//2]
def from_Kpoint(u):
 x,y=u
 A=(x[0],N*x[1]%p,y[0],N*y[1]%p)
 im=(x[1],x[0],y[1],y[0])
 J=(0,1,p-1,0)
 B=mm(J,im)
 return A,B
def rank3_witness():
 # Explicit 4-space of matrices H=(x,y) with x=(a,c,0,d),
 # y=(e,0,c,-a) in symplectic basis e1,e2,f1,f2.
 V=[]
 for i in range(4):
  a,c,d,e=[int(i==j)for j in range(4)]
  V.append((a,e,c,0,0,c,d,-a%p))
 assert all(qform(v)==0 for v in V)and all(qform(plus(x,y))==0 for x,y in combinations(V,2))
 ranks=[rank([tuple((v[2*i]*w[0]+v[2*i+1]*w[1])%p for i in range(4))for v in V])for w in [(1,t)for t in range(p)]+[(0,1)]]
 assert ranks==[3]*(p+1)
 # On the c=0 subspace both columns are in <e1,f2>.
 for a,d,e in product(range(p),repeat=3):
  X=(a,e,0,0,0,0,d,-a%p)
  assert X[2:6]==(0,0,0,0)
 print('singular-pencil control: all evaluation ranks',ranks,'same c differences in fixed 2-space, arc limit',2*p)
def test_plane():
 X=parabola_points();P=[from_Kpoint(u)for u in X];A,B=map(list,zip(*P));Q=exact(A,B)
 assert all(x==tr(x)for row in Q for x in row if x is not None)
 H=span_basis([x for row in Q for x in row if x is not None])
 d,r=quadtest(A,B);assert d==4 and set(r)=={4}
 # Each original vertex has slopes spanning a 3-space (not a single
 # 2D carrier). The clique is nevertheless K-linear intrinsically.
 per=[len(span_basis([x for x in row if x is not None]))for row in Q]
 assert min(per)==3 and len(H)==3
 count=reanchor(A,B)
 print('genuine partial Fastebene, Baer old anchors: visible',len(X),'DD',len(list(combinations(X,3))),'edge span',len(H),'star spans',sorted(set(per)),'singular-space dim/evaluation ranks',d,r,'K-reanchored indices',count)
 rank3_witness()
def graph_of_Kpoint(u):
 x,y=u
 return (x[1],x[0],y[1],y[0]) # coordinates imag(lambda*x), imag(lambda*y)
def trace(a):return (a[0]+a[3])%p
def graph_nonvertical():
 # R regular on K'^2, W0=Fp^2, chart relative theta' Fp^2.
 H=set()
 for a in range(p):
  for v in range(1,p):
   iv=pow(v,-1,p)
   g=((-a*iv)%p,iv,(v*N-a*a*iv)%p,a*iv%p)
   # Independent graph calculation from the actual K'-line (1,a+v theta).
   real=(1,0,a,N*v%p);imag=(0,1,v,a)
   assert mm(real,inv(imag))==g
   assert trace(g)==0 and det(g)==(-N)%p
   H.add(g)
 assert len(H)==p*p-p
 assert all(det(sub(a,b))for a,b in combinations(H,2))
 return H
def linekey(L):
 # Here use all nonzero slopes, only for the two selected regular spreads.
 return frozenset(L)
def check_outer():
 X=parabola_points();G={graph_of_Kpoint(u):u for u in X};assert len(G)==len(X)
 # Literal 6x6 independence of the dual pseudo-arc including the
 # non-K plane L_u=<e1_real,e2_real>, not just its matrix shadow.
 Lu=[(0,0),(0,0),(1,0),(0,0),(0,1),(0,0)]
 L=[]
 for x,y in X:
  H=[(1,0),(0,1),(x[0],N*x[1]%p),(x[1],x[0]),(y[0],N*y[1]%p),(y[1],y[0])]
  assert H[3]+H[5]==graph_of_Kpoint((x,y));L.append(H)
 for i,j in combinations(range(len(L)),2):
  assert rank([Lu[k]+L[i][k]+L[j][k]for k in range(6)])==6
 for i,j,k in combinations(range(len(L)),3):
  assert rank([L[i][h]+L[j][h]+L[k][h]for h in range(6)])==6
 # Every pair projection at the actual non-K star is disjoint.
 assert all(det(sub(a,b))for a,b in combinations(G,2))
 # Two actual regular spread charts: W0 contained, or not contained.
 R0=Kmat;R1=graph_nonvertical();rng=random.Random(113+p)
 vals=[[],[]]
 # 40 chart changes preserving W0. Real components may move by translation.
 # For R1 all graphs lie in an affine hyperplane; count and verify its
 # preimage's trace equation is a union of p parallel K-lines.
 GL=[a for a in product(range(p),repeat=4)if det(a)]
 for s in range(40):
  L=rng.choice(GL);R=rng.choice(GL);D=tuple(rng.randrange(p)for _ in range(4))
  for j,T in enumerate((R0,R1)):
   H={plus(D,mm(mm(L,a),R))for a in T}
   B=span_basis([sub(a,next(iter(H)))for a in H]);assert len(B)==2+j
   hit=len(set(G)&H);vals[j].append(hit)
   assert hit<=(p+1 if j==0 else 2*p)
   if j==1:
    # independent verification of trace condition under chart recoding
    Hlin={x for x in product(range(p),repeat=4)if trace(mm(mm(inv(L),sub(x,D)),inv(R)))==0}
    assert H<=Hlin and len(Hlin)==p**3
    # Map hyperplane to K^2 via inverse of graph map.
    pp=[( (x[1],x[0]),(x[3],x[2]) ) for x in Hlin]
    diff=[(sub(a,pp[0][0]),sub(c,pp[0][1]))for a,c in pp]
    # unique K-direction fully in this Fp-hyperplane
    V=set(diff);directions=[]
    for z in [(J0,x)for x in F]+[(Z,J0)]:
     if all((fm(v,z[0]),fm(v,z[1]))in V for v in F):directions.append(z)
    assert len(directions)==1
    d=directions[0]
    # K-linear functional vanishing on direction (det with d).
    fibers=Counter(sub(fm(a,d[1]),fm(c,d[0]))for a,c in pp)
    assert len(fibers)==p and set(fibers.values())=={q}
    assert max(Counter(sub(fm(a,d[1]),fm(c,d[0]))for a,c in X if graph_of_Kpoint((a,c))in Hlin).values(),default=0)<=2
 print('genuine partial arc + non-K star: components',len(X),'literal triples',len(list(combinations(range(len(X)+1),3))),'outer regular charts max hit',max(vals[0]),max(vals[1]),'limits',p+1,2*p,'40 chart changes each')
def spread_component(A):
 if A is None:return [(0,0),(0,0),(1,0),(0,1)]
 return [(1,0),(0,1),tuple(A[:2]),tuple(A[2:])]
def chart(S,a,c):
 L,R=spread_component(a),spread_component(c);G=invn([L[i]+R[i]for i in range(4)])
 out={}
 for A in S:
  if A==a or A==c:continue
  C=mul(G,spread_component(A));X=C[0]+C[1];Y=C[2]+C[3]
  assert det(X) and det(Y)
  out[A]=mm(Y,inv(X))
 return out
def test_markings():
 # The actual André spread (two carrier types), not a Fastebene.
 sw={1,2} if p>=5 else {1}
 once=[{1},sw,set(range(1,p//2+1))]
 for W in once:
  S={None}|{mm(CJ,field(x)) if norm(x) in W else field(x) for x in F}
  assert len(S)==q+1
  assert all(det(sub(a,c))for a,c in combinations(sorted(S-{None}),2))
  R0={None}|Kmat
  R1={None}|{mm(CJ,x)for x in Kmat}
  assert R0&R1=={None,O}
  inherited=sorted(S&R0-{None,O});switched=sorted(S&R1-{None,O})
  pairs=[(O,None),(inherited[0],inherited[1]),(inherited[0],switched[0]),(switched[0],switched[1])]
  stats=[]
  for a,c in pairs:
   # The majority carrier's inherent regular incidence is not preserved
   # as a linear carrier unless both axes contained. Direct chart on actual spread.
   Q=chart(S,a,c)
   arr=[Q[x]for x in inherited if x not in (a,c)]
   d=len(span_basis(arr))
   stats.append((a in R0 and c in R0,d,len(arr)))
   if a in R0 and c in R0:assert d==2
  # Large scalar field-conjugation subgroup preserves André mixture, but
  # can have balanced switch classes; the whole K* acts with small norm orbits.
  for u in sorted(Kmat-{O}):
   assert {mm(mm(u,x),inv(u))for x in S if x is not None}==S-{None}
  print('Andre constructed norm switches',sorted(W),'carrier visible sizes',len(inherited),len(switched),'axis marking (majority contains both, span, count)',stats,'K* conjugation order',q-1)
def thresholds():
 from math import ceil
 def N0(p,d):
  q=p*p;return ((q-1-d)*(q-2-d)+q-2)//(q-1)
 def row(p,r,adapt):
  q=p*p;d=r*(p+1);n=N0(p,d)if adapt else q-2;B=n-p+2-7*d
  return n,B,B>=max(2*p+1,d+p+3),B>min(2*p+d,4*p)
 for p0 in (5,7,11,13,17,19,23,29,31):
  print('threshold',p0,[(r,a,row(p0,r,a))for r in (1,2)for a in (False,True)])
 for r in (1,2):
  for adapt in (False,True):
   # Each sufficient inequality is eventually increasing after these
   # thresholds (quadratic vs linear, adaptive ceil correction >=0).
   print('sufficient first tested prime',r,adapt,next(p0 for p0 in (5,7,11,13,17,19,23,29,31,37,41)if row(p0,r,adapt)[3]))
if __name__=='__main__':
 for pp in (5,7):
  init(pp);print('p',p,'q',q)
  test_regular();test_plane();check_outer();test_markings()
 thresholds()
