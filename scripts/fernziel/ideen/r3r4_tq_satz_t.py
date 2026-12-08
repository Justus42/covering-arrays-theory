# Abnahme Fable M3P: Satz T an echten lochfreien Mengen (echte Mengen erfuellen M3P).
# Pruefe (q-1) q^q <= (q+1)|U| + sum_{N^l} a_F b_F fuer N^d = leer (U = leer) und fuer N^d = alle (U = Vereinigung aller Gitter).
import random
from itertools import product, combinations
def check(q, S):
    n=q+2; B=q**q
    pairs=list(combinations(range(n),2)); faces={}
    for p in S:
        for (i,j) in pairs:
            key=(i,j,tuple(p[k] for k in range(n) if k not in (i,j)))
            faces.setdefault(key,set()).add((p[i],p[j]))
    assert len(faces)==len(pairs)*B   # lochfrei: jede 2-Flaeche getroffen
    grids=[]; sab=0
    for (i,j,fix),pts in faces.items():
        if len(pts)>=2:
            A={a for a,_ in pts}; Bv={b for _,b in pts}; sab+=len(A)*len(Bv)
            grids.append((i,j,fix,A,Bv))
    lhs=(q-1)*B
    # U = Vereinigung aller Nichtsingleton-Gitter
    U=set()
    for i,j,fix,A,Bv in grids:
        for a in A:
            for b in Bv:
                p=list(fix); p.insert(i,a); p.insert(j,b); U.add(tuple(p))
    return lhs, sab, (q+1)*len(U), lhs<=sab, lhs<=(q+1)*len(U)
rng=random.Random(20261208)
for q,trials in ((3,30),(4,6)):
    n=q+2; pts=list(product(range(q),repeat=n)); bad=0
    for t in range(trials):
        S=set(rng.sample(pts, rng.randrange(q**q, 2*q**q)))
        # lochfrei machen: fehlende 2-Flaechen mit Zufallspunkt fuellen
        for (i,j) in combinations(range(n),2):
            seen={tuple(p[k] for k in range(n) if k not in (i,j)) for p in S}
            for fix in product(range(q),repeat=n-2):
                if fix not in seen:
                    p=list(fix); p.insert(i,rng.randrange(q)); p.insert(j,rng.randrange(q)); S.add(tuple(p))
        r=check(q,S); bad+= not (r[3] and r[4])
        if t<2: print(q, '|S|',len(S),'(q-1)q^q',r[0],'Sum ab',r[1],'(q+1)|U|',r[2])
    print('q',q,'Mengen',trials,'Verletzungen',bad)
