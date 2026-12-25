# Independent second program (different data structures and search) for the arc count.
# Plane: points F_p^4; components = explicit subspaces; lines = cosets (frozensets).
# Counts dual arcs of the form (one line per visible class, no point on three lines).
import sys, itertools
p=int(sys.argv[1]); q=p*p
def components(g):
    comps=[]
    vecs=[(a,b) for a in range(p) for b in range(p)]
    for v in range(q):
        s=(v//p,v%p,g[v]//p,g[v]%p)
        comp=frozenset((x[0],x[1],(x[0]*s[0]+x[1]*s[2])%p,(x[0]*s[1]+x[1]*s[3])%p) for x in vecs)
        comps.append(comp)
    comps.append(frozenset((0,0,y[0],y[1]) for y in vecs))
    # verify spread: partition of nonzero vectors
    seen={}
    for i,c in enumerate(comps):
        assert len(c)==q and (0,0,0,0) in c
        for w in c:
            if w!=(0,0,0,0):
                assert w not in seen, "not a spread"
                seen[w]=i
    assert len(seen)==q*q-1
    return comps
def add(u,w): return tuple((a+b)%p for a,b in zip(u,w))
def lines_of(comp):
    pts=list(itertools.product(range(p),repeat=4)); done=set(); L=[]
    for u in pts:
        if u in done: continue
        l=frozenset(add(u,w) for w in comp); L.append(l); done|=l
    assert len(L)==q
    return L
def count(comps, a, b, mode, limit_l3=None):
    vis=[i for i in range(q+1) if i not in (a,b)]
    L={c:lines_of(comps[c]) for c in vis}
    O=(0,0,0,0)
    l1=[l for l in L[vis[0]] if O in l][0]; l2=[l for l in L[vis[1]] if O in l][0]
    third=[l for l in L[vis[2]] if O not in l]
    if limit_l3 is not None: third=third[:limit_l3]
    res=[]
    for l3 in third:
        chosen=[l1,l2,l3]
        usage={}
        ok=True
        for l in chosen:
            for pt in l: usage[pt]=usage.get(pt,0)+1
        if any(v>2 for v in usage.values()): res.append(0); continue
        rest=vis[3:]
        cnt=0
        def rec(rest):
            nonlocal cnt
            if not rest: cnt+=1; return
            # dynamic: class with fewest feasible lines
            best=None
            for c in rest:
                feas=[l for l in L[c] if all(usage.get(pt,0)<2 for pt in l)]
                if best is None or len(feas)<len(best[1]): best=(c,feas)
                if not feas: return
            c,feas=best; r2=[x for x in rest if x!=c]
            for l in feas:
                for pt in l: usage[pt]=usage.get(pt,0)+1
                rec(r2)
                for pt in l: usage[pt]-=1
        rec(rest); res.append(cnt)
    return res
if __name__=="__main__":
    for line in open(sys.argv[2]):
        head,rest=line.split(':'); g=list(map(int,rest.split())); cid=int(head.split()[0])
        if len(sys.argv)>3 and cid!=int(sys.argv[3]): continue
        comps=components(g)
        if len(sys.argv)>5:
            a,b=int(sys.argv[4]),int(sys.argv[5]); lim=int(sys.argv[6]) if len(sys.argv)>6 else None
            r=count(comps,a,b,0,lim); print("class",cid,"pair",a,b,"counts",r,flush=True)
        else:
            sums={}
            for a in range(q+1):
                for b in range(a+1,q+1):
                    r=count(comps,a,b,0); sums[sum(r)]=sums.get(sum(r),0)+1
            print("class",cid,"sum histogram over pairs",sums,flush=True)
