#!/usr/bin/env python3
from itertools import product,combinations
from math import comb
from collections import Counter
from fractions import Fraction

def plus(a,b,p):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
def sub(a,b,p):return ((a[0]-b[0])%p,(a[1]-b[1])%p)
def image(p,i):return {(x,(i+1)*x%p) for x in range(1,p)}|{(0,1)}
def greedy(h,total):
    n=0
    for cap,w in sorted(h.items(),reverse=True):
        if cap==0:break
        if total<=cap*w:return n+(total+cap-1)//cap
        total-=cap*w;n+=w
    raise ValueError('not enough')

def main():
    for p in (5,7,11,31,101,1009):
        s=p-2;Q=p**s;D=s
        Ltot=comb(s,2)*(2*p-3);holes=Ltot*Q//(p*p)
        H=Counter()
        for b in range(s+1):
            cap=min(comb(s,2),s-1+D+s*b)
            H[cap]+=(p*p-1)*comb(s,b)*(p-1)**(s-b)
        assert sum(H.values())==(p*p-1)*Q
        low=greedy(H,holes)
        # Return rounded down decimal as integer to avoid huge fractions for p=1009.
        print('one outlier per line',p,'pair holes',2*p-3,'minimum L/Q per 10^6',low*10**6//Q,'minimum pL/Q per 10^3',low*p*1000//Q)
        if p<=31:
            pairs={}
            for i,j in combinations(range(s),2):
                A=image(p,i);B=image(p,j);C={plus(a,b,p) for a,b in product(A,B)};assert len(C)==p*p-(2*p-3);pairs[i,j]=C
            assert Ltot==sum(p*p-len(c) for c in pairs.values())
        if p<=7:
            actual=Counter()
            for x in product(range(p),repeat=s):
                B=[(v,(i+1)*v%p) if v else (0,1) for i,v in enumerate(x)]
                b=x.count(0);bound=min(comb(s,2),s-1+D+s*b)
                for r in product(range(p),repeat=2):
                    if r==(0,0):continue
                    h=sum(plus(plus(r,B[i],p),B[j],p) not in C for (i,j),C in pairs.items());assert h<=bound;actual[h]+=1
            assert sum(actual.values())==sum(H.values());ll=greedy(actual,holes);assert ll>=low
            print('actual capacity histogram',p,sorted(actual.items()),'exact relaxation L/Q',str(Fraction(ll,Q)))

if __name__=='__main__':main()
