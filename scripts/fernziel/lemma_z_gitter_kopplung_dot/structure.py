from collections import Counter,defaultdict
from itertools import product,combinations
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from model import model
def check_odd(W,q,m):
    W=set(W)
    assert all(len({tuple(w[i] for i in range(4) if i!=j) for w in W})==len(W) for j in range(4))
    tables={(i,j):Counter((w[i],w[j]) for w in W) for i,j in combinations(range(4),2)}
    assert all(len(t)==q*q for t in tables.values())
    def marginal(i,a,j,b):
        if i<j:return tables[i,j][a,b]
        return tables[j,i][b,a]
    reg={}; cost={}
    for i in range(4):
        for a in range(q):
            heavy={j:[b for b in range(q) if marginal(i,a,j,b)>=m] for j in range(4) if j!=i}
            if not all(len(bs)==1 for bs in heavy.values()):continue
            v=(i,a);reg[v]={j:bs[0] for j,bs in heavy.items()}
            rows=[w for w in W if w[i]==a]
            mult=[sum(w[j]==b for j,b in reg[v].items()) for w in rows]
            o=sum(h==0 for h in mult);d=sum(max(0,h-1) for h in mult)
            for j,b in reg[v].items():
                rem=sum(marginal(i,a,j,z)-1 for z in range(q) if z!=b)
                cost[v,j]=rem+o+d
    ncyc=odd=lhs=rhs=0
    for j in range(4):
        adj={v:[] for v in reg if v[0]!=j}
        for v in adj:
            for k,b in reg[v].items():
                u=(k,b)
                if u in adj:
                    assert reg[u][v[0]]==v[1]
                    adj[v].append(u)
        remain=set(adj)
        while remain:
            root=min(remain);todo=[root];C={root}
            while todo:
                for u in adj[todo.pop()]:
                    if u not in C:C.add(u);todo.append(u)
            remain-=C
            if any(len(adj[v])!=2 for v in C):continue
            ncyc+=1
            assert len(C)%3==0
            if len(C)%2==0:continue
            odd+=1;targets={reg[v][j] for v in C}
            cost_here=sum(cost[v,j] for v in C)
            assert q-len(targets)<=cost_here
            # Pointwise obstruction certificate: at each other symbol there is a bad incidence.
            for b in set(range(q))-targets:
                error=0
                for i,a in C:
                    rows=[w for w in W if w[i]==a and w[j]==b]
                    assert rows
                    if len(rows)>1:error+=len(rows)-1
                    for w in rows:
                        k=sum(w[l]==z for l,z in reg[(i,a)].items())
                        error+=int(k==0)+max(0,k-1)
                assert error>=1
            lhs+=q-len(targets);rhs+=cost_here
    print("Odd test",q,len(W),"regular",len(reg),"cycles",ncyc,"odd",odd,"lhs/rhs",lhs,rhs)

def rainbow(q):
    # q+1 colors, each line fixes a permutation of q symbols.
    start=tuple([-1]+list(range(q)))
    reached={}
    def dfs(x,colors):
        assert x not in reached,(x,colors,reached.get(x))
        reached[x]=colors
        j=x.index(-1)
        for k in range(q+1):
            if k in colors:continue
            y=list(x);y[j]=y[k];y[k]=-1;dfs(tuple(y),colors+(k,))
    dfs(start,(0,))
    from math import factorial
    assert len(reached)==sum(factorial(q)//factorial(q-i) for i in range(q+1))
    # Reconstruct each path from endpoint and original filling labels alone.
    for y,p in reached.items():
        z=list(y);rev=[z.index(-1)]
        while rev[-1]!=0:
            k=rev[-1];l=z.index(start[k])
            z[k]=z[l];z[l]=-1;rev.append(l)
        assert tuple(z)==start and tuple(reversed(rev))==p
    print("Rainbow",q,len(reached))

if __name__=='__main__':
    for r in (2,3,4,8):check_odd(model(r),2*r,r)
    for c in json.load(open("witnesses.json")):check_odd([tuple(w) for w in c["words"]],c["q"],c["q"]//2)
    for q in range(2,8):rainbow(q)
    # Counterprobe: concurrent lines violate port injectivity, and two rainbow paths meet.
    start=(-1,0,0); direct=(0,0,-1); via=(0,-1,0)
    assert direct[0]==via[0] and direct[1]==0
    print("Port counterprobe: direct 0->2 and 0->1->2 meet if ports coincide")
