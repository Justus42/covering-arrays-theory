"""Simultaneous gluing for the sole non-embeddable surviving species."""
from itertools import combinations
from functools import lru_cache
import sys
from pathlib import Path
triples=list(combinations(range(5),3))
pairs=list(combinations(range(5),2))
def decode(x):
    v=[0]*5
    for i in range(4,-1,-1):x,v[i]=divmod(x,9)
    assert x==0
    return v
def masks(file):
    S=[]
    for line in file.read_text().splitlines():
        c=list(map(int,line.split()))
        assert len(c)==81
        T=0;E=[0]*8
        for i,k in enumerate(c):
            w=decode(k)
            for j,(a,b,c0) in enumerate(triples):
                z=1<<(729*j+81*w[a]+9*w[b]+w[c0])
                assert not z&T
                T|=z
            if i>=9:
                for j,(a,b) in enumerate(pairs):
                    z=1<<(81*j+9*w[a]+w[b])
                    e=i//9-1
                    assert not z&E[e]
                    E[e]|=z
        S.append((T,E))
    return S
def joins(data):
    def go(a,mask,seq):
        if a==9:
            yield seq;return
        for i,(T,E) in enumerate(data[a]):
            if not (T&mask):yield from go(a+1,T|mask,seq+(i,))
    yield from go(0,0,())
def families(E):
    def go(a,mask,seq):
        if a==9:
            yield seq;return
        for j,M in enumerate(E[a]):
            if not mask&M:yield from go(a+1,mask|M,seq+(j,))
    yield from go(0,0,())
def label_cover(r):
    # A family covers one class (one strip-group from each of nine strips).
    # Eight families must partition the 72 groups.
    ds=[[] for i in range(72)]
    for v in r:
        z=sum(1<<(8*a+i) for a,i in enumerate(v))
        for a,i in enumerate(v):ds[8*a+i].append((z,v))
    @lru_cache(None)
    def cover(mask):
        if not mask:return ()
        cand=min(([e for e in ds[i] if mask&e[0]==e[0]] for i in range(72) if mask>>i&1),key=len)
        for z,v in cand:
            u=cover(mask^z)
            if u is not None:return (v,)+u
        return None
    return cover((1<<72)-1)
def main():
    dat=[masks(Path(sys.argv[1],f'{a}.txt')) for a in range(9)]
    print('Partitionen je Streifen:', [len(e) for e in dat])
    J=list(joins(dat))
    print('Simultane alte Tripelüberdeckungen:',len(J))
    H={}
    for s in J:
        f=tuple(families([dat[a][i][1] for a,i in enumerate(s)]))
        H[len(f)]=H.get(len(f),0)+1
        g=label_cover(f)
        if g is not None:print('Vollständiger Zeuge',s,g)
    print('Histogramm Zahl passender Einzel-Schichten:',H)
if __name__=='__main__':main()
