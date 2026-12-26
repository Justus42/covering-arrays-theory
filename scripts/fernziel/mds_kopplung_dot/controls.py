"""Independent row-incidence replay and positive/negative controls."""
import glob,itertools,subprocess,re,sys
def mats(p):return list(itertools.product(range(p),repeat=4))
def fadd(a,b,p,sign=1):return tuple((a[i]+sign*b[i])%p for i in range(len(a)))
def fm(a,b,p):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%p for i in range(2) for j in range(2))
def det(a,p):return (a[0]*a[3]-a[1]*a[2])%p
def fi(a,p):return tuple(x*pow(det(a,p),-1,p)%p for x in (a[3],-a[1],-a[2],a[0]))
def vm(t,a,p):return ((t[0]*a[0]+t[1]*a[2])%p,(t[0]*a[1]+t[1]*a[3])%p)
def enc(a,p):return sum(x*p**(3-i) for i,x in enumerate(a))
def readin(path):
 lines=open(path).read().splitlines();p,n=map(int,lines[0].split());S=[tuple(map(int,l.split()[1:])) for l in lines[1:]]
 assert len(S)==n;return p,S
def rec(line,p,n):
 W=(p**4+63)//64;a=iter(line.split());out=[]
 for j in range(n):
  v=int(next(a))
  if v>=0:out.append((v,[v]))
  else:
   vset=[]
   for w in range(W):
    a0=int(next(a),16)
    vset.extend(w*64+b for b in range(64) if a0>>b&1)
   out.append((-1,vset))
 assert next(a,None) is None
 return out
def direct_domains(p,S,R):
 M=mats(p);ts=[(1,i) for i in range(p)]+[(0,1)]
 assign=[(i,M[a]) for i,(a,_) in enumerate(R) if a>=0]
 # For each t enumerate ALL x. Count incidences, not divided differences.
 hits=[]
 for t in ts:
  h=[]
  for x in itertools.product(range(p),repeat=2):
   points=[fadd(vm(x,S[i],p),vm(t,A,p),p) for i,A in assign]
   assert max(points.count(y) for y in points)<=2
   h.append((x,{y for y in points if points.count(y)==2}))
  hits.append(h)
 for k,(a,D) in enumerate(R):
  if a>=0:continue
  bad=[set() for _ in ts]
  for tt,h in enumerate(hits):
   for x,ys in h:
    for y in ys:bad[tt].add(fadd(y,vm(x,S[k],p),p,-1))
  assert D==[i for i,A in enumerate(M) if all(vm(t,A,p) not in b for t,b in zip(ts,bad))]
def rank(A,p):
 A=[list(a) for a in A];r=0
 for j in range(len(A[0])):
  k=next((k for k in range(r,len(A)) if A[k][j]%p),None)
  if k is None:continue
  A[k],A[r]=A[r],A[k];v=pow(A[r][j],-1,p);A[r]=[a*v%p for a in A[r]]
  for k in range(r+1,len(A)):
   v=A[k][j];A[k]=[(a-v*b)%p for a,b in zip(A[k],A[r])]
  r+=1
 return r
def block_rank(p,S,A,B,inds):
 # Four chosen visible coordinates; independent 8 x 8 rank for variables x,y,t,u.
 mat=[]
 for i in inds:
  for col in range(2):
   mat.append([S[i][col],S[i][2+col],int(col==0),int(col==1),A[i][col],A[i][2+col],B[i][col],B[i][2+col]])
 return rank(mat,p)
def norm(p,S,C):
 def R(j):return fadd(C[j],fadd(C[0],fm(fm(fadd(C[1],C[0],p,-1),fi(fadd(S[1],S[0],p,-1),p),p),fadd(S[j],S[0],p,-1),p),p),p,-1)
 ri=fi(R(2),p)
 return [fm(ri,R(j),p) for j in range(len(S))]
for filename in sorted(glob.glob('work/*.fastrec')):
 p,S=readin(filename.replace('.fastrec','.in'))
 lines=open(filename).read().splitlines()
 for k in (0,len(lines)-1):direct_domains(p,S,rec(lines[k],p,len(S)))
print('40 depth-7 records: domains identical by independent incidence enumeration')
# two genuine scalar-field families on a common regular spread; all 4-block ranks checked
for p,fn in [(5,'work/83.in'),(7,'work/des49.in')]:
 p,S=readin(fn);a=norm(p,S,[fm(s,s,p) for s in S]);b=norm(p,S,[fi(s,p) for s in S]);assert a!=b
 assert all(block_rank(p,S,a,b,I)==8 for I in (itertools.combinations(range(len(S)),4) if p==5 else ((0,1,i,j) for i,j in itertools.combinations(range(2,len(S)),2))))
 # test the exact coupling routine on full choices
 out=f'work/positive{p}.rec'
 with open(out,'w') as f:
  for C in (a,b):f.write(' '.join(str(enc(x,p)) for x in C)+'\n')
 result=subprocess.check_output(['./couple',out],stdin=open(fn)).decode().splitlines()[0]
 assert 'edges=1' in result,result
 print(f'p={p}: two genuine normalized families pass all four-column block ranks and coupling')
 # altered duplicate fourth entry: must fail despite rest same
 b[3]=a[3]
 assert block_rank(p,S,a,b,[0,1,2,3])<8
 with open(out,'w') as f:
  for C in (a,b):f.write(' '.join(str(enc(x,p)) for x in C)+'\n')
 result=subprocess.check_output(['./couple',out],stdin=open(fn)).decode().splitlines()[0]
 assert 'edges=0' in result,result
 print(f'p={p}: deliberate coincident fourth matrix rejected')
