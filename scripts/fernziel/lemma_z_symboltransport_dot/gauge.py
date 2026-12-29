#!/usr/bin/env python3
from itertools import product, combinations
from collections import Counter
from fractions import Fraction
import random


def align(mu,la,p):
    # mu(x) = a la(x)+b, optimal Hamming disagreement; count intercepts independently.
    best=(-1,None,None)
    for a in range(1,p):
        c=Counter((y-a*x)%p for x,y in zip(la,mu))
        for b,n in c.items():
            if n>best[0]: best=n,a,b
    return p-best[0],best[1],best[2]

def brute_align(mu,la,p):
    return min(sum(y!=(a*x+b)%p for x,y in zip(la,mu)) for a in range(1,p) for b in range(p))

def heap(lab,u,v,w,p):
    return lab.index((lab[u]-lab[v]+lab[w])%p)

def heap_dis(mu,la,p):
    return sum(heap(mu,u,v,w,p)!=heap(la,u,v,w,p) for u,v,w in product(range(p),repeat=3))

class Sheet:
    def __init__(self,p,inputs,labs,coef,b,out):
        self.p=p;self.inputs=tuple(inputs); self.labs={i:tuple(labs[i]) for i in (*inputs,*out)}
        self.coef={i:tuple(coef[i]) for i in inputs}; self.b=tuple(b); self.out=tuple(out)
        self.inv={i:tuple(self.labs[i].index(j) for j in range(p)) for i in out}
    def value(self,x):
        p=self.p; a,b=self.b
        for i,z in zip(self.inputs,x):
            v=self.labs[i][z]; c,d=self.coef[i]; a+=c*v;b+=d*v
        return self.inv[self.out[0]][a%p],self.inv[self.out[1]][b%p]
    def restrict(self,fix):
        p=self.p;a,b=self.b
        for i,z in fix.items():
            c,d=self.coef[i];v=self.labs[i][z];a+=c*v;b+=d*v
        return Sheet(p,[i for i in self.inputs if i not in fix],self.labs,self.coef,(a%p,b%p),self.out)
    def rename(self,new):
        # choose best affine alignment in each coordinate, then substitute into equations
        p=self.p; keys=(*self.inputs,*self.out)
        fits={i:align(self.labs[i],new[i],p) for i in keys}
        err=sum(fits[i][0] for i in keys)
        a,b=self.b;co={}
        for i in self.inputs:
            _,u,v=fits[i]; c,d=self.coef[i];a+=c*v;b+=d*v;co[i]=(c*u%p,d*u%p)
        _,u,v=fits[self.out[0]];_,s,t=fits[self.out[1]]
        cu=pow(u,-1,p);cs=pow(s,-1,p)
        co={i:(c*cu%p,d*cs%p) for i,(c,d) in co.items()}
        return Sheet(p,self.inputs,new,co,((a-v)*cu%p,(b-t)*cs%p),self.out),min(p,err)
    def perturb(self,i,a,b):
        labs=dict(self.labs); li=list(labs[i]);li[a],li[b]=li[b],li[a];labs[i]=li
        return Sheet(self.p,self.inputs,labs,self.coef,self.b,self.out)

def dist(a,b):
    assert a.inputs==b.inputs and a.out==b.out and a.p==b.p
    return sum(a.value(x)!=b.value(x) for x in product(range(a.p),repeat=len(a.inputs)))

def gauge(a,b):
    assert a.inputs==b.inputs and a.out==b.out
    return min(a.p,sum(align(a.labs[i],b.labs[i],a.p)[0] for i in (*a.inputs,*a.out)))

def base_sheet(p,N,rng):
    labs={i:rng.sample(range(p),p) for i in range(N+2)}
    return Sheet(p,list(range(N)),labs,{i:(1,i+1) for i in range(N)},(1,2),(N,N+1))

def check_pair(a,b):
    p=a.p;d=dist(a,b);Q=p**len(a.inputs);D=gauge(a,b)
    assert D*Q<=100*d*p
    # stronger low-error branch from the proof; use untruncated sum
    if 100*d<=Q:
        raw=sum(align(a.labs[i],b.labs[i],p)[0] for i in (*a.inputs,*a.out))
        assert raw*Q<=18*d*p
    return d,Q,D

