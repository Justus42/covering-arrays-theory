#!/usr/bin/env python3
from itertools import product, permutations, combinations
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import factorial, comb
from random import Random

def fall(n,k):
    z=1
    for a in range(k): z*=n-a
    return z

def top_outer_ratio(s,t):
    return sum(F((-1)**k*comb(t,k)*fall(s-t+k,k),s**k) for k in range(t+1))

def block_words(s,blocks,holes=(),special=0):
    """Fixed-coordinate tuple of (outer,inner) encoded as s*a+b."""
    m=s*blocks+special; axes=[i for i in range(m) if i not in holes]
    sizes=[sum(i//s==g for i in axes if i<s*blocks) for g in range(blocks)]
    outer=[list(permutations(range(s),n)) for n in sizes]
    for pat in product(*outer):
        a=sum(pat,())+(0,)*sum(i>=s*blocks for i in axes)
        for b in product(range(s),repeat=len(axes)-1):
            b=b+((-sum(b))%s,)
            yield tuple(s*x+y for x,y in zip(a,b))

def top_residual(q,m,H):
    # exact orthogonal projection: apply product(q I - sum_i) to indicator
    N=q**m; arr=[0]*N
    ids=[]
    for x in H:
        z=0
        for a in x:z=q*z+a
        ids.append(z);arr[z]=1
    for i in range(m):
        stride=q**i; step=q*stride
        for start in range(0,N,step):
            for k in range(stride):
                js=range(start+k,start+k+step,stride)
                sm=sum(arr[j] for j in js)
                for j in js:arr[j]=q*arr[j]-sm
    return F(len(H)*N-sum(arr[j] for j in ids),N*len(H))

def isolated(s,blocks):
    q=s*s;m=s*blocks;H=set(block_words(s,blocks));hits=Counter()
    assert len(H)==factorial(s)**blocks*s**(m-1)
    for x in H:
        for i in range(m):
            for a in range(q):
                if a!=x[i]:
                    y=x[:i]+(a,)+x[i+1:]
                    assert y not in H
                    hits[y]+=1
    expect=Counter({2:len(H)*m*(q-s)//2})
    expect[m]+=len(H)*(s-1)
    d=Counter(hits.values());assert d==expect,(d,expect)
    spec=top_residual(q,m,H)
    assert spec==F(1,s)*(1-top_outer_ratio(s,s)**blocks)
    print('isolated',s,blocks,'H',len(H),'external',sorted(d.items()),'residual',spec)
    # exact line witness, all selected lines
    # W=m at a center, equal to hit count away from centers
    W2=len(H)*m*m+sum(k*k*v for k,v in d.items())
    bound=F(m*m*len(H),W2)
    assert spec>=bound
    row_sum=m*s+2*(q-s)
    assert bound==F(m,row_sum)
    # all selected incidence rows of the Gram matrix have the same row sum
    for x in H:
        for i in range(m):
            assert m+sum(hits[x[:i]+(a,)+x[i+1:]] for a in range(q) if a!=x[i])==row_sum
    print('  optimal signed shadow bound',bound,'Gram row sum',row_sum)

def global_cards(s,blocks):
    q=s*s;m=s*blocks;n=m+2;axes=tuple(range(n));es=list(combinations(axes,2));base=factorial(s)**blocks*s**(n-3)
    # for shortened tests n-2 != q, the same exact identities apply
    E={};H={};A={}
    for ij in es:
        a=tuple(j for j in axes if j not in ij);A[ij]=a
        h=set(block_words(s,blocks,ij,2));H[ij]=h
        w=2 if ij[1]<m and ij[0]//s==ij[1]//s else 1
        assert len(h)*w==base
        E[ij]={x:w for x in h}
        if s==2 or blocks==1:
            r=top_residual(q,len(a),h)
            t=[sum(i//s==g for i in a if i<m) for g in range(blocks)]
            v=F(1,s)*(1-prodF(top_outer_ratio(s,z) for z in t)*F(s-1,s)**sum(i>=m for i in a))
            assert r==v
    reg=0;bad=0;ports=defaultdict(Counter);good_faces=set();margchecks=0
    for T in combinations(axes,3):
        marg=[];fib=[]
        for ij in combinations(T,2):
            k=next(i for i in T if i not in ij);pos=A[ij].index(k)
            z=defaultdict(int);f=defaultdict(list)
            for x,w in E[ij].items():
                y=x[:pos]+x[pos+1:];z[y]+=w;f[y].append((x,x[pos]))
            marg.append(z);fib.append((ij,k,f))
        assert marg[0]==marg[1]==marg[2]
        margchecks+=len(marg[0]);
        for y in marg[0]:
            rows=[f[y] for ij,k,f in fib]
            if any(len(z)!=1 for z in rows):bad+=1;continue
            reg+=1
            syms={k:rows[t][0][1] for t,(ij,k,f) in enumerate(fib)}
            for t,(ij,k,f) in enumerate(fib):
                x=rows[t][0][0]
                for i in ij:
                    j=next(a for a in ij if a!=i)
                    ports[ij,x,i][syms[j]]+=1
                    if all(a<m for a in T) and len({a//s for a in T})==3:
                        good_faces.add((ij,x,i))
    print('global',s,blocks,'n',n,'mass/context',base,'marginal keys',margchecks,'unique cubes',reg,'nonunique',bad)
    unique=sum(len(c) for c in ports.values()); total=sum(sum(c.values()) for c in ports.values()); maxmult=max(max(c.values()) for c in ports.values())
    print('  all symbol ports distinct/total',unique,total,'max reuse',maxmult)
    # direct check for every typical isolated block face and every intact third block:
    for (ij,x,i) in good_faces:
        j=next(a for a in ij if a!=i)
        # count and symbol restriction for intact ordinary k directly from face words
        local=Counter()
        for k in range(m):
            if k//s in (i//s,j//s):continue
            pos=A[ij].index(k);inner=x[pos]%s
            present={x[t]//s for t,l in enumerate(A[ij]) if l<m and l//s==j//s}
            missing=set(range(s))-present;assert len(missing)==1
            local[s*next(iter(missing))+inner]+=1
        assert sum(local.values())==(blocks-2)*s
        assert len(local)<=s
        assert all(ports[ij,x,i][v]>=c for v,c in local.items())
    print('  typical intact-third-block faces checked',len(good_faces))
    return E

def prodF(x):
    a=F(1)
    for y in x:a*=y
    return a

def mutant():
    # Single marginal altered while maintaining its total: compatibility must fail.
    E=global_cards(2,2);ij=(0,2);T=(0,1,2)
    joint=[]
    for w in product(range(4),repeat=6):
        if all(tuple(w[k] for k in range(6) if k not in ij) in H for ij,H in E.items()):joint.append(w)
    assert len(joint)==8
    for ij,table in E.items():
        # uniform mass on joint words scaled by the optimum 2^(2-4) must be dominated.
        mass=Counter(tuple(w[k] for k in range(6) if k not in ij) for w in joint)
        assert all(F(v,32)<=F(table[x],32) for x,v in mass.items())
        assert sum(table[x] for x in mass)==8
    print('exact contextual submass',F(8,32))
    z=dict(E[ij]);x=next(iter(z));z[x]-=1
    y=((x[0]+1)%4,)+x[1:];z[y]=z.get(y,0)+1
    def marg(m,ij):
        axes=[i for i in range(6) if i not in ij];pos=axes.index(next(i for i in T if i not in ij));a=Counter()
        for x,w in m.items():a[x[:pos]+x[pos+1:]]+=w
        return a
    # change nondeleted coordinate (index 0 happens to be deleted for ij); use index1
    z=dict(E[ij]);x=next(iter(z));z[x]-=1;y=x[:1]+((x[1]+1)%4,)+x[2:];z[y]=z.get(y,0)+1
    assert marg(z,ij)!=marg(E[(0,1)],(0,1))
    print('mutant equal-total marginal rejected')

if __name__=='__main__':
    isolated(2,2);isolated(3,2);isolated(4,1)
    mutant();global_cards(2,3);global_cards(3,2)
    # 3 intact blocks so actual repeated ports (short numerical checks):
    # q=9,s=3 full m=9 huge, formula checker by exact center samples instead.
    for s in (2,3,4,8,16,32):
        q=s*s; a=top_outer_ratio(s,s);r=F(1,s)*(1-a**s)
        H=factorial(s)**s*s**(q-1);B=q**q
        print('asymptotic table s',s,'residual bound 1/s',F(1,s),'exact residual (decimal)',f'{float(r):.9f}','intact-port capacity',s,'intact colors',q-2*s)
