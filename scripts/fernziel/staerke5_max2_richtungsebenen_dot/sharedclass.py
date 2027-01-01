from itertools import permutations
from collections import Counter
from functools import lru_cache

def solve(p):
    P=list(permutations(range(1,p)))
    P=[(0,)+s for s in P] # normalized g0(0)=0, pi(0)=0
    inv=[0]+[pow(i,-1,p) for i in range(1,p)]
    @lru_cache(None)
    def neighbors(g,C):
        cand=[]
        for x in range(p):
            forbidden={(g[(x+t)%p]-C*inv[t])%p for t in range(1,p)}
            cand.append(tuple(y for y in range(p) if y not in forbidden))
        order=sorted(range(p),key=lambda x:len(cand[x]));vals=[0]*p;out=[]
        def rec(k,used):
            if k==p:
                out.append(tuple(vals));return
            x=order[k]
            for y in cand[x]:
                if used>>y&1:continue
                vals[x]=y
                rec(k+1,used|1<<y)
        rec(0,0)
        return tuple(sorted(out))
    def affine(g):return all(g[x]==(g[0]+x*(g[1]-g[0]))%p for x in range(p))
    # For p=7, examine how many normalized g0 have a single compatible neighbor.
    h=Counter();active=[]
    for g in P:
        nums=tuple(len(neighbors(g,C)) for C in range(1,p))
        h[(affine(g),sum(n>0 for n in nums))]+=1
        if any(nums):active.append((g,nums))
    print('sharedclass preliminary',p,sorted(h.items()),'active',len(active),flush=True)
    # A full spread needs a neighbor for every other a; only nonzero C allowed.
    # Enumerate pi with pi(1)=1 by scaling second coordinate d (and c).
    # All rows constrained by g0, then propagate exact all pair constraints.
    feasible=Counter();nodes=0;bad=0;sample=None;shared=Counter();forms=Counter();samples={}
    for pi in P:
        if pi[1]!=1:continue
        for g0,ns in active:
            sets=[set(neighbors(g0,i*pi[i]%p)) for i in range(1,p)]
            if any(not x for x in sets):continue
            bad+=1
            def rec(chosen,lists):
                nonlocal nodes,sample
                nodes+=1
                if not lists:
                    ok=affine(pi) and all(affine(g) for g in chosen.values())
                    # All-linear spread if same affine slopes in g and affine c_a.
                    slopes={(g[1]-g[0])%p for g in chosen.values()}
                    off=[chosen[a][0] for a in range(p)]
                    regular=ok and len(slopes)==1 and affine(off)
                    feasible['regular_chart' if regular else 'other_chart']+=1
                    M=[(a,b,chosen[a][b],pi[a]) for a in range(p) for b in range(p)]
                    assert all(((A[0]-B[0])*(A[3]-B[3])-(A[1]-B[1])*(A[2]-B[2]))%p for i,A in enumerate(M) for B in M[:i])
                    dirs=[(1,t) for t in range(p)]+[(0,1)]
                    fam=[]
                    for u,v in dirs:
                        pts=[((u*a+v*c)%p,(u*b+v*d)%p) for a,b,c,d in M]
                        assert len(set(pts))==p*p
                        fam.append({frozenset(frozenset(i for i,(x,y) in enumerate(pts) if (s*x+t*y)%p==z) for z in range(p)) for s,t in dirs})
                    sizes=tuple(sorted(len(x&y) for i,x in enumerate(fam) for y in fam[:i]))
                    common=len(set.intersection(*fam))
                    shared[(regular,min(sizes),max(sizes),common)]+=1
                    forms[(regular,all(affine(g) for g in chosen.values()),len(slopes)==1)]+=1
                    if not regular and sample is None:sample=(pi,chosen.copy())
                    if not regular:samples.setdefault((min(sizes),max(sizes),common),(pi,chosen.copy()))
                    return
                i=min(lists,key=lambda a:len(lists[a]))
                for g in sorted(lists[i]):
                    new={};valid=True
                    for j,ls in lists.items():
                        if i==j:continue
                        C=(i-j)*(pi[i]-pi[j])%p
                        inter=ls.intersection(neighbors(g,C))
                        if not inter:valid=False;break
                        new[j]=inter
                    if valid:rec({**chosen,i:g},new)
            rec({0:g0},{i:sets[i-1] for i in range(1,p)})
    print('sharedclass exhaustive',p,'initial_pairs',bad,'nodes',nodes,'results',dict(feasible),'sample',sample,flush=True)
    print('sharedclass structure',p,sorted(forms.items()),sorted(shared.items()),flush=True)
    assert feasible
for p in (3,5,7):solve(p)
