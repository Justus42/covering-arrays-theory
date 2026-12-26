from itertools import product,combinations
p=11
Q={x*x%p for x in range(1,p)}
z=next(x for x in range(2,p) if pow(x,5,p)==1)
P=[pow(z,i,p)for i in range(5)];R=[pow(z,-i,p)for i in range(5)]
C=[]
for v in product(range(p),repeat=4):
 c=v+(-sum(v)%p,)
 a=sum(x*y for x,y in zip(c,P))%p;b=sum(x*y for x,y in zip(c,R))%p
 if a*b%p==0 and (a==0 or a in Q) and (b==0 or b not in Q): C.append(c)
print(len(C),P,R)
for i in range(5):
 S=[tuple(c[j]for j in range(5)if j!=i)for c in C if c[i]==0]
 assert len(S)==p*p and all(len({(v[a],v[b])for v in S})==p*p for a,b in combinations(range(4),2))
 A={(x,y):z for x,y,z,w in S};a,b=A[1,0],A[0,1]
 print(i,a,b,sum(z!=(a*x+b*y)%p for (x,y),z in A.items()))
def transversals(S):
 rows=[[v for v in S if v[0]==x]for x in range(p)]
 out=[]
 def dfs(xs,used,tab):
  if not xs:out.append(tuple(tab));return
  def opts(i):return [v for v in rows[i] if all(not(used[j]>>v[j+1]&1)for j in range(3))]
  opt,i=min((len(opts(i)),i)for i in xs)
  for v in opts(i):
   dfs(xs-{i},[used[j]|1<<v[j+1]for j in range(3)],tab+[v])
 dfs(set(range(p)),[0]*3,[])
 return out
for i in range(5):
 S=[tuple(c[j]for j in range(5)if j!=i)for c in C if c[i]==0]
 T=transversals(S); print('transversals',i,len(T),flush=True)
 counts={c:sum(c in tr for tr in T)for c in S}
 print('per point',sorted(set(counts.values())),flush=True)
def resolutions(S,T):
 ids={c:i for i,c in enumerate(S)}
 masks=[sum(1<<ids[v]for v in tr)for tr in T]
 full=(1<<len(S))-1
 cont=[[m for m in masks if m>>i&1]for i in range(len(S))]
 out=[]
 def dfs(left,chosen):
  if not left:out.append(tuple(chosen));return
  opts=min(([m for m in cont[i]if m&left==m]for i in range(len(S))if left>>i&1),key=len)
  for m in opts:dfs(left^m,chosen+[m])
 dfs(full,[])
 return out
for i in range(5):
 S=[tuple(c[j]for j in range(5)if j!=i)for c in C if c[i]==0]
 T=transversals(S);R=resolutions(S,T)
 print('resolutions',i,len(R),'pairs',sum(all((a&b).bit_count()==1 for a in x for b in y)for j,x in enumerate(R)for y in R[j+1:]))
