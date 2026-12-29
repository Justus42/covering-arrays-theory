#!/usr/bin/env python3
from itertools import product,combinations
from fractions import Fraction
from math import comb
import random


def graph(p,inputs,fs):
    n=len(inputs);out=[]
    for x in product(range(p),repeat=n):
        u=sum(fs[i][x[i]][0] for i in range(n))%p
        v=sum(fs[i][x[i]][1] for i in range(n))%p
        out.append(x+(u,v))
    return set(out)

def projections(C,n):
    return {I:{tuple(x[k] for k in range(n) if k not in I) for x in C} for I in combinations(range(n),2)}

def proj(r,I):return tuple(r[k] for k in range(len(r)) if k not in I)

def capacity(p,g,r):
    n=len(g);u,v=r;hole=0;bad=[0]*n
    for i,j in combinations(range(n),2):
        a=i+1;b=j+1
        t=(v-b*u)*pow((a-b)%p,-1,p)%p;s=(u-t)%p
        e=(g[i]+t)%p==0;f=(g[j]+s)%p==0
        hole+=e or f;bad[i]+=e;bad[j]+=f
    assert sum(x>1 for x in bad)<=1
    return hole

def main():
    rng=random.Random(926)
    for p in (5,7,11,31,101,1009):
        n=p-2;D=n;M=n-1+D;total=Fraction(comb(n,2)*(2*p-1),p*p)
        floor=total/M
        # All pair projection gaps = 2p-1, all single-output gaps p. Yet collective lower bound ~1/2.
        print('all line maps miss one value',p,'pair fraction',str(Fraction(2*p-1,p*p)),'L/Q lower',str(floor))
        if p<=7:
            vals=range(1,p);mx=0;arg=None
            for u,v in product(range(p),repeat=2):
                if (u,v)==(0,0):continue
                # Cache coefficient requirements for speed and independent count of capacity.
                pairs=[]
                for i,j in combinations(range(n),2):
                    t=(v-(j+1)*u)*pow((i-j)%p,-1,p)%p;s=(u-t)%p;pairs.append((i,j,(-t)%p,(-s)%p))
                for a in product(vals,repeat=n):
                    k=sum(a[i]==t or a[j]==s for i,j,t,s in pairs)
                    if k>mx:mx=k;arg=(a,(u,v))
            assert mx==capacity(p,*arg) and mx<=M
            print('exhaustive max capacity',p,mx,'refined L/Q',str(total/mx),'witness',arg)
            # actual blocker T = ordinary linear code union separable defective graph.
            fs=[[(x if x else 1,(i+1)*(x if x else 1)%p) for x in range(p)] for i in range(n)]
            ls=[[(x,(i+1)*x%p) for x in range(p)] for i in range(n)]
            G=graph(p,range(n),fs);C=graph(p,range(n),ls);T=G|C;Q=p**n
            P=projections(G,p);PT=projections(T,p)
            assert all(len(s)==Q for s in PT.values())
            E=T-G;assert len(E)>=floor*Q
            actual=sum(Q-len(P[i,j]) for i,j in combinations(range(n),2));assert actual==total*Q
            hitmax=0;covered={I:set() for I in combinations(range(n),2)}
            for e in E:
                x=e[:n];g=tuple(y if y else 1 for y in x)
                r=((e[-2]-sum(g))%p,(e[-1]-sum((i+1)*g[i] for i in range(n)))%p)
                hits=0
                for I in covered:
                    t=proj(e,I)
                    if t not in P[I]:covered[I].add(t);hits+=1
                assert hits==capacity(p,g,r);hitmax=max(hitmax,hits)
            assert sum(map(len,covered.values()))==actual
            print('actual blocking union',p,'Q',Q,'outside',len(E),'max actual capacity',hitmax,'all holes',actual)
        elif p<=31:
            mx=0
            for _ in range(500):
                r=(rng.randrange(p),rng.randrange(p));a=tuple(rng.randrange(1,p) for _ in range(n));
                if r==(0,0):continue
                mx=max(mx,capacity(p,a,r))
            assert mx<=M;print('sampled capacity',p,mx,'upper',M)
    # Positive-control with one nonline carrier: union of full slices is exactly G.
    p=7;n=p-2;ls=[[(x,(i+1)*x%p) for x in range(p)] for i in range(n)];fs=[x[:] for x in ls]
    h=[0,3,6,1,5,4,2];fs[0]=[(x,h[x]) for x in range(p)]
    G=graph(p,range(n),fs);C=graph(p,range(n),ls);T=G|C;Q=p**n
    for t in range(p):
        S={r[1:] for r in G if r[0]==t};B=Q//p
        assert len(S)==B and all(len(z)==B for z in projections(S,p-1).values())
    assert all(len(z)==Q for z in projections(T,p).values());print('one nonline carrier',p,'Q',Q,'L=c',len(T-G),'all slices exact')
    # W-control: one curved outlier, all other directions are full lines.
    fs=[x[:] for x in ls];fs[0][0]=(0,1)
    G=graph(p,range(n),fs);T=G|C;D=1
    assert len(G-C)==Q//p==Q*D//p
    assert all(len(z)==Q for z in projections(T,p).values())
    assert len(T-C)==len(G-C)
    print('full line rounding',p,'Q',Q,'D',D,'L',len(T-G),'outside corrected OA',len(T-C))

if __name__=='__main__':main()
