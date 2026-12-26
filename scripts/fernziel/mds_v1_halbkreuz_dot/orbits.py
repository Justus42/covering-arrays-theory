from itertools import combinations_with_replacement
from collections import Counter
p=11
def canon(v):
    return min(tuple(sorted((a*x+b)%p for x in v)) for a in range(1,p) for b in range(p))
# efficiently generate histograms and canon only after marking orbits
seen=set(); P=[];T=[];R=[]
for v in combinations_with_replacement(range(p),p):
    c=Counter(v)
    m=max(c.values())
    if not (m<=3): continue
    if v in seen:continue
    orbit={tuple(sorted((a*x+b)%p for x in v)) for a in range(1,p) for b in range(p)}
    seen.update(orbit)
    if m==1:P.append(v)
    if sorted(c.values())==[1]+[2]*5:T.append(v)
    R.append(v)
print(len(P),len(T),len(R))
print('zero sum',sum(sum(v)%p==0 for v in T),sum(sum(v)%p==0 for v in R))
with open('freq.txt','w') as f:
 for v in T+R:print(*v,file=f)
