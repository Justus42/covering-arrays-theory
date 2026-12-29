#!/usr/bin/env python3
from itertools import product,combinations
from fractions import Fraction

def make(p):
    assert p%8==5;g=p-1;m=g//4;assert m%2
    alpha4=(0,2,3,1)
    def add(x,y):return ((x//m)^(y//m))*m+(x%m+y%m)%m
    def alpha(x):return alpha4[x//m]*m+(2*(x%m))%m
    def tau1(x):return alpha4[x//m]*m+x%m
    def tau2(x):return (x//m)*m+(pow(2,-1,m)*(x%m))%m if m>1 else x
    L=[[add(x,y) for y in range(g)] for x in range(g)]
    R=[[add(x,alpha(y)) for y in range(g)] for x in range(g)]
    assert len({(L[x][y],R[x][y]) for x,y in product(range(g),repeat=2)})==g*g
    def prolong(A,tau):
        tt=[tau(x) for x in range(g)];v=[A[x][tt[x]] for x in range(g)];assert len(set(tt))==len(set(v))==g
        out=[r+[None] for r in A]+[[None]*p]
        for x,t in enumerate(tt):out[x][t]=g;out[x][g]=v[x];out[g][t]=v[x]
        out[g][g]=g
        assert all(set(r)==set(range(p)) for r in out) and all({out[x][y] for x in range(p)}==set(range(p)) for y in range(p))
        return out
    return prolong(L,tau1),prolong(R,tau2)

def cyc(P):
    seen=set();c=[]
    for i in range(len(P)):
        if i in seen:continue
        j=i;n=0
        while j not in seen:seen.add(j);n+=1;j=P[j]
        c.append(n)
    return sorted(c)

def main():
    for p in (5,13,29,53,101,149):
        L,R=make(p);g=p-1
        C={(x,y,L[x][y],R[x][y]) for x,y in product(range(p),repeat=2)};Q=p*p
        missing=set(product(range(p),repeat=2))-{r[2:] for r in C};c=len(missing);assert c<=4*p-3
        T=C|{(g,g,u,v) for u,v in missing};assert len(T)==Q+c
        assert all(len({(r[i],r[j]) for r in T})==Q for i,j in combinations(range(4),2))
        fail=sum(L[L[x][y]][z]!=L[x][L[y][z]] for x,y,z in product(range(p),repeat=3))
        assert Fraction(fail,p**3)<=Fraction(4,g)+Fraction(3,p)
        witness=None
        for x in range(1,p):
            P=[L[x][L[0].index(v)] for v in range(p)];cycles=cyc(P)
            if cycles!=[p]:witness=(x,cycles);break
        assert witness is not None
        lower=max(Fraction(0),Fraction(g*g,p*p)*(Fraction(1,48)-Fraction(1,g)))
        print('prolonged order',p,'holes',c,'assoc failure',str(Fraction(fail,p**3)),'noncyclic row transport',witness,'asymptotic distance lower',str(lower))

if __name__=='__main__':main()
