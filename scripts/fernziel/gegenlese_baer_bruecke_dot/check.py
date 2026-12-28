from itertools import combinations,product
from collections import Counter
from pathlib import Path
p=7;N=3
def f(a,b=0): return a%p+p*(b%p)
def add(a,b):return f(a%p+b%p,a//p+b//p)
def neg(a):return f(-a%p,-(a//p))
def sub(a,b):return add(a,neg(b))
def mul(a,b):return f((a%p)*(b%p)+N*(a//p)*(b//p),(a%p)*(b//p)+(a//p)*(b%p))
inv={a:next(b for b in range(1,49) if mul(a,b)==1) for a in range(1,49)}
def div(a,b):return mul(a,inv[b])
def dot(x,y):
    z=0
    for a,b in zip(x,y):z=add(z,mul(a,b))
    return z
def norm(v):
    a=next(x for x in v if x)
    return tuple(div(x,a) for x in v)
def cross(x,y):return tuple(sub(mul(x[(i+1)%3],y[(i+2)%3]),mul(x[(i+2)%3],y[(i+1)%3])) for i in range(3))
def det(a):return (a[0]*a[3]-a[1]*a[2])%p
def mm(a,b):return tuple((a[2*i]*b[j]+a[2*i+1]*b[2+j])%p for i in range(2) for j in range(2))
def diff(a,b):return tuple((x-y)%p for x,y in zip(a,b))
def vm(u,a):return tuple((u[0]*a[j]+u[1]*a[2+j])%p for j in range(2))
def mscale(a,k):return tuple(x*k%p for x in a)
def ma(a,b):return tuple((x+y)%p for x,y in zip(a,b))
I=(1,0,0,1)
def decode(n):return tuple(n//p**i%p for i in (3,2,1,0))
def phi(m,x):return sub(x[1],mul(m,x[0]))
# Reconstruct D independently by the defining identity Phi_m = theta Phi_m D.
def d_for(m):
    a,b=m%p,m//p
    t=pow(N*b,-1,p)
    return (a*t%p,(a*a*t-b)%p,-t%p,-a*t%p)
Ds={d_for(m):m for m in range(49) if m//p}
assert len(Ds)==42
for D,m in Ds.items():
    assert mm(D,D)==mscale(I,pow(N,-1,p))
    for x in product(range(p),repeat=2):
        assert phi(m,x)==mul(p,phi(m,vm(x,D)))
def rank(rows):
    a=[list(r) for r in rows];r=0
    for j in range(len(a[0])):
        k=next((k for k in range(r,len(a)) if a[k][j]%p),None)
        if k is None:continue
        a[r],a[k]=a[k],a[r];s=pow(a[r][j]%p,-1,p);a[r]=[v*s%p for v in a[r]]
        for k in range(r+1,len(a)):
            t=a[k][j]%p
            if t:a[k]=[(v-t*w)%p for v,w in zip(a[k],a[r])]
        r+=1
        if r==len(a):break
    return r
def dd6(D,B):
    for ids in combinations(range(len(D)),3):
        rows=[]
        for i in ids:
            for j in range(2):
                rows.append([D[i][j],D[i][j+2],I[j],I[j+2],-B[i][j],-B[i][j+2]])
        if rank(rows)!=6:return False
    return True
def spread(A):return all(map(det,A)) and all(det(diff(a,b)) for a,b in combinations(A,2))
U=[(1,i) for i in range(p)]+[(0,1)]
L=[1]+[f(i,1) for i in range(p)]
b0=[(s,0,1) for s in range(p)]+[(1,0,0)]
V=(0,1,0)
def inplane(l,lam):
    return all(x<p for x in norm((l[0],mul(l[1],lam),l[2])))
def arc(ms,C,u):
    K=[(m,phi(m,vm(u,a)),1) for m,a in zip(ms,C)]+[V]
    lines=[norm(cross(a,b)) for a,b in combinations(K,2)]
    assert len(set(lines))==len(lines)
    return K,lines
def points_on(l):
    j=next(i for i,x in enumerate(l) if x)
    r,s=[i for i in range(3) if i!=j]
    for a,b in [(1,t) for t in range(49)]+[(0,1)]:
        v=[0,0,0];v[r]=a;v[s]=b
        v[j]=div(neg(add(mul(l[r],a),mul(l[s],b))),l[j])
        yield norm(v)
def counts(sec):
    return Counter(P for l in sec for P in points_on(l))
def freelines(K,sec):
    PG=[(1,a,b) for a in range(49) for b in range(49)]+[(0,1,a) for a in range(49)]+[(0,0,1)]
    num=counts(sec);free=[z for z in PG if not num[z]]
    # enumerate all sublines through triples of free points on each line
    groups={}
    for i,j in combinations(range(len(free)),2):
        line=norm(cross(free[i],free[j]))
        groups.setdefault(line,set()).update((i,j))
    fs=set(free);sublines=set()
    for g in groups.values():
        if len(g)<p+1:continue
        for i,j,k in combinations(sorted(g),3):
            x,y,z=free[i],free[j],free[k]
            # z = a x + b y up to scale, solve ratio
            ij=next((r,s) for r,s in combinations(range(3),2) if sub(mul(x[r],y[s]),mul(x[s],y[r])))
            r,s=ij
            a=sub(mul(z[r],y[s]),mul(z[s],y[r]))
            b=sub(mul(x[r],z[s]),mul(x[s],z[r]))
            subline=frozenset([x,y]+[norm(tuple(add(mul(a,v),mul(mul(f(t),b),w)) for v,w in zip(x,y))) for t in range(1,p)])
            if subline<=fs:sublines.add(subline)
    return len(free),len(sublines),frozenset(map(norm,b0))==next(iter(sublines)) if len(sublines)==1 else False
for line in Path(__file__).with_name("zeugen.txt").read_text().splitlines():
    if line.startswith("#") or not line:continue
    name,nums=line.split(": ")
    D,A=zip(*(tuple(map(decode,map(int,w.split("/")))) for w in nums.split()))
    ms=[Ds[d] for d in D];assert len(set(ms))==len(ms)
    B=[mm(a,d) for a,d in zip(A,D)]
    assert spread(A) and spread(B) and dd6(D,B)
    zcount=Counter();badpairs=0
    for i,j in combinations(range(len(A)),2):
        da,db=diff(A[i],A[j]),diff(B[i],B[j]);num=0
        for u in U:
            x,y=vm(u,da),vm(u,db)
            num+=(x[0]*y[1]-x[1]*y[0])%p==0
        # independent eigenvalue check: determinant pencil
        roots=[l for l in range(p) if not det(diff(db,mscale(da,l)))]
        assert bool(roots)==bool(num)
        assert num<=2 or any(db==mscale(da,l) for l in roots)
        zcount[num]+=1
    free=0;rotspread=0;zr=0
    for lam in L:
        a,b=inv[lam]%p,inv[lam]//p
        C=[ma(mscale(x,a),mscale(y,N*b)) for x,y in zip(A,B)]
        CB=[mm(c,d) for c,d in zip(C,D)]
        assert all(det(c) for c in C)
        # actual rank check on rotated DD system
        assert dd6(D,CB);rotspread+=spread(C)
        for u in U:
            K,sec=arc(ms,C,u);K0,_=arc(ms,A,u)
            assert all(y[1]==div(x[1],lam) for x,y in zip(K0[:-1],K[:-1]))
            zr+=1
    for u in U:
        K,sec=arc(ms,A,u)
        c1=not any(dot(P,l)==0 for P in b0 for l in sec)
        c2=not any(inplane(l,lam) for lam in L for l in sec)
        c3=all((x[0]*y[1]-x[1]*y[0])%p for i,j in combinations(range(len(A)),2) for x,y in [(vm(u,diff(A[i],A[j])),vm(u,diff(B[i],B[j])))])
        assert c1==c2==c3
        assert not any(inplane(l,1) or inplane(l,p) for l in sec)
        free+=c1
    print(name,len(A),"Z",sorted(zcount.items()),"free",free,"rot DD",zr//8,"rot spread",rotspread)
    if name in ("andre13_15","hall12"):
        K,sec=arc(ms,A,U[0])
        print("  subline sample u=(1,0)",freelines(K,sec))
# BL39 and parity checks on conic samples with enough points to invoke theorem.
PG=[(1,a,b) for a in range(49) for b in range(49)]+[(0,1,a) for a in range(49)]+[(0,0,1)]
for h in (0,1,2,7,10,15):
    K=[(1,t,mul(t,t)) for t in range(49)]+[(0,0,1)]
    K=K[h:];k=len(K);t=51-k
    assert k>=2*t+2
    sec=Counter(norm(cross(a,b)) for a,b in combinations(K,2))
    assert set(sec.values())=={1}
    KS={norm(x) for x in K};M=0; nfree=0; ns=counts(sec)
    for P in PG:
        if P in KS:continue
        s=ns[P];tau=k-2*s
        assert tau>=0 and tau%2==k%2
        if s:assert tau<=2*t;M=max(M,tau)
        else:nfree+=1
    print("conic",h,"k",k,"t",t,"max nonfree tangents",M,"free outside",nfree)
for h in range(3):
    K=49-7+1-h;t=8+h
    print("BB p=7 h",h,"k",K,"t",t,"min",(K-2*t+1)//2)
