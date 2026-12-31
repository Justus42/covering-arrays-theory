#!/usr/bin/env python3
"""Exact numerical bounds; no external dependencies."""
from math import comb
from fractions import Fraction

def ceildiv(a,b): return -(-a//b)

def moments(p,b):
    q=p*p
    N=q*q+q+1-b
    S=comb(b,2)*(q-1)
    T=S+6*comb(b,4)
    c=T//S
    fmax=N-ceildiv((2*c+1)*S-T,c*(c+1))
    # independent rational check of the nonintegral variance formula
    D=b*b-5*b+2*q+4
    m=q-b
    f2=Fraction((m+2)*(m*m+3*m+q*q-q+2),D)
    assert f2 == N-Fraction(S*S,T)
    assert fmax <= f2
    return N,S,T,c,fmax

def rest(p,b,detail=False):
    q=p*p;m=q-b
    N,S,T,c,fmax=moments(p,b)
    lo=ceildiv(m*(p+1),2)
    d=comb(b,2)-(c+1)*(q-p)
    states=[]
    for f in range(lo,fmax+1):
        ss=2*f-m*(p+1)
        E=T-(2*c+1)*S+c*(c+1)*(N-f)
        for a in range(min(m,ss//(p+1))+1): # tangent support components
            h=m-a
            for L in range(ceildiv(h,2),h+1): # external support lines
                sing=2*L-h
                singles_left=ss-a*(p+1)
                # A line occupied twice is inaccessible to all other components.
                # A foreign singleton can share at most one point with each other singleton.
                if singles_left < sing*max(p+2-sing,0): continue
                pairs_free=max(0,ceildiv(sing*(p+1)-singles_left,2))
                cost=2*(L*max(d,0)-comb(L,2)+pairs_free)
                if E<cost: continue
                states.append((f,a,L,sing,E,cost))
    return states

for p in (5,7,11,13,17,19,23,29,31):
    q=p*p
    for b in range(q-1,2,-1):
        N,S,T,c,fmax=moments(p,b)
        if fmax>=ceildiv((q-b)*(p+1),2):
            moment_max=b; break
    for b in range(moment_max,2,-1):
        rs=rest(p,b)
        if rs:
            line_max=b; break
    print("p=%d moment_max=%d line_max=%d line_rest=%d"%(p,moment_max,line_max,len(rs)))
    if p==5: assert (moment_max,line_max)==(18,15)
    if p==7: assert (moment_max,line_max)==(27,27)

# Complete exact arithmetic, not just threshold monotonicity.
for b in range(16,25):
    assert rest(5,b)==[]
print('p=5 line-moment excludes b=16..24')
for b in range(28,49):
    N,S,T,c,fmax=moments(7,b)
    assert fmax < 4*(49-b)
print('p=7 integer moment excludes b=28..48')

# A second, coarser line proof for b=26 independent of rest() conditions on singletons.
for p,b in ((5,16),(7,26),(7,27)):
    q=p*p;m=q-b;N,S,T,c,fmax=moments(p,b)
    lo=ceildiv(m*(p+1),2);D=comb(b,2)-(c+1)*(q-p)
    print("boundary",p,b,"m",m,"moments",N,S,T,"c",c,"f",lo,fmax,"D",D)
    for f in range(lo,fmax+1):
        ss=2*f-m*(p+1)
        E=T-(2*c+1)*S+c*(c+1)*(N-f)
        amin=ceildiv(m-min(m,ss//(p+1)),2)
        co=min(2*(L*D-comb(L,2)) for L in range(amin,m+1))
        if (p,b)!=(7,27): assert E<co
        elif f>88: assert E<co
        print("  f",f,"singles",ss,"E",E,"L_min",amin,"cost_min",co)
assert rest(7,26)==[]
assert rest(7,27)==[(88,0,11,0,244,220)]
print("b=27 sole line-moment state",rest(7,27)[0])

# Pure paired-support projection counts: all sets have cardinal p+1,
# each used direction has multiplicity (p+1)/2.
def parts(n,lo=2,maxpart=4):
    if n==0: yield ()
    for k in range(lo,min(n,maxpart)+1):
        for r in parts(n-k,k,maxpart): yield (k,)+r
reg=list(parts(11)); non=list(parts(12))
r0=min(sum(comb(a,2) for a in d) for d in reg)
r1=min(sum(comb(a-(i==j),2) for i,a in enumerate(d)) for d in non for j in range(len(d)))
assert (r0,r1)==(7,5)
assert 3*8>2*(11-1) and 3*8>2*(12-1)
assert 27*min(r0,r1)>2*comb(11,2)
print("paired b=27",len(reg),len(non),"repeats_min",r0,r1,"required",27*r1,"pair_capacity",2*comb(11,2))
print("p=7 final max nonfull b=25; p=5 final upper b=15 (not attained claim)")
# Test the two axes in five-dimensional chart: 10 triple restrictions at 21 each.
assert comb(5,3)*(25-4)==210
print("joint frame bound: 10 * 21 = 210; global invariant components <= 27")
