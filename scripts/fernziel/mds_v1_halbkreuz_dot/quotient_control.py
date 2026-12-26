# Check the exact quotient/lift equivalence in tiny instances.
from itertools import product,combinations
from collections import Counter
def run(p):
    def mod(v):return tuple(x%p for x in v)
    def sub(v,w):return mod(x-y for x,y in zip(v,w))
    def add(v,w):return mod(x+y for x,y in zip(v,w))
    def norm(v):return mod(x-v[-1] for x in v)
    def moment(v,k):return sum(x*i**k for i,x in enumerate(v))%p
    Q=[(*v,-sum(v)%p,0) for v in product(range(p),repeat=p-2)]
    F=[v for v in Q if moment(v,1)==0]
    S=[norm(tuple(int(j==i)-int(j==p-1) for j in range(p))) for i in range(p)]
    tile=Counter(add(x,s) for x in F for s in S)
    assert len(tile)==len(Q) and set(tile.values())=={1}
    def lift(x,t):return mod(v+t for v in x)
    def colors(x):return (moment(x,2),moment(x,3)) if p>3 else (x[-1],x[-1])
    center=[lift(x,t) for x in F for t in range(p)]
    C=[x+colors(x) for x in center]
    a=sum(sum(x!=y for x,y in zip(u,v))<5 for u,v in combinations(C,2))
    b=0
    for u,v in combinations(F,2):
        w=sub(u,v)
        near=[(s,p-k) for s,k in Counter(w).items() if p-k<=4]
        if p>=9:assert len(near)<=1
        for s,d in near:
            for t in range(p):
                c=colors(lift(u,t));e=colors(lift(v,(t+s)%p))
                if d+sum(x!=y for x,y in zip(c,e))<5:b+=1
    # In the small p controls same-orbit pairs must be checked as well.
    for u in F:
        for t,s in combinations(range(p),2):
            c=colors(lift(u,t));e=colors(lift(u,s))
            if p+sum(x!=y for x,y in zip(c,e))<5:b+=1
    assert a==b
    return len(Q),len(F),a
assert run(3)==(3,1,0)
print('Quotient controls p3,p5:',run(3),run(5))
