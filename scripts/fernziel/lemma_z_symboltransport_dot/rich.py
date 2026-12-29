#!/usr/bin/env python3
from itertools import product,combinations
from collections import Counter
from math import comb
import random


def main():
    rng=random.Random(408)
    for p in (7,17,31,61):
        q=(p+1)//2+1;tests=0;worst=0
        for _ in range(50):
            v=rng.randrange(p);S=set(rng.sample(range(p),q));B={(x,(v*x)%p) for x in S}
            # arbitrary completion of B by off-line points, and arbitrary A
            e=[(x,y) for x,y in product(range(p),repeat=2) if y!=(v*x)%p]
            B.update(rng.sample(e,p-q));A=set(rng.sample(list(product(range(p),repeat=2)),p))
            nclass=len({(y-v*x)%p for x,y in A});D=p-nclass
            L=p*p-len({((x+u)%p,(y+w)%p) for (x,y),(u,w) in product(A,B)})
            assert (2*q-p)*D<=L;tests+=1;worst=max(worst,(2*q-p)*D)
        print('rich line projection loss',p,'line size',q,'checks',tests,'max charged',worst)
    for p in (7,17,31,101):
        # Two long parallel strips, thin condition fails and neither main line holds near all points.
        A={(x,(x+(x>=(p+1)//2))%p) for x in range(p)}
        assert len(set(x for x,y in A))==p and len(set(y for x,y in A))==p-1
        cap=max(Counter(((x-u)%p,(y-v)%p) for (x,y),(u,v) in product(A,A) if (x,y)!=(u,v)).values())
        maxi=0
        for a,b in combinations(A,2):
            dx=(a[0]-b[0])%p;dy=(a[1]-b[1])%p
            maxi=max(maxi,sum((dx*(u-a[1])-dy*(v-a[0]))%p==0 for v,u in A))
        assert cap>=p-2 and maxi==(p+1)//2
        print('thick two strips',p,'largest line',maxi,'translate cap',cap,'scalar image sizes',p,p-1)

if __name__=='__main__':main()
