# Eigene Gegenrechnung kappa*(q): ueber Traeger T (Mengen) statt Multimengen.
from itertools import combinations
def kappa(q, D):
    D=set(D); best=None
    for t in range(1,6):
        for T in combinations(range(q),t):
            if len({(d+u)%q for d in D for u in T})<q: continue
            # erreichbare Summen bei Laenge k >= t: sum(T) + Summen von (k-t) Elementen aus T
            sums={sum(T)%q}; k=t
            while k<=7:
                if any(s not in D for s in sums):
                    best=k if best is None else min(best,k); break
                sums={(s+u)%q for s in sums for u in T}; k+=1
        if best is not None and best<=t: break
    return best
for q in (9,15):
    r=q//3; ks=[kappa(q,D) for D in combinations(range(q),r+1)]
    from collections import Counter
    print(q, dict(sorted(Counter(ks).items())), 'kappa* =', max(ks), 'c_fail =', q+3-max(ks))
