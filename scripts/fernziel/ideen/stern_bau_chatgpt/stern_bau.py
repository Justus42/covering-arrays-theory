import numpy as np
import scipy
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import coo_matrix, vstack
from itertools import product, combinations
from time import perf_counter
from math import comb
import random

# Prime fields, same digit encoding as repo. CSV coordinates copied verbatim.
DATA=[(5,'FC','1000 1111 1243 1342 1414 0001 0100','0000 4300 2110 4210 1020 2120 3430 0040 4101 3011 1221 3321 0131 4331 2241 0441 4402 4112 1122 3122 0322 2132 4042 1442 3103 0303 0413 4023 1133 2343 0104 2204 1304 0114 1314 4324 0424 4034 3234 1044 3144'),(5,'FD02','1020 1434 1222 1002 1310 1140 1000','0000 2100 4200 1300 3400 2011 4221 4031 1131 3231 4231 1331 3431 3012 2112 2212 1312 1412 3412 4022 3442 2113 1033 2043 2143 4143 4243 3343 3443 1024 2124 4224 1324 2324 4424 1334 3044'),(5,'FD04','0101 1214 1112 1423 1431 0011 0010','0000 0100 2100 0200 4200 0300 1300 0400 3400 2010 2210 4020 4420 1030 1130 3040 3340 4101 0201 1201 4201 4401 3202 3302 0402 2402 3402 0103 2103 3103 2203 2303 1104 0304 1304 4304 1404'),(7,'FC','1000 1111 1241 1326 1421 1546 1616 0001 0100','0000 4310 5610 3520 1620 3030 6340 2540 5050 6060 2301 0601 3211 6411 6611 2621 3631 4641 1251 2551 0461 5561 0502 1512 5122 6422 4332 2432 1442 4542 0152 3352 6562 1203 6303 1413 4023 0223 3433 4443 5453 2063 3363 0304 1314 2324 0234 6634 5144 3244 5354 4164 4364 1664 3105 4105 3505 2015 0115 2225 1035 1235 5535 4245 5255 6265 2406 5606 1116 2126 3136 1046 6146 0446 4056 6656 6166')]
def parse(s):return [tuple(map(int,v)) for v in s.split()]
def fmt(vs):return ' '.join(''.join(map(str,v)) for v in sorted(vs))
def add(a,b,q):return tuple((x+y)%q for x,y in zip(a,b))
def scale(a,v,q):return tuple(a*x%q for x in v)
def span(a,b,q):return frozenset(add(scale(s,a,q),scale(t,b,q),q) for s,t in product(range(q),repeat=2))
def norm(v,q):return scale(pow(next(x for x in v if x),-1,q),v,q)
def make_extra(q):
    core=[(1,t,t*t%q,t*t*t%q) for t in range(q)]+[(0,0,0,1)]
    sec=set().union(*(span(a,b,q) for a,b in combinations(core,2)))
    P=sorted({norm(v,q) for v in product(range(q),repeat=4) if any(v)})
    H=[{add(v,scale(t,c,q),q) for v in span(a,b,q) for t in range(q)} for a,b,c in combinations(core,3)]
    candidates=[(sum(v in h for h in H),v) for v in P if v not in sec and v!=(0,1,0,0)]
    n,v=min(candidates);print('extra cubic',q,'off-secant candidates excluding FC extra',len(candidates),'coplanar quadruples',n,'point',v,flush=True)
    return core+[v]
def setup(q,cols):
    V=list(product(range(q),repeat=4));ix={v:i for i,v in enumerate(V)};n=len(V);P=list(combinations(cols,2));J=len(P)
    U=[span(a,b,q) for a,b in P];assert len(set(U))==J and all(len(u)==q*q for u in U)
    S={(0,0,0,0)}
    for a in cols:
        S={add(v,scale(t,a,q),q) for v in S for t in range(q)}
        if len(S)==n:break
    assert len(S)==n
    C=np.empty((n,J),dtype=np.int32)
    for j,u in enumerate(U):
        todo=set(V);z=0
        while todo:
            v=min(todo);cos={add(v,w,q) for w in u};todo.difference_update(cos)
            C[[ix[w] for w in cos],j]=j*q*q+z;z+=1
        assert z==q*q
    A=coo_matrix((np.ones(n*J),(C.ravel(),np.repeat(np.arange(n),J))),shape=(J*q*q,n)).tocsc()
    return V,ix,C,A,U
