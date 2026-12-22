from itertools import product,combinations
from collections import Counter
p=11
Q={x*x%p for x in range(1,p)}
N=set(range(1,p))-Q
def syndrome(w):
    return sum(pow(3,i,p)*w[i] for i in range(5))%p,sum(pow(4,i,p)*w[i] for i in range(5))%p
def code():
    C=[]
    for v in product(range(p),repeat=4):
        w=v+(-sum(v)%p,)
        a,b=syndrome(w)
        if (a,b)==(0,0) or (a in Q and b==0) or (a==0 and b in N):C.append(w)
    assert len(C)==p**3
    assert all(len({tuple(w[i] for i in J) for w in C})==p**3 for J in combinations(range(5),3))
    return C
def family(C,root):
    k=len(C[0]); pairs=list(combinations(range(k),2)); L=len(pairs)*p*p
    items=[tuple(j*p*p+w[a]*p+w[b] for j,(a,b) in enumerate(pairs)) for w in C]
    col=[0]*L
    for i,ii in enumerate(items):
        for j in ii:col[j]|=1<<i
    def conflict(ii):
        v=0
        for j in ii:v|=col[j]
        return v
    bad=list(map(conflict,items))
    cover=[sum(1<<j for j in ii) for ii in items]
    allw=(1<<len(C))-1; allc=(1<<L)-1
    result=[];nodes=0
    def rec(cand,open_,sel):
        nonlocal nodes
        nodes+=1
        if not open_:
            assert len(sel)==p*p
            result.append(tuple(sorted(sel)));return
        if cand.bit_count()<p*p-len(sel):return
        m=open_;opts=None;best=len(C)+1
        while m:
            low=m&-m;j=low.bit_length()-1;m^=low
            u=cand&col[j];n=u.bit_count()
            if n==0:return
            if n<best:opts=u;best=n
            if n==1:break
        while opts:
            low=opts&-opts;i=low.bit_length()-1;opts^=low
            rec(cand&~bad[i],open_&~cover[i],sel+[i])
    rec(allw&~bad[root],allc&~cover[root],[root])
    print('root',root,C[root],'nets',len(result),'nodes',nodes,flush=True)
    return result
C=code(); I={w:i for i,w in enumerate(C)}; sy=list(map(syndrome,C))
# Translation group ker H and square scaling preserve C. 3 orbits: zero, A squares, B nonsquares.
key=lambda s:0 if s==(0,0) else (1 if s[0] else 2)
roots=[next(i for i,s in enumerate(sy) if key(s)==j) for j in range(3)]
rootnets=[family(C,r) for r in roots]
allnets=set()
for v,(a,b) in zip(C,sy):
    o=key((a,b)); root=roots[o]; w=C[root]; aa,bb=sy[root]
    m=1 if o==0 else (a*pow(aa,-1,p)%p if aa else b*pow(bb,-1,p)%p)
    assert m in Q
    sh=tuple((u-m*t)%p for u,t in zip(v,w))
    assert sum(sh)%p==0 and syndrome(sh)==(0,0)
    for net in rootnets[o]:
        new=tuple(sorted(I[tuple((m*t+u)%p for t,u in zip(C[j],sh))] for j in net))
        allnets.add(new)
nets=sorted(allnets)
for net in nets:
    assert len(net)==121
    for a,b in combinations(range(5),2):assert len({(C[i][a],C[i][b]) for i in net})==121
inc=Counter(x for net in nets for x in net); print('all nets',len(nets),'incidence histogram',dict(sorted(Counter(inc[i] for i in range(len(C))).items())))
sets=[sum(1<<i for i in net) for net in nets]
cols=[[k for k,m in enumerate(sets) if m>>i&1] for i in range(len(C))]
solutions=[]
def part(m,sol):
    if not m:solutions.append(tuple(sol));return
    i=(m&-m).bit_length()-1
    for k in cols[i]:
        if (sets[k]&m)==sets[k]:part(m^sets[k],sol+[k])
part((1<<len(C))-1,[])
print('partitions',len(solutions))
for sol in solutions:
    ext=[None]*len(C)
    for a,j in enumerate(sol):
        synd={sy[i] for i in nets[j]};assert len(synd)==1
        for i in nets[j]:ext[i]=C[i]+(a,)
    assert all(len({tuple(w[i] for i in J) for w in ext})==p**3 for J in combinations(range(6),3))
    print('ext agrees with unique partition by syndrome; OA(3) checked')
    # seventh column: fix zero word; no net through it
    assert not family(ext,0)
