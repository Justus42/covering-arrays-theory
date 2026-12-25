from itertools import product
from collections import Counter

def model(n,mod,k):
    p=3; X=list(product(range(p),repeat=n)); z=(0,)*n
    def add(x,y):return tuple((a+b)%p for a,b in zip(x,y))
    def neg(x):return tuple(-a%p for a in x)
    def sub(x,y):return add(x,neg(y))
    def mul(x,y):
        a=[0]*(2*n-1)
        for i in range(n):
            for j in range(n):a[i+j]+=x[i]*y[j]
        for i in range(2*n-2,n-1,-1):
            for j,b in enumerate(mod):a[i-n+j]-=a[i]*b
        return tuple(v%p for v in a[:n])
    def power(x,e):
        a=(1,)+(0,)*(n-1)
        while e:
            if e&1:a=mul(a,x)
            x=mul(x,x);e//=2
        return a
    assert all(power(x,len(X)-1)==(1,)+(0,)*(n-1) for x in X if x!=z)
    F={x:power(x,k) for x in X}
    directions=[d for d in X if d!=z and next(t for t in d if t)!=0 and next(t for t in d if t)==1]
    constant=parallel=0; planar=True; par_dir={}
    for d in directions:
        dif=[sub(F[add(x,d)],F[x]) for x in X]
        planar &= len(set(dif))==len(X)
        S={add(add(F[x],F[add(x,d)]),F[sub(x,d)]) for x in X}
        if len(S)==1: constant+=1
        if len(S)==1 or (len(S)==2 and neg(next(iter(S))) in S):
            parallel+=1;par_dir[d]=S
    if planar:
        assert (constant==len(directions))==(parallel==len(directions))  # theorem only this direction
        assert constant==len(directions) or len(directions)-parallel>=3**(n-2)
    print(f'q={len(X)} exp={k} planar={planar} dirs={len(directions)} constant={constant} parallel={parallel} nonparallel={len(directions)-parallel} required_nonparallel={3**(n-2)}')

# Exact projective line identity and stopping-set test in PG(2,3).
X=list(product(range(3),repeat=3));z=(0,0,0)
def canon(x):return tuple(a*next(t for t in x if t)%3 for a in x)
D=[d for d in X if d!=z and canon(d)==d]; I={d:i for i,d in enumerate(D)}
lines=set()
for a,b in product(D,repeat=2):
    if a==b:continue
    V={canon(tuple((u*x+v*y)%3 for x,y in zip(a,b))) for u,v in [(1,0),(0,1),(1,1),(1,2)]}
    assert len(V)==4
    lines.add(sum(1<<I[x] for x in V))
assert len(lines)==13
counts=Counter()
for B in range(1,1<<len(D)):
    if all((B&l).bit_count()!=1 for l in lines):counts[B.bit_count()]+=1
assert min(counts)==6 and counts[6]==78
print(f'PG(2,3): stopping sets minimum {min(counts)}; {counts[min(counts)]} at minimum')
model(2,[1,0],2)
model(3,[2,2,0],4)
model(4,[2,1,0,0],14)
model(5,[1,2,0,0,0],14)
# Local obstruction to replacing the hyperplane's constant sums by parallel sums.
V=list(product(range(3),repeat=2))
Q=lambda x:((x[0]**2+x[0]*x[1])%3,(x[1]**2-x[0]*x[1])%3)
Q2=lambda x:(Q(x)[0],-Q(x)[1]%3)
for F in (Q,Q2):
    for d in V[1:]:
        assert len({tuple((a-b)%3 for a,b in zip(F(tuple((i+j)%3 for i,j in zip(x,d))),F(x))) for x in V})==9
assert all(Q2(x) in (Q(x),tuple(-v%3 for v in Q(x))) for x in V)
assert Q2((1,0))==Q((1,0)) and Q2((0,1))!=Q((0,1))
print('local sign obstruction: distinct planar quadratics on F3^2, same projective values, OK')
