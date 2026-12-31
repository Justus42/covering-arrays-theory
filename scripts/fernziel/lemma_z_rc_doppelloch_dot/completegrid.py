#!/usr/bin/env python3
from itertools import product,combinations
from collections import Counter,defaultdict

POLYS={4:0b111,8:0b1011,16:0b10011,32:0b100101}
def mul(a,b,r):
    z=0;p=POLYS[r]
    while b:
        if b&1:z^=a
        b>>=1;a<<=1
        if a&r:a^=p
    return z

def OA(r,ordinary=False):
    # field GF(r), or direct product with odd cyclic r-1
    t=r-1 if ordinary else 1
    size=r*t
    for x,y in product(range(size),repeat=2):
        a,u=divmod(x,t);b,v=divmod(y,t)
        z=(a^b)*t+(u+v)%t
        w=(a^mul(2,b,r))*t+(u+2*v)%t
        yield (x,y,z,w)

def sign(i,k,l,s,t):
    # orientation of the 6-cycle among the three parts other than i
    cyc=[j for j in range(4) if j!=i]
    if cyc[(cyc.index(k)+1)%3]==l:return s%2
    assert cyc[(cyc.index(l)+1)%3]==k
    return t%2

def construct(r):
    q=r*r;N=q-r;m=N//2;axes=tuple(range(4));pairs=list(combinations(axes,2))
    # special labels 0..r-1; ordinary labels r..q-1
    S= [tuple(x+r for x in row) for row in OA(r,True)]+list(OA(r))
    heavy={}
    for ij in pairs:
        i,j=ij;k,l=[a for a in axes if a not in ij]
        for s in range(r):
            t=s^1 # common two-element component, opposite bit
            si=sign(i,k,l,s,t);sj=sign(j,k,l,s,t)
            rows=[]
            for z in range(m):
                x=[None]*4;x[k]=s;x[l]=t;x[i]=r+si*m+z;x[j]=r+sj*m+z
                rows.append(tuple(x))
            heavy[(k,s,l,t)]=rows;S.extend(rows)
    assert len(S)==q*q+r*N
    assert len(set(S))==len(S)
    for ij in pairs:
        assert len({q*x[ij[0]]+x[ij[1]] for x in S})==q*q
    for i in axes:
        free=[j for j in axes if i!=j]
        assert len({(q*x[free[0]]+x[free[1]])*q+x[free[2]] for x in S})==len(S)
    # direct full classification, restricted to special fixed slices (no assumption input)
    fixed=[defaultdict(list) for _ in axes]
    for x in S:
        for i in axes:
            if x[i]<r:fixed[i][x[i]].append(x)
    H={}
    for i in axes:
        for v in range(r):
            X=fixed[i][v];assert len(X)==q+m
            for j in axes:
                if j==i:continue
                count=Counter(x[j] for x in X)
                big=[(a,b) for a,b in count.items() if b>r+1]
                # m+1>r+1 for r>=4; unique heavy orientation
                assert big==[(v^1,m+1)]
                assert len(count)==q
                # get actual heavy rows
                H[i,v,j]=[x for x in X if x[j]==v^1]
    # independent all heavy plane classification from FIXED pair counts
    totalheavy=0
    for i,j in pairs:
        count=Counter((x[i],x[j]) for x in S)
        H2=[(a,b) for (a,b),c in count.items() if c>r+1]
        assert set(H2)=={(s,s^1) for s in range(r)}
        assert all(count[a,b]==m+1 for a,b in H2)
        totalheavy+=len(H2)
    # All pair-of-extensions along any heavy face have distinct port symbols at both free axes.
    for k,l in pairs:
        for v in range(r):
            w=v^1
            for i in axes:
                if i not in (k,l):
                    # cube fixed k=v: all partner fixed i's equal v^1; opposite cube fixed l=w -> w^1
                    a={x[i] for x in H[k,v,i]};b={x[i] for x in H[l,w,i]}
                    assert a=={w} and b=={v} and a!=b
    # D crossings in the ab projection, choose ab=(0,1), fixed k=2,l=3
    d=0;corners=Counter();residual={(z[2],z[3]):z for z in OA(r)}
    # all-special opposite corners can have a hit only from the all-special OA
    special_lines=[{tuple(z[j] for j in axes if j!=i):z for z in residual.values()} for i in axes]
    for k,l in product(range(r),repeat=2):
        if l==k^1:continue
        Dk=all(x[2]!=k for i in (0,1) for x in H[3,l,i])
        Dl=all(x[3]!=l for i in (0,1) for x in H[2,k,i])
        if Dk and Dl:
            d+=1;z=residual[k,l];y=(z[0],z[1],l^1,k^1);h=[]
            for i in axes:
                v=tuple(y[j] for j in axes if j!=i)
                if v in special_lines[i]:h.append(special_lines[i][v])
            assert len(h)==1 and h[0]==(z[0]^(k^l^1),z[1],l^1,k^1)
            corners['hole' if not h else f'distance{sum(a!=b for a,b in zip(z,h[0]))}']+=1
    assert d>=r*r-5*r # exclude matched r, and up to four additional values per row/col
    eps=len(S)-q*q
    print('q',q,'special r',r,'rows',len(S),'epsilon',eps,'heavy',totalheavy,'all regular cubes',4*r,'D crosses',d,'q*D/eps',f'{q*d/eps:.5f}','opposite-corner outcomes',sorted(corners.items()))

if __name__=='__main__':
    for r in (4,8,16,32):construct(r)
