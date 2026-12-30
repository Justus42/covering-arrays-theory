from itertools import product,combinations
from collections import Counter
from fractions import Fraction
def comp(n,k):
 if k==1:yield (n,);return
 for a in range(n+1):
  for b in comp(n-a,k-1):yield (a,)+b
def sol(a):
 K=[[Fraction(a[(i-j)%7])for j in range(7)]+[Fraction(7-(i==0))]for i in range(7)]
 for j in range(7):
  i=next((i for i in range(j,7)if K[i][j]),None);assert i is not None
  K[j],K[i]=K[i],K[j];p=K[j][j];K[j]=[x/p for x in K[j]]
  for i in range(7):
   if i!=j and K[i][j]:
    p=K[i][j];K[i]=[x-p*y for x,y in zip(K[i],K[j])]
 b=tuple(K[i][-1]for i in range(7))
 if any(x<0 or x.denominator!=1 for x in b):return None
 return tuple(map(int,b))
H=Counter();ex={}
for a in comp(6,7):
 b=sol(a)
 if b is None:continue
 assert sum(b)==8 and all(sum(a[j]*b[(i-j)%7]for j in range(7))==7-(i==0)for i in range(7))
 key=(tuple(sorted(a)),tuple(sorted(b)));H[key]+=1;ex.setdefault(key,(a,b))
print('near-factor cyclic profiles',len(H),sum(H.values()))
for k,v in sorted(H.items()):print(k,v,ex[k])
# Direction count of seven-point graph, f(0)=f(1)=0.
H=Counter()
for v in product(range(7),repeat=5):
 f=(0,0)+v
 h={((f[j]-f[i])*pow(j-i,-1,7))%7 for i,j in combinations(range(7),2)}
 H[len(h)]+=1
print('normalized seven-point graph direction counts',sorted(H.items()))
assert H[1]==1 and all(k>=5 for k in H if k!=1)
