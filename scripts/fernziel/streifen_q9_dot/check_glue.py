"""Reconstruct every globally linked candidate up to label renaming."""
from glue import masks,joins,families,label_cover,decode
import sys
import pathlib
from itertools import combinations
from collections import Counter
repo=pathlib.Path(sys.argv[1])
sys.path.insert(0,str(repo/'data/mds_q9'))
from check_mds_q9 import local_inv,load,is_mds
root=pathlib.Path(sys.argv[2])
_,X=load(repo/'data/mds_q9/codes/n06k2-02.txt.gz')
local={local_inv(X,6,2,x) for x in X}
print('Verschiedene lokale Invarianten in n06k2-02:',len(local))
dat=[masks(root/f'{a}.txt') for a in range(9)]
raw=[[list(map(int,l.split())) for l in (root/f'{a}.txt').read_text().splitlines()] for a in range(9)]
js=list(joins(dat))
assert len(js)==3
for z,J in enumerate(js):
    F=list(families([dat[a][i][1] for a,i in enumerate(J)]))
    assert len(F)==8    # a gluing must use all eight families; labels permutable
    F=label_cover(F)
    assert F is not None
    W=[]
    for a,d in enumerate(J):
        P=raw[a][d]
        for j,h in enumerate(P[:9]):W.append((a,*decode(h),0))
        for c,g in enumerate(F,1):
            t=9*(g[a]+1)
            for h in P[t:t+9]:W.append((a,*decode(h),c))
    assert len(W)==729 and is_mds(W,7,3)
    assert {w[:6] for w in W if w[6]==0}==set(X)
    mismatch=[]
    for c in range(6):
        for a in range(9):
            V=[w[:c]+w[c+1:] for w in W if w[c]==a]
            assert len(V)==81 and is_mds(V,6,2)
            if local_inv(V,6,2,min(V)) not in local:mismatch.append((c,a))
    assert mismatch
    print('Klebung',J,'vollständiger OA-Test OK; Schnitte ungleich n06k2-02:',len(mismatch),'erste:',mismatch[0])
    (root/f'zeuge-{z}.txt').write_text(''.join(' '.join(map(str,w))+'\n' for w in sorted(W)))