def verify(q,cols,W):
    # Independent verifier via annihilators; no solver incidence matrix used.
    V=list(product(range(q),repeat=4));dot=lambda a,b:sum(x*y for x,y in zip(a,b))%q
    assert len(W)==len(set(W));W=set(W);L=set();missing=0
    for a,b in combinations(cols,2):
        normals=[v for v in V if dot(v,a)==dot(v,b)==0];assert len(normals)==q*q
        L.add(frozenset(normals));u=next(v for v in normals if any(v));v=next(v for v in normals if v not in {scale(c,u,q) for c in range(q)})
        missing+=q*q-len({(dot(u,w),dot(v,w)) for w in W})
    assert len(L)==comb(q+2,2) and missing==0,(len(L),missing)
    return missing
def greedy(C,nrows,required,allowed,start,rng,rounds):
    n,J=C.shape;required=set(required);mask=np.zeros(n,dtype=bool);mask[list(allowed)]=True;best=None
    for r in range(rounds):
        if r==0:S=set(start)&allowed
        elif best is not None and r%4!=0:
            S=set(best);cand=sorted(S-required);rng.shuffle(cand);S.difference_update(cand[:max(1,int(len(cand)*rng.uniform(.08,.38)))])
        else:S=set()
        S|=required;count=np.bincount(C[list(S)].ravel(),minlength=nrows);selected=np.zeros(n,dtype=bool);selected[list(S)]=True
        while (count==0).any():
            gains=(count[C]==0).sum(axis=1);gains[~mask|selected]=-1;mx=gains.max();assert mx>0
            x=int(rng.choice(np.flatnonzero(gains==mx).tolist()));S.add(x);selected[x]=True;count[C[x]]+=1
        cand=sorted(S-required);rng.shuffle(cand)
        for x in cand:
            if (count[C[x]]>1).all():S.remove(x);count[C[x]]-=1
        if best is None or len(S)<len(best):best=S
    return best
def case(q,name,cols,seed):
    V,ix,C,A,U=setup(q,cols);n,J=C.shape;nrows=J*q*q;rng=random.Random(736+q+sum(map(ord,name)))
    print('CASE',q,name,'L',len(U),'Lambda',fmt(cols),flush=True)
    base={ix[v] for v in seed};allids=set(range(n));axes=[[ix[scale(c,v,q)] for c in range(1,q)] for v in cols];ax=set().union(*map(set,axes))
    if seed:verify(q,cols,seed);print('CSV verified',len(seed),flush=True)
    H4=None
    for a,b,c in combinations(cols,3):
        H={add(v,scale(t,c,q),q) for v in span(a,b,q) for t in range(q)}
        if sum(v in H for v in cols)>=4:H4=H;break
    assert H4 is not None
    print('coplanar witness',fmt(v for v in cols if v in H4),flush=True)
    for k in range(q):
        assert 2*k>q-1 or J*k*k < q*q*(q-1)+(q*q-2)*k
        print('PURE',q,name,'m',k+1,'excluded', 'H4' if 2*k>q-1 else 'intersection count',flush=True)
    for m in [-1]+list(range(1,q+1)):
        t=perf_counter();req={0};allowed=set(allids)
        if m!=-1:
            req|={x for line in axes for x in sorted(line,key=lambda x:(x not in base,x))[:m-1]};allowed-=ax-req
        S=greedy(C,nrows,req,allowed,base,rng,rounds=15 if q==5 else 8)
        heuristic=len(S);lb=np.zeros(n);ub=np.zeros(n);lb[list(req)]=1;ub[list(allowed)]=1
        # scipy.milp has no x0: greedy uses the incumbent; MILP uses a strict improvement cutoff.
        M=vstack([A,np.ones((1,n))],format='csc');lower=np.r_[np.ones(nrows),0];upper=np.r_[np.full(nrows,np.inf),len(S)-1]
        res=milp(np.ones(n),integrality=np.ones(n),bounds=Bounds(lb,ub),constraints=LinearConstraint(M,lower,upper),options={'time_limit':1.0,'mip_rel_gap':0.0})
        if res.x is not None:
            T=set(np.flatnonzero(res.x>.5));assert req<=T<=allowed;assert len(T)<len(S);S=T
        W=[V[x] for x in S];verify(q,cols,W);assert req<=S<=allowed
        print('RESULT',q,name,'L',J,'m',m,'W',len(W),'delta',len(W)-q*q,'greedy',heuristic,'solver_status',res.status,'dual',getattr(res,'mip_dual_bound',None),'sec',round(perf_counter()-t,3),flush=True)
        print('  fixed axes',fmt(V[x] for x in req),'\n  W',fmt(W),flush=True)
        if m==-1:base=S

def main():
    print('versions numpy',np.__version__,'scipy',scipy.__version__,flush=True)
    for q,name,c,s in DATA:case(q,name,parse(c),parse(s))
    case(7,'cubic-extra',make_extra(7),[])
    print('ALL CHECKS PASSED',flush=True)
if __name__=='__main__':main()
