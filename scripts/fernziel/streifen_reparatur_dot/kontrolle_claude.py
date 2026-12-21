import sys
from itertools import combinations
from collections import Counter
def rd(f): return [tuple(map(int,l.split())) for l in open(f) if l.strip()]
P,M,C=rd('CA45-plus.txt'),rd('CA45-minus.txt'),rd('CA35.txt')
same=all(Counter(tuple(r[i] for i in S) for r in P)==Counter(tuple(r[i] for i in S) for r in M) for k in range(1,5) for S in combinations(range(5),k))
print("alle echten Projektionsmultimengen gleich:",same, "| Arrays verschieden:", sorted(P)!=sorted(M))
for n,A in (("35",C),("45+",P),("45-",M)):
    md=min(sum(a!=b for a,b in zip(x,y)) for x,y in combinations(A,2)); print(n,"Mindestabstand",md)
