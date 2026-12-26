from itertools import product,combinations
p=5;M=list(product(range(p),repeat=4));N=len(M);W=(N+63)//64
def enc(x):return sum(a*p**(3-i) for i,a in enumerate(x))
def det(a):return (a[0]*a[3]-a[1]*a[2])%p
def mm(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%p for i in range(2) for j in range(2))
def inv(a):return tuple(x*pow(det(a),-1,p)%p for x in (a[3],-a[1],-a[2],a[0]))
def diff(a,b):return tuple((a[i]-b[i])%p for i in range(4))
ok=[set(j for j,b in enumerate(M) if det(diff(a,b))) for a in M]
mi=[enc(inv(a)) if det(a) else -1 for a in M]
def decode(l):
 it=iter(l.split());D=[]
 for j in range(24):
  a=int(next(it))
  if a>=0:D.append({a})
  else:
   d=set()
   for w in range(W):
    a=int(next(it),16)
    d.update(w*64+b for b in range(64) if a>>b&1)
   D.append(d)
 return D
R=list(map(decode,open('work/0.fastrec')))
gfirst=gac=0
for i,j in combinations(range(len(R)),2):
 A,B=R[i],R[j]
 if not all(any(ok[a]&B[k] for a in A[k]) for k in range(3,24)):continue
 Q=[{enc(mm(M[a],M[mi[b]])) for a in A[k] for b in B[k]} for k in range(2,24)]
 pairs=[(u,v) for u,v in combinations(range(len(Q)),2) if len(Q[u])==len(Q[v])==1 and not (ok[next(iter(Q[u]))]&Q[v])]
 if pairs:
  if not gfirst:
   u,v=pairs[0];a=next(iter(Q[u]));b=next(iter(Q[v]))
   print('singleton certificate',i,j,'positions',u+2,v+2,'matrices',M[a],M[b],'difference determinant',det(diff(M[a],M[b])));gfirst=1
  continue
 if not gac:
  print('non-singleton AC example',i,j,'initial sizes',list(map(len,Q)))
  done=False
  while not done:
   change=False
   for u,v in product(range(len(Q)),repeat=2):
    if u==v:continue
    D={a for a in Q[u] if ok[a]&Q[v]}
    if D!=Q[u]:
     print(' remove at',u+2,'because of',v+2,':',len(Q[u]),'->',len(D));Q[u]=D;change=True
    if not D:done=True;break
   assert change
  gac=1
 if gfirst and gac:break
assert gfirst and gac
