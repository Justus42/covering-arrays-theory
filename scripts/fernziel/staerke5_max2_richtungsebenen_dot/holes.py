from itertools import combinations
from check import F

def evalmap(f,A,w):return f.add(f.mul(A[0],w),f.mul(A[1],f.pow(w,f.p)))
def missing(f,visible):
    a=f.neg(f.sum(x for x,y in visible));b=f.neg(f.sum(y for x,y in visible))
    c=f.neg(f.sum(f.mul(x,x) for x,y in visible))
    d=f.neg(f.sum(f.mul(2,f.mul(x,y)) for x,y in visible))
    e=f.neg(f.sum(f.mul(y,y) for x,y in visible))
    disc=(f.sub(f.mul(2,c),f.mul(a,a)),f.sub(f.mul(2,d),f.mul(2,f.mul(a,b))),f.sub(f.mul(2,e),f.mul(b,b)))
    roots=[]
    # Enumerate at most q square roots of one coefficient, not p^4 maps.
    if disc[0]:
        for u in range(1,f.q):
            if f.mul(u,u)!=disc[0]:continue
            v=f.div(disc[1],f.mul(2,u))
            if f.mul(v,v)==disc[2]:roots.append((u,v))
    elif not disc[1]:
        roots=[(0,v) for v in range(f.q) if f.mul(v,v)==disc[2]]
    if not roots:return None
    u,v=roots[0]
    if any(evalmap(f,(u,v),w)==0 for w in range(1,f.q)):return None
    return { (f.div(f.add(a,u),2),f.div(f.add(b,v),2)), (f.div(f.sub(a,u),2),f.div(f.sub(b,v),2)) }

for p in (3,5,7):
    f=F(p)
    for switched in (False,True):
        L=[(0,c) if switched and f.pow(c,p+1)==1 else (c,0) for c in range(f.q)]
        for w in range(1,f.q):assert len({evalmap(f,A,w) for A in L})==f.q
        count=0
        for a,b in combinations(range(f.q),2):
            V=[x for j,x in enumerate(L) if j not in (a,b)]
            H=missing(f,V);assert H=={L[a],L[b]}
            count+=1
        print('holes',p,switched,count,flush=True)
    # Corrupted row: replace a visible map by an unrelated linearised map,
    # find one that fails the discriminant-square or kernel test.
    V=[(c,0) for c in range(2,f.q)]
    witnesses=[]
    for a in range(f.q):
        for b in range(1,f.q):
            W=[(a,b)]+V[1:]
            if missing(f,W) is None:
                witnesses.append((a,b))
                if len(witnesses)==2:break
        if len(witnesses)==2:break
    assert len(witnesses)==2 or p==3
    print('holes_negative',p,witnesses,flush=True)
