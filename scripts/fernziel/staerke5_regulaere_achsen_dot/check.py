#!/usr/bin/env python3
"""Axis-pencil lemma: exact quadratic-field arithmetic and literal F_p rank checks."""
from itertools import product,combinations
from collections import Counter
import random

def init(P):
    global p,q,N,O,I,TH,INF,F,M,A,D,C,IV
    p=P;q=p*p;N=next(x for x in range(2,p) if pow(x,(p-1)//2,p)==p-1)
    O=0;I=1;TH=p;INF=q;F=range(q)
    def pair(x):return x%p,x//p
    def add(x,y):
        a,b=pair(x);c,d=pair(y);return (a+c)%p+p*((b+d)%p)
    def mul(x,y):
        a,b=pair(x);c,d=pair(y);return (a*c+N*b*d)%p+p*((a*d+b*c)%p)
    A=[[add(x,y) for y in F] for x in F]
    M=[[mul(x,y) for y in F] for x in F]
    C=[x%p+p*((-(x//p))%p) for x in F]
    assert all(C[C[x]]==x and M[x][C[x]]<p for x in F)
    neg=[(-x%p)%p+p*((-(x//p))%p) for x in F]
    D=[[A[x][neg[y]] for y in F] for x in F]
    IV=[0]+[M[x].index(1) for x in range(1,q)]
def mul(x,y):return M[x][y]
def add(x,y):return A[x][y]
def sub(x,y):return D[x][y]
def div(x,y):assert y;return M[x][IV[y]]
def pt(x):return (1,0) if x==INF else (x,1)
def bracket(x,y):
    a,b=pt(x);c,d=pt(y);return sub(mul(a,d),mul(b,c))
def scale(z,x):return INF if x==INF else mul(z,x)
def mob(x,i,j):
    a,b=bracket(x,i),bracket(x,j)
    return div(a,b) if b else INF
def rule(i,j,h,k):
    # direct determinant cross ratio, with coincidence tested separately
    if {i,j}=={h,k}:return 2
    if len({i,j,h,k})<4:return 0
    f=div(mul(bracket(i,h),bracket(j,k)),mul(bracket(i,k),bracket(j,h)))
    assert f not in (0,1)
    return int(f<p)
def involution(i,j,h,k):
    # independent search over all semilinear projectivities swapping 0 and infinity.
    u,v=mob(h,i,j),mob(k,i,j)
    for c in range(1,p):
        def conjinv(w):
            if w==0:return INF
            if w==INF:return 0
            return div(c,C[w])
        if conjinv(u)==v and conjinv(v)==u:return True
    return False
def rank(rows):
    a=[list(r) for r in rows];r=0
    for j in range(len(a[0])):
        k=next((k for k in range(r,len(a)) if a[k][j]%p),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r]
        t=pow(a[r][j]%p,-1,p);a[r]=[t*x%p for x in a[r]]
        for k in range(r+1,len(a)):
            t=a[k][j];a[k]=[(x-t*y)%p for x,y in zip(a[k],a[r])]
        r+=1
        if r==len(a):break
    return r
def fp(v):return tuple(t for x in v for t in (x%p,x//p))
def kmul(c,v):return tuple(mul(c,x) for x in v)
def vadd(v,w):return tuple(add(x,y) for x,y in zip(v,w))
def vsub(v,w):return tuple(sub(x,y) for x,y in zip(v,w))
def kline(v):return (fp(v),fp(kmul(TH,v)))
def eigenop(h,k,v):
    # H coordinates, eigenvectors pt(h),pt(k), eigenvalues theta and -theta
    u,w=pt(h),pt(k)
    det=sub(mul(u[0],w[1]),mul(u[1],w[0]))
    x=div(sub(mul(v[0],w[1]),mul(v[1],w[0])),det)
    y=div(sub(mul(u[0],v[1]),mul(u[1],v[0])),det)
    return kmul(TH,vsub(kmul(x,u),kmul(y,w)))
def lift(v,z):return (v[0],mul(v[1],z),v[1])
def actual(i,j,h,k,z):
    # The projected real planes are built as graphs of conjugation in the
    # eigenbasis of the first dominant field; check the other field literally.
    u,w=pt(i),pt(j);count=0;valid=0;witness=None
    for c in range(1,q):
        v=vadd(u,kmul(c,w));s=kmul(TH,vsub(u,kmul(c,w)))
        B=(fp(v),fp(s))
        assert rank(list(B))==2
        assert rank(list(B)+[fp(eigenop(i,j,v)),fp(eigenop(i,j,s))])==2
        if rank(list(B)+[fp(eigenop(h,k,v)),fp(eigenop(h,k,s))])!=2:continue
        # The four genuine 2-spaces a,i,j,L in K^3 have literal DD.
        La,Li,Lj=(kline(v0) for v0 in ((1,0,0),(0,1,0),(0,0,1)))
        Lu=(fp(lift(v,z)),fp(lift(s,z)))
        count+=1
        if not all(rank(sum(triple,()))==6 for triple in combinations((La,Li,Lj,Lu),3)):continue
        # K-span of L is exactly H_z; L is not a K-line.
        assert rank(list(Lu)+[fp(kmul(TH,lift(v,z))),fp(kmul(TH,lift(s,z)))])==4
        valid+=1;witness=Lu
    return count,valid,witness
def switched_completion(r,s,z,Lu):
    # Complete each of the two literal projected 4-space examples to a
    # twice switched spread, in its own eigenbasis. The other two visible
    # K-lines are a and the third axis, which in H coordinates are infinity/0.
    v,w=tuple(t[0]+p*t[1] for t in zip(Lu[0][::2],Lu[0][1::2])),tuple(t[0]+p*t[1] for t in zip(Lu[1][::2],Lu[1][1::2]))
    v=(v[0],v[2]);w=(w[0],w[2])
    for h,k in ((1,r),(z,scale(z,s))):
        e,f=pt(h),pt(k)
        delta=sub(mul(e[0],f[1]),mul(e[1],f[0]))
        def coord(u):
            return div(sub(mul(u[0],f[1]),mul(u[1],f[0])),delta),div(sub(mul(e[0],u[1]),mul(e[1],u[0])),delta)
        x,y=coord(v);xx,yy=coord(w)
        c=div(y,C[x]);assert c and yy==mul(c,C[xx])
        norm=lambda m:mul(m,C[m])
        req=set()
        for u in ((1,0),(0,1)):
            a,b=coord(u)
            if a and b:req.add(norm(div(b,a)))
        assert norm(c) not in req and len(req)<=2
        for t in range(1,p):
            if t!=norm(c) and len(req)<2:req.add(t)
        assert len(req)==2
        def plane(m,anti):
            return (fp((1,m)),fp((TH,mul(m,C[TH] if anti else TH))))
        spread=[kline((0,1))]+[plane(m,norm(m) not in req) for m in F]
        assert len(spread)==q+1
        assert all(rank(a+b)==4 for a,b in combinations(spread,2))
        assert plane(c,True) in spread
        for u in ((1,0),(0,1)):
            a,b=coord(u);P=kline((a,b))
            assert any(rank(P+S)==2 for S in spread)
        print('literal twice switched completion axes',h,k,'switched norms',sorted(req),'outer norm',norm(c),'pair ranks',len(spread)*(len(spread)-1)//2)

def full_regular_control():
    B=[kline((1,t,mul(t,t))) for t in F]
    cnt=0
    for triple in combinations(B,3):
        assert rank(sum(triple,()))==6;cnt+=1
    print('full genuine q-star K-parabola control',len(B),'literal DD triples',cnt)

def test():
    # Normalized independent diagonal scalings let each pair be (1,r),
    # r nonzero !=1 or infinity. No enumeration of spreads or caps.
    R=list(range(2,q))+[INF];dist=Counter();mx=0;best=None;ncomp=0;special=Counter()
    for r,s in product(R,repeat=2):
        hit=0;co=0
        for z in range(1,q):
            h,k=z,scale(z,s)
            v=rule(1,r,h,k)
            assert bool(v)==involution(1,r,h,k)
            hit+=bool(v);co+=v==2;ncomp+=1
        assert hit<=2*p-2
        dist[hit]+=1
        special[(r==INF,s==INF)]=max(hit,special[(r==INF,s==INF)])
        if hit>mx:mx=hit;best=(r,s)
    print('p',p,'N',N,'normalized axis pairs',len(R)**2,'pencil comparisons',ncomp)
    print('admissible directions histogram',sorted(dist.items()),'maximum',mx,'example',best)
    print('maxima at infinity flags',sorted(special.items()))
    rng=random.Random(921+p)
    patterns=[best,(INF,INF),(INF,2),(2,INF),(2,2),(2,3)]+[tuple(rng.choices(R,k=2))for _ in range(6)]
    total=Counter();example=None
    for r,s in patterns:
        for z in range(1,q):
            h,k=z,scale(z,s)
            n,g,w=actual(1,r,h,k,z)
            assert bool(n)==bool(rule(1,r,h,k))
            if g:example=example or (r,s,z,w)
            total[(rule(1,r,h,k),n,g)]+=1
    print('literal 4-space controls (rule,real planes,DD planes)',sorted(total.items()))
    print('literal witness',example)
    assert example is not None
    switched_completion(*example)
    full_regular_control()
    # Counterprobe: i-j is an eigenaxis at first star. Now a pencil can
    # meet the condition everywhere. Same actual rank check on every line.
    s=2;hit=0;cnt=0
    for z in range(1,q):
        v=rule(0,INF,z,scale(z,s))
        n,g,_=actual(0,INF,z,scale(z,s),z)
        assert v==1 and n==g and g>0
        hit+=bool(v);cnt+=n
    assert hit==q-1>2*p-2
    print('counterprobe prohibited i-j eigenaxis: directions',hit,'literal real planes',cnt)
    # Counterprobe: fixed points / splits cannot replace swapping both eigenlines:
    # distinct pairs sharing exactly one point never pass.
    assert not involution(1,INF,1,2) and rule(1,INF,1,2)==0
    print('counterprobe one shared eigenpoint rejected')
def rest():
    p=7;q=49;d=16
    for b in (17,18,19):
        k=b-2;n=q-b;group=n-d
        slack=n-2*group
        # all remaining stars have at most 2 good dominant B-neighbors.
        # at most one extra alternative-good outsider in b=18; b=19 none.
        cap=min(slack,k*(2*p+4-(b-1)))
        assert cap<=1
        clean=k-cap
        assert clean>5  # directed axis exclusions <=2 per source; density argument.
        edges=clean*(clean-1)//2-2*clean
        assert edges>0 and group>2*p-2
        print('rest b',b,'outside',n,'a-group minimum',group,'alt-good outsiders budget',cap,'clean alt stars',clean,'nonaxis pairs >=',edges,'contradiction',group,'>',2*p-2)
if __name__=='__main__':
    for pp in (5,7):init(pp);test()
    rest()
