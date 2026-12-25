#!/usr/bin/env python3
"""Finite carry-template certificate, with symbolic dimension n=2m+r.
All arithmetic is integer congruences; no search cutoff in n.
"""
from itertools import combinations, permutations, product
from math import gcd
from functools import lru_cache

add=lambda a,b:tuple(x+y for x,y in zip(a,b))
neg=lambda a:tuple(-x for x in a)
sub=lambda a,b:add(a,neg(b))
scale=lambda a,c:tuple(c*x for x in a)
def norm(a):return neg(a) if next((x for x in a if x),0)<0 else a

def carry(items,rows):
    one=(0,)*(len(items[0])-1)+(1,)
    for pick in combinations(range(len(items)),3):
        a,b,c=[items[j] for j in pick]
        yield tuple(items[j] for j in range(len(items)) if j not in pick)+(add(a,one),),rows+(sub(a,b),sub(a,c))

def gen(items,N):
    rr=[(items,())]
    for _ in range(N):rr=[y for x,r in rr for y in carry(x,r)]
    return sorted({(tuple(sorted(x)),tuple(sorted(set(norm(a) for a in r if any(a))))) for x,r in rr})

def templates(L,R,counts=(0,1,2)):
    for nc in counts:
        for l,lr in gen(L,nc):
            for r,rr in gen(R,nc):
                for rp in sorted(set(permutations(r))):
                    yield lr+rr+tuple(sub(a,b) for a,b in zip(l,rp))

def eliminate(rows,cols):
    rows=sorted(set(r for r in rows if any(r)));sol=[]
    for j in cols:
        ix=next((i for i,r in enumerate(rows) if abs(r[j])==1),None)
        if ix is None:continue
        p=rows.pop(ix);p=p if p[j]==1 else neg(p);sol.append((j,p))
        rows=sorted(set(sub(r,scale(p,r[j])) for r in rows if any(sub(r,scale(p,r[j])))))
    return tuple(sorted(set(norm(r) for r in rows))),sol

# Stage 1: classify nontrivial collisions for targets i != 0,k, modulo n>=8.
Z=(0,)*7
C,D,T,U,I,K,ONE=[tuple(int(i==j) for i in range(7)) for j in range(7)]
L=(Z,Z,C,add(C,K),D,add(D,K));R=(neg(I),neg(I),sub(K,I),sub(K,I),T,U)
forms=set(); checked=0; impossible=((0,1,0),(0,2,0),(1,0,0),(1,-1,0))
for rows in templates(L,R,(1,2)):
    checked+=1
    res,_=eliminate(rows,range(4))
    assert all(not any(a[:4]) for a in res)
    if any(not any(a[:-1]) and 0<abs(a[-1])<8 for a in res):continue
    if any(r[4:] in impossible for r in res):continue
    rr,ss=eliminate(res,[4])
    if any(not any(a[:-1]) and 0<abs(a[-1])<8 for a in rr):continue
    if any(r[4:] in impossible[:2] for r in rr):continue
    assert len(ss)==1 and rr and all(not any(a[:5]) for a in rr)
    # i + alpha*k + beta = 0; at least one special equation for k.
    ks=tuple(r[5:] for r in rr)
    assert any(x in ((1,1),(1,-1),(2,1),(2,-1),(2,2),(2,-2)) for x in ks)
    forms.add((ss[0][1][5:],ks))
print('first stage:',checked,'carry/matching templates;',len(forms),'projected forms')

# Stage 2: each special k is affine in m for n=2m+r, m>=4.
# If A*m+B == 0 mod 2m+r and not identically so, record every exceptional m>=4.
# For m>=4, |j| <= |A|+|B| for A*m+B=j(2m+r), sufficient bound.
exception=set()
@lru_cache(None)
def generic(A,B,r):
    bound=abs(A)+abs(B)
    identity=False
    for j in range(-bound,bound+1):
        a=A-2*j;b=j*r-B
        if a==0:
            if b==0:identity=True
        elif b%a==0 and b//a>=4:
            exception.add(2*(b//a)+r)
    return identity

def eq(a,b,r):return generic(*sub(a,b),r)
def equiv_set(items,r):
    res=[]
    for x in sorted(items):
        if not any(eq(x,y,r) for y in res):res.append(x)
    return tuple(res)

def substitute(form,k):return add(scale(k,form[0]),(0,form[1]))

def recover(sol,j):
    r=next((r for i,r in sol if i==j),None)
    if r is None:return None
    r=neg(r[2:]); # replace with full expression using later pivots
    raw=next(x for i,x in sol if i==j)
    if j==0 and raw[1]:
        u=recover(sol,1)
        if u is None:return None
        r=sub(r,scale(u,raw[1]))
    if j==1 and raw[0]:return None # previous pivot eliminated in later rows
    return r

# For fixed affine-index family check exact competitor and self-rotation constraints.
def possible(i,a,b,k,r):
    zero=(0,0,0,0);t=(1,0,0,0);u=(0,1,0,0)
    lift=lambda x:(0,0)+x
    ii,aa,bb,kk=map(lift,(i,a,b,k));cc=sub(t,aa); dd=sub(u,bb)
    LL=(zero,zero,cc,add(cc,kk),dd,add(dd,kk));RR=(neg(ii),neg(ii),sub(kk,ii),sub(kk,ii),t,u)
    for rows in templates(LL,RR):
        res,sol=eliminate(rows,(0,1))
        # Any unsolved variable is conservatively considered possible.
        if not all(not x[0] and not x[1] for x in res):
            raise AssertionError(('nonunit',res))
        if not all(generic(*x[2:],r) for x in res):continue
        T0,U0=recover(sol,0),recover(sol,1)
        if eq(i,a,r) and eq(i,b,r) and T0 is not None and U0 is not None and eq(T0,(0,0),r) and eq(U0,(0,0),r):continue
        return True
    return False

# k ↔ n-k need not be used: all special families included.
for r in (0,1):
    klist=[(0,1),(2,r-1)]
    klist+= [(1,-1),(1,1)] if r==0 else [(1,0),(1,1)]
    for k in klist:
        candidates=[(0,0)]
        for ia,ks in forms:
            if all(generic(*substitute(eqk,k),r) for eqk in ks):
                candidates.append(neg(substitute(ia,k)))
        S=list(equiv_set(candidates,r));S=[i for i in S if not eq(i,k,r)]
        start=S[:];rounds=0
        while S:
            K=[i for i in S if not any(possible(i,a,b,k,r) for a,b in product(S,repeat=2))]
            if not K:break
            S=[i for i in S if i not in K];rounds+=1
        print('r,k',r,k,'initial',start,'rounds',rounds,'rest',S)
        assert not S
print('exception dimensions n>=8:',sorted(exception))
print('maximum exception:',max(exception,default=7))
