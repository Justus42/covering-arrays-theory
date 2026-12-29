import sys,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
import ast, itertools, collections
from slot import *
# generic finite matroid intersection augmenting paths (linear/partition)
def maxcommon(vecs, groups, cap=2):
    n=len(vecs); U=set(range(n)); I=set()
    def lin(S):return rank(vecs[x] for x in S)==len(S)
    def lab(S):return max(collections.Counter(groups[x] for x in S).values(),default=0)<=cap
    while True:
        start=[x for x in U-I if lin(I|{x})]; todo=collections.deque(start); prev={x:None for x in start};end=None
        # outside -> inside if exchange in second matroid; inside -> outside if exchange in first.
        while todo:
            x=todo.popleft()
            if x not in I and lab(I|{x}):end=x;break
            neigh=(y for y in I if lab(I-{y}|{x})) if x not in I else (y for y in U-I if lin(I-{x}|{y}))
            for y in neigh:
                if y not in prev:prev[y]=x;todo.append(y)
        if end is None:
            R=set(prev); S=U-R
            a=rank(vecs[x] for x in S); b=sum(min(cap,v) for v in collections.Counter(groups[x] for x in R).values())
            assert a+b==len(I),(a,b,len(I),R,I)
            return I,S,a,b
        p=end
        while p is not None:
            I.symmetric_difference_update({p});p=prev[p]
        assert lin(I) and lab(I)

def brute(vecs,gs,cap=2):
    for t in range(rank(vecs),-1,-1):
        for I in itertools.combinations(range(len(vecs)),t):
            if max(collections.Counter(gs[i] for i in I).values(),default=0)<=cap and rank(vecs[i] for i in I)==t:return t
    assert False
if __name__=='__main__':
 import random
 random.seed(314)
 for _ in range(500):
    n=random.randrange(1,11);v=[random.randrange(16) for i in range(n)];g=[random.randrange(3) for i in range(n)]
    I,S,a,b=maxcommon(v,g);assert len(I)==brute(v,g)
 print('500 brute matroid counterchecks OK')
 v=[1,2,4,0,0];g=[0,0,0,1,1];I,S,a,b=maxcommon(v,g);assert rank(v)==3 and len(I)==2;print('separate rank+capacity false positive',rank(v),len(I),a,b)
 H=collections.Counter(); examples={}
 for ln in open('slot.txt'):
    if not ln.startswith('PASS'):continue
    z=ast.literal_eval(ln.split(' cap ')[0][5:]);src,k,d,c,p,r,L,*_=z
    LL,U,M,S,I,SI,Y,V,bad,K=make(k+1,d,c,p,r,L)
    W=[rem(a[4],SI) for a in V];groups=[a[:2]for a in V];target=3*len(U)-len(SI)
    I,subset,a,b=maxcommon(W,groups); H[src,k,target,len(I)]+=1
    assert len(I)<=target
    if len(V)<=12:assert len(I)==brute(W,groups)
 print('CQ8 models max common rank', sorted(H.items()))
