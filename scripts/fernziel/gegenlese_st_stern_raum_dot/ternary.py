"""Lemma 4 via independent coefficient calculation for full line + two points."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import *
from itertools import product
def evalues(vals,t,p):
    e=[1]+[0]*t
    for v in vals:
        for j in range(t,0,-1):e[j]=(e[j]+v*e[j-1])%p
    return e
for p in (11,13,17):
    for power in (2,3):
        K=[(1,t,pow(t,power,p)) for t in range(p)]
        L=secants(K,p);m=[tangcnt(k,L,p) for k in K]
        t=max(t for t in range(p-1) if sum(x>t for x in m)>=t+1)
        Z=[z for z in points(p) if not tangcnt(z,L,p)]
        assert Z
        z=Z[0];g=[scale(z,c,p) for c in range(p)];W=list(g);extra=[]
        for x in product(range(p),repeat=3):
            if x not in W and all(norm(sub(x,y,p),p) not in K for y in W):
                extra.append(x);W.append(x)
            if len(extra)==2:break
        assert len(extra)==2
        for u in product(range(p),repeat=3):
            a=[dot(u,w,p) for w in W];b=[dot(u,w,p) for w in extra]
            E=evalues(a,t,p)
            assert all(x==0 for x in E[3:])
            assert all((sum(pow(w,n,p) for w in a)-sum(pow(w,n,p) for w in b))%p==0 for n in range(t+1))
        print('ternary all forms',p,power,'t',t,'checks',p**3,'extra',extra)
    K,L,Z,g,R=make(p,2,2,[0,1]);bad=0
    for u in product(range(p),repeat=3):
        bad+=bool(evalues([dot(u,w,p) for w in g+R],3,p)[3])
    assert bad>0
    print('ternary hypothesis removed',p,'e3 nonzero',bad,'of',p**3)
# sextic root list and polynomial identity on each normal; independent root expansion.
for p in (11,13,17):
    K=[(1,t,pow(t,3,p)) for t in range(p)];L=secants(K,p)
    for u in L:
        a,b,c=u;assert c
        r=[t for t in range(p) if (a+b*t+c*t**3)%p==0]
        assert len(r)>=2
        if len(r)==2:r.append((-sum(r))%p)
        vals=[c*(r[i]-r[j])%p for i in range(3) for j in range(3) if i!=j]
        e=evalues(vals,6,p)
        coeff=[((-1)**i)*e[i]%p for i in range(7)]
        assert coeff==[1,0,6*b*c%p,0,9*b*b*c*c%p,0,(4*b**3*c**3+27*a*a*c**4)%p]
    print('F6 sextic root identity',p,len(L),'normals')
