"""Direct construction of the p+6 coordinate local obstruction for every odd p>=5.
Only standard library. The field block and rank1 test are independent of C++ search."""
from pathlib import Path
src=Path(__file__).with_name('check.py').read_text()
exec(src[:src.index('# Independent K25minus witness')])
def ad(p,A,B):return tuple((a+b)%p for a,b in zip(A,B))
def sc(p,A,k):return tuple(a*k%p for a in A)
def encM(p,A):return ((A[0]*p+A[1])*p+A[2])*p+A[3]
def rankp(A,p):
 A=[list(x)for x in A];r=0
 for c in range(len(A[0])):
  z=next((k for k in range(r,len(A))if A[k][c]%p),None)
  if z is None:continue
  A[r],A[z]=A[z],A[r];v=pow(A[r][c]%p,-1,p);A[r]=[x*v%p for x in A[r]]
  for z in range(r+1,len(A)):
   f=A[z][c];A[z]=[(x-f*y)%p for x,y in zip(A[z],A[r])]
  r+=1
 return r
def run(p):
 F0=F(p);N=F0.n;I=(1,0,0,1);zero=(0,0,0,0)
 mats={D(p,F0,m):m for m in range(1,F0.q)if m%p};D0=D(p,F0,1)
 T=next(T for T in product(range(p),repeat=4)if mm(p,T,T)==sc(p,I,N) and ad(p,mm(p,T,D0),mm(p,D0,T))==zero)
 def emb(v):a,b=divmod(v,p);return ad(p,sc(p,I,a),sc(p,T,b))
 def norm(v):a,b=divmod(v,p);return (a*a-N*b*b)%p
 U=[a for a in range(1,F0.q)if norm(a)==1];assert len(U)==p+1
 B=[b for b in range(1,F0.q)if norm(b)!=1][:3];assert len(B)==3
 S=[];fam=[[]for _ in range(3)]
 for a in U:
  Dm=mm(p,emb(a),D0);m=mats[Dm];S.append(m)
  for r,b in enumerate(B):
   s=F0.inv(F0.s(a,b));C=mm(p,emb(s),Dm);fam[r].append(C)
 P=[families_check(p,2,S,C)for C in fam]
 # actual local code equation y+xD_m- sum t_r C^r_m=0
 cols=[[[int(j==2*i+k)for j in range(10)]for k in range(2)]for i in range(5)]
 for j,m in enumerate(S):
  d=D(p,F0,m);rs=[]
  for k in (0,1):
   rr=[d[k],d[2+k],int(k==0),int(k==1)]
   for C in fam:rr.extend((-C[j][k]%p,-C[j][2+k]%p))
   rs.append(rr)
  cols.append(rs)
 ct=0
 for ix in combinations(range(len(cols)),5):
  assert rankp([x for i in ix for x in cols[i]],p)==10;ct+=1
 flags=[rank1(p,S,x) for x in P];assert not any(flags)
 print('p',p,'N',N,'Theta',T,'b',B,'inherited',S,'length',len(cols),'all minors',ct,'rank1 flags',*flags)
 for C in fam:print('family',*[encM(p,x)for x in C])
for p in (5,7,11):run(p)
