#!/usr/bin/env python3
from itertools import product,combinations
from collections import defaultdict,Counter
from random import Random

def run(q,n,seed):
    rng=Random(seed);Xs=list(product(range(q),repeat=n));S={x for x in Xs if sum(x)%q==0 and rng.randrange(5)<2};axes=range(n);pairs=list(combinations(axes,2))
    def proj(x,I):return tuple(x[k] for k in axes if k not in I)
    cells={ij:defaultdict(list) for ij in pairs}
    lines=Counter();heavy={}
    for x in S:
        for ij in pairs:cells[ij][proj(x,ij)].append(x)
        for i in axes:lines[i,proj(x,(i,))]+=1
    assert max(lines.values())==1
    for ij in pairs:
        heavy[ij]={z for z,L in cells[ij].items() if len(L)>=2}
    a=Counter()
    for ij,F in heavy.items():
        for z in F:
            y=[None]*n;it=iter(z)
            for k in axes:
                if k not in ij:y[k]=next(it)
            for i in ij:
                j=next(k for k in ij if k!=i)
                for v in range(q):
                    y[j]=v;a[i,proj(y,(i,))]+=1
    b={k:max(a[k]-2,0) for k in lines}
    E={};diag=0;cross=0
    for ij in pairs:
        for z,L in cells[ij].items():
            c=[sum(b[i,proj(x,(i,))] for i in ij) for x in L]
            E[ij,z]=sum(c);diag+=sum(v*v for v in c);cross+=sum(u*v for u,v in combinations(c,2))
    assert sum(v*v for v in E.values())==diag+2*cross
    W=Counter();D=Counter();good=0
    for T in combinations(axes,3):
        info=[]
        for ij in combinations(T,2):
            k=next(i for i in T if i not in ij);axt=[i for i in axes if i not in ij];idx=axt.index(k)
            groups=defaultdict(list)
            for z in heavy[ij]:groups[z[:idx]+z[idx+1:]].append(z)
            info.append((ij,k,idx,groups))
        common=set.intersection(*(set(g) for _,_,_,g in info))
        for z in common:
            if any(len(g[z])!=1 for _,_,_,g in info):continue
            good+=1
            for ij,k,idx,g in info:
                h=g[z][0]
                oth=[(uv,gr[z][0]) for uv,l,id2,gr in info if uv!=ij]
                for v in range(q):
                    x=z[:idx]+(v,)+z[idx:]
                    if x==h:continue
                    W[ij,x]+=1
                    if not any(w[k]==v for uv,h0 in oth for w in cells[uv][h0]):D[ij,x]+=1
    assert W
    for (ij,x),w in W.items():
        m=len(cells[ij][x]);assert w<=D[ij,x]+4*m+E.get((ij,x),0)
    print('RC actual line-simple q',q,'n',n,'seed',seed,'rows',len(S),'unique triple cubes',good,'W',sum(W.values()),'holes',sum(D.values()),'diag',diag,'cross',cross)

if __name__=='__main__':
    run(3,5,170);run(4,5,29);run(5,5,71)
