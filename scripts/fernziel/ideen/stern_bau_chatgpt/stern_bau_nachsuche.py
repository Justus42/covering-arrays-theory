# Second numerical stage of the same pass: local improvement with group-preserving swaps.
from stern_bau import *
from pathlib import Path

def load_results():
    out={}; key=None; cols=None; name=None
    for line in Path(__file__).with_name('stern_bau_rohausgabe.txt').read_text().splitlines():
        if line.startswith('CASE '):
            a=line.split();q=int(a[1]);name=a[2];cols=parse(' '.join(a[6:]))
        if line.startswith('RESULT '):
            a=line.split();key=(q,name,int(a[6]))
        if line.startswith('  W '):out[key]=(cols,parse(line[4:]))
    return out

def random_cap(q):
    rng=random.Random(9381);P=sorted({norm(v,q) for v in product(range(q),repeat=4) if any(v)})
    for _ in range(50):
        cols=[];forbid=set()
        for j in range(q+2):
            v=rng.choice([v for v in P if v not in forbid]);
            for w in cols:forbid.update(span(v,w,q))
            forbid.add(v);cols.append(v)
        H=[{add(v,scale(t,c,q),q) for v in span(a,b,q) for t in range(q)} for a,b,c in combinations(cols,3)]
        count=sum(sum(v in h for v in cols)-3 for h in H)//4
        # FC has exactly five coplanar quadruples; count for this cap is computed explicitly below.
        if count!=5:
            print('random cap',q,'coplanar quadruple count',count,flush=True);return cols
    raise AssertionError('no different cap')

def improve(q,cols,W,m,steps=16000):
    V,ix,C,A,U=setup(q,cols);n,J=C.shape;nr=J*q*q
    rng=np.random.default_rng(998+q+m);rr=random.Random(799+q+m)
    groups=np.zeros(n,dtype=int);groups[0]=-1
    axes=[]
    for j,v in enumerate(cols,1):
        ids=[ix[scale(t,v,q)] for t in range(1,q)];axes.append(ids)
        if m>0:groups[ids]=j
    # Translate CSV/previous incumbent to a centre requiring the fewest axis edits.
    if m>0:
        opts=[]
        for z in W:
            T={ix[add(w,scale(-1,z,q),q)] for w in W}
            edits=sum(abs(len(T&set(g))-(m-1)) for g in axes)
            opts.append((edits,z,T))
        _,z,T=min(opts,key=lambda x:(x[0],x[1]));req={0};allowed=set(range(n));
        for g in axes:
            req.update(sorted(g,key=lambda x:(x not in T,x))[:m-1]);allowed-=set(g)-req
        S=greedy(C,nr,req,allowed,T,rr,12)
    else:S={ix[v] for v in W}
    assert 0 in S
    if m>0:assert all(len(S&set(g))==m-1 for g in axes)
    rows=[np.flatnonzero((C==r).any(axis=1)) for r in range(nr)]
    # Sparse row lists are obtained without a solver, and every candidate row contains q^2 points.
    best=set(S);print('LOCAL start',q,'m',m,'W',len(best),flush=True)
    cnt=np.bincount(C[list(S)].ravel(),minlength=nr);weight=np.ones(nr,dtype=np.int64)
    selected=np.zeros(n,dtype=bool);selected[list(S)]=True;tabu=np.zeros(n,dtype=int)
    def remove(x):
        selected[x]=False;cnt[C[x]]-=1
    def insert(x):
        selected[x]=True;cnt[C[x]]+=1
    def drop_one():
        ids=np.flatnonzero(selected&(groups==0));loss=((cnt[C[ids]]==1)*weight[C[ids]]).sum(axis=1)
        x=int(rng.choice(ids[loss==loss.min()]));remove(x)
    drop_one();t=perf_counter();minmissing=nr
    for it in range(1,steps+1):
        miss=np.flatnonzero(cnt==0)
        if len(miss)==0:
            best=set(np.flatnonzero(selected));print('LOCAL improvement',q,'m',m,'W',len(best),'iteration',it,flush=True)
            drop_one();weight.fill(1);tabu.fill(0);minmissing=nr;continue
        minmissing=min(minmissing,len(miss))
        r=int(rng.choice(miss));ids=rows[r];ids=ids[(~selected[ids])&(groups[ids]>=0)]
        if m==1:ids=ids[groups[ids]==0]
        if not len(ids):raise AssertionError('empty candidate row')
        # For each possible insertion, evaluate its best same-group removal exactly.
        allsel=np.flatnonzero(selected); bestscore=None;choices=[]
        for g in np.unique(groups[ids]):
            adds=ids[groups[ids]==g];rem=allsel[groups[allsel]==g]
            if not len(rem):continue
            gains=((cnt[C[adds]]==0)*weight[C[adds]]).sum(axis=1)
            loss=((cnt[C[rem]]==1)*weight[C[rem]]).sum(axis=1)
            # Estimate score, then refine among candidate insertions of high gain.
            addscore=gains-(tabu[adds]>it)*3
            top=adds[np.argsort(-addscore,kind='stable')[:5]]
            for a in top:
                # Adding a protects the unique rows it shares with a removed point.
                protected=np.isin(C[rem],C[a]) & (cnt[C[rem]]==1)
                losses=loss-(protected*weight[C[rem]]).sum(axis=1)+(tabu[rem]>it)*3
                gain=int(((cnt[C[a]]==0)*weight[C[a]]).sum())-int(tabu[a]>it)*3
                score=gain-int(losses.min());b=int(rng.choice(rem[losses==losses.min()]))
                if bestscore is None or score>bestscore:bestscore=score;choices=[(int(a),b)]
                elif score==bestscore:choices.append((int(a),b))
        if not choices:raise AssertionError('no swap')
        a,b=choices[int(rng.integers(len(choices)))];insert(a);remove(b);tabu[a]=it+5;tabu[b]=it+5
        if it%10==0:weight[cnt==0]+=1
        if it%500==0:weight=np.maximum(1,weight//2)
        if it%2000==0:
            # Restart from the best feasible incumbent, retaining exact group cardinalities.
            selected[:]=False;selected[list(best)]=True;cnt[:]=np.bincount(C[list(best)].ravel(),minlength=nr);drop_one();weight.fill(1);tabu.fill(0)
    if not (cnt==0).any():best=set(np.flatnonzero(selected))
    W=[V[x] for x in best];verify(q,cols,W)
    if m>0:assert all(len(best&set(g))==m-1 for g in axes)
    print('LOCAL RESULT',q,'m',m,'W',len(W),'delta',len(W)-q*q,'iterations',steps,'sec',round(perf_counter()-t,3),'minmissing_last_target',minmissing,flush=True)
    print('  Lambda',fmt(cols),'\n  W',fmt(W),flush=True)
    return W

def main():
    a=load_results();q=7;cols,W=a[(7,'FC',-1)];
    # Reverse coordinates: explicit projective equivalence between the two cubic placements.
    other=[tuple(reversed(v)) for v in cols];other=[norm(v,q) for v in other]
    otherW=[tuple(reversed(v)) for v in W];verify(q,other,otherW)
    assert set(other)==set(a[(7,'cubic-extra',-1)][0]);print('Cubic equivalence confirmed; transported W',len(otherW),flush=True)
    c=random_cap(q);case(q,'random-cap',c,[])
    # Stronger numerical comparison, using the best incumbent at each stage.
    W=improve(q,cols,W,-1,6000)
    for m in (2,3):improve(q,cols,W,m,6000)
    print('ALL LOCAL CHECKS PASSED',flush=True)
if __name__=='__main__':main()
