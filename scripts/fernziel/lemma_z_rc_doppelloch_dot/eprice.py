#!/usr/bin/env python3
from itertools import combinations,product
from collections import Counter,defaultdict
from fractions import Fraction
from math import isqrt
POLY={4:0b111,16:0b10011,64:0b1000011,256:0x11b,1024:0b10000001001}
def mul(a,b,q):
    z=0;p=POLY[q]
    while b:
        if b&1:z^=a
        b>>=1;a<<=1
        if a&q:a^=p
    return z

def powf(a,k,q):
    v=1
    while k:
        if k&1:v=mul(v,a,q)
        a=mul(a,a,q);k>>=1
    return v

def trace(a,q):
    v=a;z=a
    for _ in range(q.bit_length()-2):v=mul(v,v,q);z^=v
    assert z in (0,1)
    return z

def check_params(s,d):
    q=s*s;r=q-3;m=s;assert m<q//2
    sub=[a for a in range(q) if powf(a,s,q)==a];assert len(sub)==s
    reps={}
    for c in range(q):reps.setdefault(c^powf(c,s,q),c)
    assert set(reps)==set(sub)
    # distribute r active axes over all s direction classes, each >=s-1 for s>=4
    slots=[(sub[j%s],reps[sub[j//s]]) for j in range(r)]
    # all same-slope pairs have distinct trace rep; independent syndrome and parity rows
    assert len(set(slots))==r
    groups=Counter(a for a,c in slots);assert min(groups.values())>=s-1
    mult=[[mul(a,b,q) for b in range(q)] for a in range(q)] if q<=256 else None
    tr=[trace(a,q) for a in range(q)];weights=Counter();typical=0
    # pair feasibility in local kernel: one-coordinate changes impossible; pair changes have equal deltas
    assert all(mult[1][x]==x for x in range(q)) if mult else True
    possible={}
    for i,j in combinations(range(r),2):
        a,c=slots[i];b,e=slots[j];key=(a^b,c^e)
        if key not in possible:
            if mult:
                v=sum(mult[a^b][x]<m and tr[mult[c^e][x]]==0 for x in range(q))
            else:
                v=sum(mul(a^b,x,q)<m and tr[mul(c^e,x,q)]==0 for x in range(q))
            possible[key]=v
        v=possible[key];assert v==q//2 if a==b else v in (m//2,m)
        weights[v]+=1
    # theoretical lower bound for weighted pair cross / (qB):
    # T/B=m/(2*q^3), min b line>= min_group-3 each axis
    bg=min(groups.values())-3;cross=sum(x*y for a,x in groups.items() for b,y in groups.items() if a<b)
    K=isqrt(s)
    ratio=Fraction( K*cross*(m//2-1)*(2*bg)**2*m, 4*q**4 )
    capped=Fraction(K*cross*min(q,(m//2)*2*bg)**2,2*q**4)
    print('q',q,'active',r,'group sizes',sorted(groups.values()),'m',m,'local pair sizes',sorted(weights.items()),'copies',K,'cross ratio lower',f'{float(ratio):.7f}','capped ratio lower',f'{float(capped):.7f}','T/B',Fraction(K*m,2*q**3))

# explicit small check: same algebraic form with 4 active coordinates and 1 guard, q=4
# background min-distance3 length q+1 using all projective directions. This small check
# does not aim for asymptotic high degrees; it validates syndrome, half faces, removal.
def small():
    q=4;n=5;r=4;slots=[(0,0),(0,1),(1,0),(1,1)]
    # c=1 may have absolute trace zero in GF4, still nonzero linear functional over GF4
    allwords=product(range(q),repeat=r);T=set()
    for x in allwords:
        u=v=w=0
        for y,(a,c) in zip(x,slots):u^=y;v^=mul(a,y,q);w^=trace(mul(c,y,q),q)
        if u==0 and v<2 and w==0:T.add(x+(0,))
    assert len(T)==2*q**(r-2)//2
    C=set()
    # all projective directions, finite slopes 0..3, last = infinity
    for x in product(range(q),repeat=n):
        u=v=0
        for a,b in enumerate(x[:q]):u^=b;v^=mul(a,b,q)
        v^=x[-1]
        if u==v==0:C.add(x)
    B=q**(n-2);assert len(C)==B
    def line(x,i):return x[:i]+x[i+1:]
    ix=[{line(x,i):x for x in C} for i in range(n)];remove={ix[i][line(x,i)] for x in T for i in range(n) if line(x,i) in ix[i]}
    assert len(remove)<=len(T);S=C-remove|T
    for i in range(n):assert len({line(x,i) for x in S})==len(S)
    for i,j in combinations(range(r),2):
        c=Counter(tuple(x[k] for k in range(n) if k not in (i,j)) for x in T)
        if slots[i][0]==slots[j][0]:assert set(c.values())=={q//2}
        else:assert set(c.values())<={1,2}
    print('small direct line-simple q',q,'n',n,'B',B,'T',len(T),'removed',len(remove),'union',len(S))

if __name__=='__main__':
    small()
    for s,d in ((4,2),(8,3),(16,4),(32,5)):check_params(s,d)
    for s in (64,256,1024,4096):
        q=s*s;K=isqrt(s);cross=(q-3)*(q-s-3)//2;bg=s-4
        lower=Fraction(K*cross*min(q,s*bg)**2,2*q**4)
        print('symbolic s',s,'capped ratio lower',f'{float(lower):.7f}','normalized moments upper scale',Fraction(K,2*s))
