#!/usr/bin/env python3
from itertools import product,combinations
from fractions import Fraction
import random


def add(a,b,p):return tuple((x+y)%p for x,y in zip(a,b))
def sub(a,b,p):return tuple((x-y)%p for x,y in zip(a,b))
def rep(x,i,t):return x[:i]+(t,)+x[i+1:]

def check(p,n,F):
    X=list(product(range(p),repeat=n));Q=len(X);f={x:F(x) for x in X};rho=[]
    for i,j in combinations(range(n),2):
        nbad=0
        for x,s,t in product(X,range(p),range(p)):
            y=rep(x,i,s);z=rep(x,j,t);w=rep(y,j,t)
            nbad+=add(f[x],f[w],p)!=add(f[y],f[z],p)
        rho.append(Fraction(nbad,Q*p*p))
    errors=[]
    for a in X:
        l=[[sub(f[rep(a,i,t)],f[a],p) for t in range(p)] for i in range(n)]
        er=0
        for x in X:
            v=f[a]
            for i,t in enumerate(x):v=add(v,l[i][t],p)
            er+=v!=f[x]
        errors.append(er)
    mean=Fraction(sum(errors),Q*Q);mn=Fraction(min(errors),Q);assert mean<=sum(rho) and mn<=mean
    return tuple(map(str,rho)),str(mean),str(mn)

def main():
    p=5;n=3;rng=random.Random(2926)
    base=lambda x:(sum(x)%p,sum((i+1)*v for i,v in enumerate(x))%p)
    tab=[[(rng.randrange(p),rng.randrange(p)) for _ in range(p)] for _ in range(n)]
    sep=lambda x:tuple(sum(tab[i][v][c] for i,v in enumerate(x))%p for c in (0,1))
    b=check(p,n,sep);assert b[1]=='0';print('separable nonlinear',b)
    def mixed(x):u,v=base(x);return ((u+x[0]*x[2])%p,v)
    b=check(p,n,mixed);assert b[0][0]=='0' and b[0][2]=='0' and b[1]!='0';print('only cross block mixed term',b)
    D={x:base(x) for x in product(range(p),repeat=n)}
    for x in rng.sample(list(D),5):D[x]=add(D[x],(1,2),p)
    b=check(p,n,D.__getitem__);print('five altered inputs',b)

if __name__=='__main__':main()
