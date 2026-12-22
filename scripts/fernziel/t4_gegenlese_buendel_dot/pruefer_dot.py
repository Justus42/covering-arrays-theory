from itertools import product,combinations
from collections import Counter
import numpy as np

def fld(q):
    if q!=9:
        return lambda x,y:(x+y)%q,lambda x,y:x*y%q,lambda x:(-x)%q
    # F_9 with z^2=-1, encode a+3*b.
    return (lambda x,y:(x%3+y%3)%3+3*((x//3+y//3)%3),
            lambda x,y:((x%3)*(y%3)-(x//3)*(y//3))%3+3*(((x%3)*(y//3)+(x//3)*(y%3))%3),
            lambda x:(-x%3)+3*((- (x//3))%3))
def secants(q):
    add,mul,neg=fld(q)
    v=[(mul(x,x),x,1) for x in range(q)]
    covered={tuple(add(mul(a,u),mul(b,w)) for u,w in zip(x,y)) for x,y in combinations(v,2) for a,b in product(range(q),repeat=2)}
    miss=set(product(range(q),repeat=3))-covered
    axis={(a,0,0) for a in range(1,q)}
    assert axis<=miss
    if q>=5: assert miss==axis
    print('Fourier q=',q,'miss=',len(miss),'axis=',len(axis))

def local(q):
    add,mul,neg=fld(q); R=range(q); coeff=list(product(R,repeat=2))
    E=np.array([[add(add(mul(i,mul(x,x)),mul(s,x)),t) for x in R] for i in R for s,t in coeff]).reshape(q,q*q,q)
    X=(E[0,:,None,:]==E[1,None,:,:]).sum(axis=2)==1
    # slope-intercept transform of tangency plane; old s-group is vertical.
    inv4=next(a for a in R if mul(a,add(add(1,1),add(1,1)))==1)
    # E0-E1 has leading -1; double root iff discriminant =0:
    # (s-u)^2+4*(t-v)=0 -> t + s^2/4 = (u/2)*s+v-u^2/4
    half=add(inv4,inv4)
    for k,(s,t) in enumerate(coeff):
        newt=add(t,mul(inv4,mul(s,s)))
        for l,(u,v) in enumerate(coeff):
            assert bool(X[k,l])==(newt==add(add(mul(half,mul(u,s)),v),neg(mul(inv4,mul(u,u)))))
    B=Counter()
    for a,b in combinations(range(q*q),2):
        hit=int((E[0,a]==E[0,b]).sum())
        common=int((X[a]&X[b]).sum())
        B[hit,common]+=1
        assert common==hit
    print('local q=',q,'Desarguesian shear confirmed',sorted(B.items()))
for q in (3,5,7,9,11,13): secants(q)
for q in (3,5,7,9,11): local(q)

