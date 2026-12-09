# Repair the lower-corank incumbent without starting a new global search.
from stern_bau import *
from stern_bau_nachsuche import load_results
from itertools import combinations

def periods(q,W):
    W=set(W);z=min(W)
    return [add(w,scale(-1,z,q),q) for w in W if all(add(x,add(w,scale(-1,z,q),q),q) in W for x in W)]
q=7;cols,W=load_results()[(q,'FC',-1)];V,ix,C,A,U=setup(q,cols)
S={ix[w] for w in W};outside=set(range(len(V)))-S;nr=comb(q+2,2)*q*q
cnt=np.bincount(C[list(S)].ravel(),minlength=nr);assert cnt.min()>=1
print('REPAIR input W',len(W),'periods',fmt(periods(q,W)))
# A replacement may not lie on an axis: preserve m=1 at centre 0.
forbid={ix[scale(t,c,q)] for c in cols for t in range(q)}
out=np.array(sorted(outside-forbid));rowpoints=[set(np.flatnonzero((C==r).any(axis=1))) for r in range(nr)]
found=None
for nremove in (2,1):
    tested=solutions=0
    for rem in combinations(sorted(S-{0}),nremove):
        c=cnt-np.bincount(C[list(rem)].ravel(),minlength=nr);missing=np.flatnonzero(c==0);tested+=1
        cand=set(out)
        for r in missing:
            cand&=rowpoints[r]
            if not cand:break
        for y in sorted(cand):
            T=(S-set(rem))|{int(y)};w=[V[x] for x in T]
            if len(periods(q,w))==1:
                solutions+=1
                if found is None:found=w
    print('REPAIR',nremove,'remove, 1 add, tested',tested,'aperiodic solutions',solutions)
    if found is not None:break
if found is None:
    found=W+[V[int(out[0])]];print('REPAIR fallback: add one off-axis point',fmt([V[int(out[0])]]))
verify(q,cols,found);assert len(periods(q,found))==1
assert all(len(set(found)&{scale(t,c,q) for t in range(q)})==1 for c in cols)
print('REPAIR RESULT',q,'L',len(U),'m',1,'W',len(found),'delta',len(found)-q*q,'periods',len(periods(q,found)))
print('  Lambda',fmt(cols));print('  W',fmt(found))
print('ALL REPAIR CHECKS PASSED')
