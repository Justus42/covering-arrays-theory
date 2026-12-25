from itertools import product
from collections import defaultdict

# Exakte Exponenten-Kontrolle, unabhängig von der Ziffernargumentation.
for p in (3,5,7,11):
    for e in range(2,9):
        s=p**e
        orbit=lambda v: frozenset(v*p**k % (s-1) for k in range(e))
        groups=defaultdict(list)
        for i in range(e):
            for j in range(i,e):
                groups[orbit(p**i+p**j-1)].append((i,j))
        assert len(groups)==1+e*(e-1)//2
        for o,ij in groups.items():
            assert len(o)==e
            if ij[0][0]==0: assert len(ij)==e
            else: assert len(ij)==1
        assert p-1+2*p**(e-1)<s
print('orbit checks: 28 (p,e) pairs, OK')

# Vollständiger Spurkoeffiziententest e=2, p=3 über F9 = F3[i].
p=3
def add(a,b): return ((a%3+b%3)%3)+3*((a//3+b//3)%3)
def mul(a,b):
    x,y=a%3,a//3; u,v=b%3,b//3
    return (x*u-y*v)%3+3*((x*v+y*u)%3)
def power(a,n):
    z=1
    for _ in range(n): z=mul(z,a)
    return z
trace=lambda a:add(a,power(a,3))
assert all(trace(a)<3 for a in range(9))
count=0
for a,b,c in product(range(9),repeat=3):
    # tr(a*t+b*t^3+c*t^5), b absorbs the off-diagonal factor 2.
    zero=all(trace(add(add(mul(a,t),mul(b,power(t,3))),mul(c,power(t,5))))==0 for t in range(1,9))
    predicted=(c==0 and add(a,power(b,3))==0)
    assert zero==predicted
    count+=zero
print(f'F9 trace systems: 729 tested, zero systems {count}, OK')
