from functools import lru_cache

def starter(p):
    q=p*p
    def add(a,b): return ((a%p+b%p)%p)+p*((a//p+b//p)%p)
    def neg(a): return ((-a%p)%p) if a<p else (-a%p)+p*(-(a//p)%p)
    def sub(a,b): return add(a,neg(b))
    def diff(a,b): d=sub(a,b);return min(d,neg(d))
    opts={a:[] for a in range(1,q)}
    for a in opts:
        for b in opts:
            if a>=b or add(a,b)==0: continue
            d=diff(a,b);s=add(a,b)
            e=(a,b,d,s)
            opts[a].append(e);opts[b].append(e)
    nodes=0
    def rec(used,ds,ss,edges):
        nonlocal nodes
        nodes+=1
        if len(edges)==(q-1)//2:return edges
        cand=None
        for a in opts:
            if used>>a&1:continue
            local=[e for e in opts[a] if not used>>e[0]&1 and not used>>e[1]&1 and not ds>>e[2]&1 and not ss>>e[3]&1]
            if not local:return
            if cand is None or len(local)<len(cand):cand=local
        for a,b,d,s in cand:
            sol=rec(used|1<<a|1<<b,ds|1<<d,ss|1<<s,edges+[(a,b)])
            if sol:return sol
    sol=rec(0,0,0,[])
    return sol,nodes
if __name__=='__main__':
    for p in (3,5,7):
        print(p,starter(p),flush=True)
