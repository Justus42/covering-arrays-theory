"""Complete enumeration of fixed-pair matrices for p=7; no external packages."""
from itertools import combinations
from collections import Counter
import hashlib
T=list(combinations(range(7),3));P=list(combinations(range(7),2))
Pmask=[sum(1<<P.index(e)for e in combinations(t,2))for t in T]
good=[]
def rec(i,m,pe,de,k):
    if k>=5 and min(de)>=2:good.append((m,k,pe,tuple(de)))
    if k==7:return
    for j in range(i,len(T)):
        if pe&Pmask[j]:continue
        n=de.copy()
        for v in T[j]:n[v]+=1
        rec(j+1,m|1<<j,pe|Pmask[j],n,k+1)
rec(0,0,0,[0]*7,0)
G={g[0]for g in good};assert len(G)==len(good)
print("partial STS:",sorted(Counter(g[1]for g in good).items()))
by=[[g[0]for g in good if g[0]>>i&1]for i in range(len(T))]
nodes=0
def search(left,parts):
    global nodes
    nodes+=1
    if not left:
        if len(parts)==6:yield tuple(sorted(parts))
        return
    if len(parts)==6 or not 5*(6-len(parts))<=left.bit_count()<=7*(6-len(parts)):return
    opts=min(([m for m in by[i]if left&m==m]for i in range(len(T))if left>>i&1),key=len)
    for m in opts:yield from search(left^m,parts+[m])
full=(1<<35)-1
lst=list(search(full,[]));S=sorted(set(lst))
assert len(lst)==len(S)==3360
print("partitions:",len(S),"nodes",nodes,"profiles",sorted(Counter(tuple(sorted(m.bit_count()for m in a))for a in S).items()))
# Adjacent transpositions generate S_7. Orbit enumeration, no heuristic pruning.
maps=[]
index={t:i for i,t in enumerate(T)}
for i in range(6):
    p=list(range(7));p[i],p[i+1]=p[i+1],p[i]
    maps.append([index[tuple(sorted(p[x]for x in t))]for t in T])
memo={}
for m in G:
    memo[m]=tuple(sum(1<<md[j]for j in range(35)if m>>j&1)for md in maps)
    assert all(n in G for n in memo[m])
left=set(S);reps=[]
while left:
    a=min(left);left.remove(a);O={a};Q=[a]
    while Q:
        b=Q.pop()
        for i in range(6):
            c=tuple(sorted(memo[m][i]for m in b))
            if c not in O:
                assert c in left;left.remove(c);O.add(c);Q.append(c)
    reps.append(a);print("orbit",len(O),a)
assert len(reps)==2
# Membership of each block in all admissible partitions.
B={}
for i,Q in enumerate(S):
    for m in Q:B[m]=B.get(m,0)|(1<<i)
adj={m:set()for m in B}
for Q in S:
    for m in Q:adj[m].update(n for n in Q if n!=m)
SS=set(S)
def check_matrix(M):
    assert len(M)==6 and len(set(M))==6
    for r in M:
        assert tuple(sorted(r)) in SS
    for b in range(6):
        assert tuple(sorted(r[b]for r in M)) in SS
    for t in range(35):
        assert len({next(b for b in range(6)if r[b]>>t&1)for r in M})==6
for ix,R in enumerate(reps):
    rows=[]
    for Q in S:
        d=[sum(1<<j for j in range(6)if R[j] in adj[m])for m in Q]
        def assign(i,used,row):
            if i==6:
                a=[0]*6
                for m,j in zip(Q,row):a[j]=m
                rows.append(tuple(a));return
            for j in range(6):
                if d[i]>>j&1 and not used>>j&1:assign(i+1,used|1<<j,row+[j])
        assign(0,0,[])
    rows.sort()
    assert len(rows)==len(set(rows))
    masks=[tuple(B[m]for m in row)for row in rows]
    n=0;nodes=0;out=[]
    def solve(A,used,dom):
        global nodes,n
        nodes+=1
        if len(A)==6:
            check_matrix(A);n+=1;out.append(tuple(A));return
        for k,(i,d) in enumerate(dom):
            row=rows[i]
            if any(x&y for x,y in zip(row,used)):continue
            new=[x|y for x,y in zip(row,used)]
            ds=[]
            for j,_ in dom[k+1:]:
                r=rows[j]
                if any(x&y for x,y in zip(r,new)):continue
                nd=tuple(x&y for x,y in zip(d,masks[j]))
                if all(nd):ds.append((j,nd))
            if len(ds)>=5-len(A):solve(A+[row],new,ds)
    initial=[(i,tuple(B[m]&B[r]for m,r in zip(row,R)))for i,row in enumerate(rows)]
    solve([R],list(R),initial)
    assert len(out)==len(set(out))==16752
    path=f'matrices{ix}.txt'
    with open(path,'w')as f:
        for a in out:f.write(' '.join(str(m)for r in a for m in r)+'\n')
    print("matrix registry",ix,"rows",len(rows),"nodes",nodes,"matrices",n,"sha256",hashlib.sha256(open(path,'rb').read()).hexdigest())
    # Nonempty real local matrix witness (first model): checked without assuming cyclic matchings.
    print("first matrix",ix,out[0])
    # Negative control: duplicate row, although each individual row is a valid partition.
    bad=list(out[0]);bad[1]=bad[0]
    try:check_matrix(bad)
    except AssertionError:print("negative control: repeated valid row rejected")
    else:raise AssertionError("matrix checker accepted a repeated row")
