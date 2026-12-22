from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import comb, ceil, floor
from collections import Counter

def g(t): return t-2*comb(t,2)+4*comb(t,3)-t%2
def h(t): return comb(t,2)-2*comb(t,3)
def b(t): return 4*h(t)+3*g(t)
a=(0,0,4,4,16)
checks=0
for t in range(3001):
    assert 3*b(t)==t*(2*t*t-9*t+16)-9*(t%2)
    assert (g(t)==0) if t<=3 else (g(t)>0)
    for k in range(t%2,5,2):
        assert (t-k)**2 <= a[k]+b(t)
        checks+=1
assert (1-0)**2>a[0]+b(1) # negative control: parity essential
print('certificate parity cells',checks,'OK; opposite parity control fails')

def margins(q,x):
    N=q*q*(q-1)
    n4=x; n3=comb(q,3)-4*x; n2=comb(q,2)+6*x; n1=F(N,2)-4*x
    return (N-n1-n2-n3-n4,n1,n2,n3,n4)

def coupling(q,x,delta):
    n0,n1,n2,n3,n4=margins(q,x)
    return {(0,0):n0-n2-n4,(0,2):n2,(2,0):n2,(0,4):n4,(4,0):n4,
            (1,1):n1-n3+delta,(1,3):n3-delta,(3,1):n3-delta,(3,3):delta}

def verify(q,x,table):
    n=margins(q,x); N=q*q*(q-1)
    assert all(v>=0 and k%2==t%2 and 0<=k<=4 and 0<=t<=q for (k,t),v in table.items())
    for axis in (0,1):
        R=tuple(sum(v for p,v in table.items() if p[axis]==j) for j in range(5))
        assert R==n
        for m,val in enumerate((N,N,comb(q,2)*(q-1),comb(q,3))):
            assert sum(v*comb(p[axis],m) for p,v in table.items())==val
    assert sum(v*k*t for (k,t),v in table.items())==N
    assert sum(v*(k-t)**2 for (k,t),v in table.items())==2*q*(q-1)**2
    assert sum(v*g(t) for (k,t),v in table.items())==8*x
    assert sum(v*(a[k]+b(t)) for (k,t),v in table.items())==8*comb(q+1,3)+48*x

for q in range(5,1000,2):
    x=F(q*(q-1)*(q-5),72)
    verify(q,x,coupling(q,x,0))
    assert (x>F((q-1)*(q-3),6))==(q>=15)
print('exact rational tight coupling at every odd q=5..999: OK')
for q in (7,9,11,13,15,17,19):
    L=F(q*(q-1)*(q-5),72); U=F((q-1)*(q-3),6)
    print('q=',q,'exact lower',L,'ceil',ceil(L),'upper',U,'floor',floor(U))
    if q in (11,13):
        x=ceil(L); N=q*q*(q-1); n=margins(q,x)
        delta=(N-n[1]-5*n[3])/4
        assert delta.denominator==1
        tab=coupling(q,x,delta)
        verify(q,x,tab)
        assert all(v.denominator==1 for v in tab.values()) and x <= floor(U)
        print('  integer table:',[(k,t,int(v)) for (k,t),v in sorted(tab.items()) if v])

# Enumerate all Latin cubes of order 3 by concatenating Latin squares.
q=3
P=list(permutations(range(q)))
sq=[tuple(v for row in rows for v in row) for rows in product(P,repeat=q)
    if all(len({rows[i][j] for i in range(q)})==q for j in range(q))]
cubes=[sum(c,()) for c in product(sq,repeat=q) if all(len({s[i] for s in c})==q for i in range(q*q))]
assert len(sq)==12 and len(cubes)==24
idx=lambda x,y,z: 9*x+3*y+z
words=list(product(range(q),repeat=4))
Z=[w for w in words if w[0]==w[1]==0]
E=[w for w in words if w[1]==0 and w[0]!=0]
# In D = [3]^4 fix P=(0,0), P'=(1,0).
# N_P has coordinates (1,2,3), N_P' has coordinates (0,2,3).
def wp(c,w): return c[idx(w[1],w[2],w[3])]
def wpp(c,w): return c[idx(w[0],w[2],w[3])]
def partition(f,c): return frozenset(frozenset(i for i,w in enumerate(Z) if f(c,w)==a) for a in range(q))
def agree(u,v): return sum(x==y for x,y in zip(u,v))
coincident=cases=0
hist=None
for c,d in product(cubes,repeat=2):
    if partition(wp,c)!=partition(wpp,d): continue
    coincident+=1
    beta={wp(c,w):wpp(d,w) for w in Z}
    assert len(beta)==len(set(beta.values()))==q
    inv={v:u for u,v in beta.items()}
    L=[(w[1],w[2],w[3],wp(c,w)) for w in words if w[0]==0]
    Lp=[(w[0],w[2],w[3],wpp(d,w)) for w in words if w[1]==0]
    for l in (L,Lp):
        assert all(len({tuple(w[i] for i in cols) for w in l})==q**3 for cols in combinations(range(4),3))
    for w in E:
        K=(0,w[2],w[3],inv[wpp(d,w)])
        assert all(agree(v,K)<=3 for v in L if v[0]==0)
        assert all(agree(v,K)<=4 for v in L)
        x=sum(agree(v,K)==4 for v in L)
        T=[v for v in L if v[0]==0 and agree(v,K)==2]
        assert len(T)==q
        kt=Counter((agree(v,K),sum(agree(v,t)==1 for t in T)) for v in L if v[0]!=0)
        N=q*q*(q-1)
        for axis in (0,1):
            assert tuple(sum(v*comb(p[axis],m) for p,v in kt.items()) for m in range(4))==(N,N,comb(q,2)*(q-1),comb(q,3))
        assert max(k for k,t in kt)<=3 and all(k%2==t%2 for k,t in kt)
        assert sum(v*k*t for (k,t),v in kt.items())==N
        assert sum(v*g(t) for (k,t),v in kt.items())==8*x
        assert sum(v*(k-t)**2 for (k,t),v in kt.items())==2*q*(q-1)**2
        if hist is None: hist=kt
        else: assert kt==hist
        cases+=1
print('q=3 exhaustive Latin cubes:',len(cubes),'coincident pairs:',coincident,'transversals:',cases,'distribution:',sorted(hist.items()))

