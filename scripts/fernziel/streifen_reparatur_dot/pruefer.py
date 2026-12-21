#!/usr/bin/env python3
"""Exact certificate check; no optimizer or external dependencies."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from functools import lru_cache

def read(name):
    return tuple(sorted(tuple(map(int,z.split()))
                        for z in Path(name).read_text().splitlines() if z.strip()))

def proj(x,I): return tuple(x[i] for i in I)
def hd(x,y): return sum(a!=b for a,b in zip(x,y))

def valid(S,q):
    n=q+2
    assert all(len(x)==n and set(x)<=set(range(q)) for x in S)
    assert len(set(S))==len(S)
    for I in combinations(range(n),q):
        assert len({proj(x,I) for x in S})==q**q
    for I in combinations(range(n),q+1):
        assert len({proj(x,I) for x in S})==len(S)
    assert all(hd(x,y)>=2 for x,y in combinations(S,2))

def bits(s):
    while s:
        b=s&-s
        yield b.bit_length()-1
        s^=b

def packing_profiles(T,J):
    # Enumerate *all* independent sets (the witness strips have <=16 rows).
    orig = {x:i for i,x in enumerate(J)}
    G = [sum(1<<j for j,y in enumerate(T) if j!=i and hd(x,y)<=2)
         for i,x in enumerate(T)]
    lab = [1<<orig[x] if x in orig else 0 for x in T]
    opt={}
    def dfs(P,sz,B,K):
        if not P:
            if B not in opt or sz>opt[B][0]:
                opt[B]=(sz,K)
            return
        i=(P&-P).bit_length()-1
        P^=1<<i
        dfs(P,sz,B,K)
        dfs(P&~G[i],sz+1,B|lab[i],K|(1<<i))
    dfs((1<<len(T))-1,0,0,0)
    return opt

def crossing(S,I):
    i,j,a,b=I
    A=tuple(x for x in S if x[i]==a)
    B=tuple(x for x in S if x[j]==b)
    J=tuple(sorted(set(A)&set(B)))
    FA,FB=packing_profiles(A,J),packing_profiles(B,J)
    f=max(o[0] for o in FA.values())
    g=max(o[0] for o in FB.values())
    choices = [(FA[m][0],FB[m][0],m) for m in set(FA)&set(FB)]
    z=max(x+y for x,y,m in choices)
    pts=set((x,y) for x,y,m in choices)
    front=sorted((x,y) for x,y in pts if not any(w>=x and v>=y and (w,v)!=(x,y) for w,v in pts))
    # Verify an optimal coupled core explicitly against pair distances and traces.
    x,y,m=max(choices,key=lambda p:(p[0]+p[1],p[0],p[2]))
    KA=tuple(A[k] for k in bits(FA[m][1]))
    KB=tuple(B[k] for k in bits(FB[m][1]))
    assert len(KA)==x and len(KB)==y and x+y==z
    assert all(hd(x,y)>=3 for k in (KA,KB) for x,y in combinations(k,2))
    assert set(KA)&set(J)==set(KB)&set(J)
    return (len(A),len(B),len(J)),(f,g),front,f+g-z,KA,KB

def sig(x):
    return ''.join(map(str,x))

def shadow(Kold,q):
    U=list(range(q))
    assert all(hd(x,y)>=2 for x,y in combinations(Kold,2))
    h=q**(q-1)-len(Kold)
    assert h>=0
    holes=[]
    for i in U:
        I=tuple(j for j in U if j!=i)
        holes.append(set(product(U,repeat=q-1))-{proj(x,I) for x in Kold})
        assert len(holes[-1])==h
    s=Counter(sum(proj(x,[j for j in U if j!=i]) in holes[i] for i in U)
              for x in product(U,repeat=q))
    H=q**q-s[0]
    E=(q*q-q+1)*h-H
    pairs=0
    for i,j in combinations(U,2):
        ctr=Counter(proj(x,[r for r in U if r not in (i,j)]) for x in Kold)
        ds=[q-ctr[z] for z in product(U,repeat=q-2)]
        pairs+=sum(z*(z-1) for z in ds)
    assert q*E==2*pairs+sum(count*(q-z)*(z-1) for z,count in s.items() if z>0)
    assert E>=0
    return h,H,E

def transport(S,K,i,j,q):
    old=[k for k in range(q+2) if k not in (i,j)]
    Kold=[proj(x,old) for x in K]
    h,H,E=shadow(Kold,q)
    d=len(S)-q**q
    assert q*d+(q*q-q)*h >= q*(q-1)*q**(q-2)+E
    return h,H,E

if __name__=='__main__':
    A=read('CA35.txt')
    valid(A,3)
    la,lb,front,gap,KA,KB=crossing(A,(2,3,1,2))
    assert (la,lb,front,gap)==((12,12,5),(6,6),[(5,6),(6,5)],1)
    print("CA35, volle Stärke + geradeneinfach:",la,lb,front,"Aufpreis",gap)
    print("gekoppelte Kerne",tuple(map(sig,KA)),tuple(map(sig,KB)))
    print("Schatten (h, |U|, E)",transport(A,KA,2,3,3),transport(A,KB,3,2,3))
    P,M=read('CA45-plus.txt'),read('CA45-minus.txt')
    for S in (P,M):valid(S,3)
    assert len(set(P)&set(M))==29
    assert all(x.count(2)>=2 for x in set(P)&set(M))
    cube=set(product((0,1),repeat=5))
    assert set(P)-set(M)=={x for x in cube if sum(x)%2==0}
    assert set(M)-set(P)=={x for x in cube if sum(x)%2==1}
    for t in range(5):
        for I in combinations(range(5),t):
            assert Counter(proj(x,I) for x in P)==Counter(proj(x,I) for x in M)
    out=[]
    for tag,S in (('plus',P),('minus',M)):
        la,lb,front,gap,KA,KB=crossing(S,(0,4,1,0))
        assert la==(16,16,6) and lb==(6,6)
        out.append(gap)
        print("CA45",tag,la,lb,front,"Aufpreis",gap)
        print("gekoppelte Kerne",tuple(map(sig,KA)),tuple(map(sig,KB)))
    assert out==[0,2]
    # Sharp shadow example; an old ternary Latin hypercube with one deleted center.
    K=[x for x in product(range(3),repeat=3) if sum(x)%3==0 and x!=(0,0,0)]
    assert shadow(K,3)==(1,7,0)
    print("Gleichheitskontrolle (h, |U|, E)",shadow(K,3))
