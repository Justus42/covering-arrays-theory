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
    W=Counter();D=Counter();good=0;badvirtual=0;helpers=0;allhole=0;hcharges=defaultdict(Counter)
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
                    key=(ij,x);W[key]+=1
                    # actual base face not necessarily covered in this small sample.
                    R=cells[ij][x]
                    candidates=[(w,next(t for t in uv if t in ij)) for uv,h0 in oth for w in cells[uv][h0] if w[k]==v]
                    if candidates:
                        w,i=min(candidates,key=lambda wi:(a[wi[1],proj(wi[0],(wi[1],))],wi))
                        assert w in R
                        if a[i,proj(w,(i,))]>2:hcharges[key][w]+=1
                    else:
                        D[key]+=1
                        if not R:continue
                        w=min(R);y=w[:k]+(h[idx],)+w[k+1:]
                        assert y not in S and proj(y,ij) in heavy[ij]
                        # k is a hit, but neither a-k nor b-k can be heavy through y.
                        assert lines[k,proj(y,(k,))]==1
                        G={p for p in pairs if proj(y,p) in heavy[p]}
                        assert all(tuple(sorted((i,k))) not in G for i in ij)
                        hits={i for i in axes if lines[i,proj(y,(i,))]}
                        vertices=set(sum((list(g0) for g0 in G),[]));deg=Counter(sum((list(g0) for g0 in G),[]))
                        typical=(len(G)==4 and len(vertices)==4 and all(d==2 for d in deg.values()) and len(hits)==2 and tuple(sorted(hits)) in G)
                        assert not typical;badvirtual+=1
                        found=0
                        for i in ij:
                            jk=tuple(t for t in T if t!=i)
                            candidates2=[u for uv,h0 in [(ij,h)]+oth if i in uv for u in cells[uv][h0] if u[i]==w[i]]
                            if candidates2:
                                u=min(candidates2);dd=tuple(j for j in axes if u[j]!=w[j]);assert dd==jk
                                assert proj(w,jk) not in heavy[jk];found+=1
                        helpers+=found;allhole+=found==0
    assert W
    H=Counter({F:sum(c.values()) for F,c in hcharges.items()});X=0;Z=0
    for (ij,x),w in W.items():
        m=len(cells[ij][x]);assert w<=D[ij,x]+4*m+E.get((ij,x),0)
        assert w<=D[ij,x]+4*m+H[ij,x]
        vec=list(hcharges[(ij,x)].values());X+=sum(u*v for u,v in combinations(vec,2));Z+=sum(u*u for u in vec)
    assert sum(v*v for v in H.values())==Z+2*X
    print('RC actual line-simple q',q,'n',n,'seed',seed,'rows',len(S),'unique triple cubes',good,'W',sum(W.values()),'holes',sum(D.values()),'diag',diag,'cross',cross)
    print('  realized high',sum(H.values()),'diagonal',Z,'cross',X,'D with base row and bad virtual point',badvirtual,'light helpers',helpers,'allhole',allhole)


def helper_control():
    q=9;A0=range(4);A1=range(4,8);B0=range(4);B1=range(4,8);K0=range(4);K1=range(4,8)
    H0={(a,b,0) for a,b in zip(A0,B0)}
    H1={(a,4,k) for a,k in zip(A1,K0)}
    H2={(0,b,k) for b,k in zip(B1,K1)}
    z=(1,8,8);S=H0|H1|H2|{z,(8,8,7)}
    for i in range(3):
        assert len({x[i] for x in S})==q
        assert len({tuple(x[a] for a in range(3) if a!=i) for x in S})==len(S)
    heavy={}
    for i in range(3):
        count=Counter(x[i] for x in S);v=[v for v,c in count.items() if c>=4];assert len(v)==1
        heavy[i]=[x for x in S if x[i]==v[0]]
    assert all(x[2]!=8 for x in heavy[0]+heavy[1])
    assert z[0] in {x[0] for x in heavy[1]+heavy[2]}
    assert z[1] not in {x[1] for x in heavy[0]+heavy[2]}
    helper=next(x for x in heavy[2] if x[0]==z[0]);assert helper==(1,1,0)
    assert len([x for x in S if x[0]==1])==2
    print('positive D light-helper control',z,helper,'light face size',2)

if __name__=='__main__':
    run(3,5,170);run(4,5,29);run(5,5,71);helper_control()
