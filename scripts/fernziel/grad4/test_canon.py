"""Kontrolle der Kanonisierung: Bahnzahl per C-Code gegen Union-Find mit Gruppenerzeugern."""
import itertools, sys
import numpy as np
from g4core import Lage

def check(q, m, binary):
    L = Lage(q); n = L.n; F = L.F
    # Erzeuger als Punktpermutationen
    gens = [L.padd[1 if q > 1 else 0]]          # Translation um Punkt 1 (reicht nicht allein)
    gens = [L.padd[a] for a in range(n)]
    for i in range(q):                            # Transpositionen (i, i+1) der Koordinaten
        P2 = L.P.copy(); P2[:, [i, i + 1]] = P2[:, [i + 1, i]]
        gens.append(L.index(P2))
    for mp in F.lin_maps():
        gens.append(L.index(mp[L.P]))
    if binary:
        tups = list(itertools.combinations(range(n), m))
    else:
        tups = list(itertools.combinations_with_replacement(range(n), m))
    key = {t: i for i, t in enumerate(tups)}
    par = list(range(len(tups)))
    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for g in gens:
        for t, i in key.items():
            j = key[tuple(sorted(g[list(t)]))]
            a, b = find(i), find(j)
            if a != b: par[a] = b
    nuf = len({find(i) for i in range(len(tups))})
    arr = np.full((len(tups), 4), -1); arr[:, :m] = np.array(tups)
    codes = L.canon(arr, binary)
    # Konsistenz: gleiche UF-Klasse <=> gleicher Code
    cls = {}
    ok = True
    for i in range(len(tups)):
        c = int(codes[i]); r = find(i)
        if cls.setdefault(r, c) != c: ok = False
    nc = len(set(codes.tolist()))
    print(f"q={q} m={m} bin={binary}: UF {nuf}, Codes {nc}, konsistent {ok}")
    return nuf == nc and ok

allok = True
for q, ms in ((3, (2, 3, 4)), (4, (2,))):
    for m in ms:
        for b in (True, False):
            if q == 4 and m == 3 and not b: continue
            allok &= check(q, m, b)
print("ALLE OK" if allok else "FEHLER")