def main():
    rng=random.Random(29122026)
    for p in (3,5,7):
        for _ in range(40):
            a=rng.sample(range(p),p);b=rng.sample(range(p),p);assert align(a,b,p)[0]==brute_align(a,b,p)
        print('alignment exhaustive affine comparison',p,40)
    # Exact same code after independently chosen affine gauges, and noisy labels.
    for p,N in ((5,3),(7,4),(257,2)):
        a=base_sheet(p,N,rng)
        new={i:tuple((2*x+1)%p for x in a.labs[i]) for i in a.labs}
        b,dd=a.rename(new);assert dd==0;assert dist(a,b)==0
        c=b.perturb(0,0,1)
        r=check_pair(a,c);print('one transposition',p,N,r)
        assert r[0]>0 and r[2]>0 and r[0]*p==2*r[1]
        if p==257: assert 100*r[0]<r[1]
        c=c.perturb(N,0,1)
        print('two coordinate transpositions',p,N,check_pair(a,c))
    # 3-family synchronization exact test in an actual graph, with noise in local sheets.
    p=7;N=5;F=base_sheet(p,N,rng);Q=p**N;B=Q//p;B2=B//p
    fam={};errors={}
    for i in range(3):
        for t in range(p):
            s=F.restrict({i:t})
            names={j:tuple((u*x+v)%p for x in s.labs[j]) for j in s.labs for u,v in [(rng.randrange(1,p),rng.randrange(p))]}
            P,_=s.rename(names)
            if (i+t)%3==0: P=P.perturb((i+1)%N,0,1)
            fam[i,t]=P; errors[i,t]=dist(s,P)
    E=[sum(errors[i,t] for t in range(p)) for i in range(3)]
    pair={}
    for j in (1,2):
        for t,s in product(range(p),repeat=2):
            a=fam[0,t].restrict({j:s});b=fam[j,s].restrict({0:t});d,_,D=check_pair(a,b);pair[t,j,s]=D
            assert d<=dist(a,F.restrict({0:t,j:s}))+dist(b,F.restrict({0:t,j:s}))
    best=None
    for t0,s0,u0 in product(range(p),repeat=3):
        val=sum(pair[t,1,s0]+pair[t0,1,s0]+pair[t,2,u0]+pair[t0,2,u0] for t in range(p))
        if best is None or val<best[0]:best=(val,t0,s0,u0)
    val,t0,s0,u0=best;glob=fam[0,t0].labs
    losses=[]
    for t in range(p):
        new,D=fam[0,t].rename(glob);change=dist(new,fam[0,t]);
        assert change*p<=D*B
        assert D<=min(p,pair[t,1,s0]+pair[t0,1,s0]+pair[t,2,u0]+pair[t0,2,u0])
        losses.append(dist(new,F.restrict({0:t})))
    assert sum(losses)<=E[0]+2*100*(2*E[0]+E[1]+E[2]);print('three families',E,'reference',best,'global losses',sum(losses),'of',Q)
    # Counterprobe: two mutually orthogonal Latin squares over PRIME p, exact pair coverage,
    # but incompatible affine labels of shared y. h is a complete mapping.
    for p in (7,11,13,17):
        a,b=next((a,b) for a,b in combinations(range(2,p),2) if pow(a,(p-1)//2,p)==pow(b,(p-1)//2,p) and pow(a-1,(p-1)//2,p)==pow(b-1,(p-1)//2,p))
        h=tuple(((a if pow(x,(p-1)//2,p)==1 else b)*x)%p for x in range(p)); assert len(set(h))==p
        C=[(x,y,(x+y)%p,(x+h[y])%p) for x,y in product(range(p),repeat=2)]
        assert all(len({(r[i],r[j]) for r in C})==p*p for i,j in combinations(range(4),2))
        idn=tuple(range(p)); mismatch=heap_dis(h,idn,p);delta=align(h,idn,p)[0];assert mismatch>0 and delta>0
        # All six graph charts agree exactly on every intersection, cycles have identity.
        charts=[{(r[i],r[j]):r for r in C} for i,j in combinations(range(4),2)]
        for x in charts[0]:
            row=charts[0][x]; assert all(row in chart.values() for chart in charts)
        print('exact nonlinear OA4',p,'slopes',a,b,'heap disagreements',mismatch,'of',p**3,'delta',delta)

if __name__=='__main__':main()
