#!/usr/bin/env python3
"""Unabhaengige Nachpruefung der Zeugnisketten des W-Fixpunkts (fixpunkt.cpp).

Benutzt nur Python und die von den C++-Programmen unabhaengige Bahnen- und
Zerlegungsrechnung aus ../mds_p11_rang7_rest/gegen.py (eigene Tiefensuche,
eigene Normierung). Fuer jede Kette  k: (q_1,t_1,D_1), ..., (q_m,t_m,D_m) mit q_m = k
wird geprueft: In der Zeile (t_i, D_i) des Paares (id, b_{q_i}) hat jede Fremdspalte
(x, y) ein nichtorthogonales Teilpaar unter (a,x),(a,y),(b,x),(b,y),(x,y), dessen
Bahn < k ist oder unter q_1..q_{i-1} vorkommt.
Aufruf: pruef_fix.py <fixpunkt-Ausgabe>
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'mds_p11_rang7_rest'))
import gegen as G

P = 11


def main():
    oid, reps = G.orbits()
    ident = tuple(range(P))
    orth = [k > 0 and G.dot(ident, reps[k]) == 0 for k in range(len(reps))]
    chains, cur = {}, None
    for line in open(sys.argv[1]):
        f = line.split()
        if f and f[0] == 'k':
            cur = int(f[1])
            if f[3] == 'JA':
                chains[cur] = []
        elif f and f[0] == 'z':
            chains[cur].append((int(f[1]), int(f[2]), int(f[3])))
    cache = {}
    nstep = ok = 0
    for k, ch in sorted(chains.items()):
        assert ch and ch[-1][0] == k, k
        killed = set()
        for q, t, D in ch:
            nstep += 1
            b = reps[q]
            if (q, t) not in cache:
                w = tuple((ident[i] + t * b[i]) % P for i in range(P))
                cols, arow = [], None
                for x, y in G.decompositions(w):
                    if {G.norm(x), G.norm(y)} == {G.norm(ident), G.norm(b)}:
                        arow = G.rowsig(x, y)
                        continue
                    ls = []
                    for u, v in ((ident, x), (ident, y), (b, x), (b, y), (x, y)):
                        if G.norm(u) == G.norm(v):
                            continue
                        l = G.pair_orbit(oid, u, v)
                        if l and not orth[l]:
                            ls.append(l)
                    cols.append((G.rowsig(x, y), ls))
                assert arow is not None
                cache[(q, t)] = (cols, arow)
            cols, arow = cache[(q, t)]
            good = all(any(l < k or l in killed for l in ls) for rs, ls in cols if rs[D] == arow[D])
            assert not orth[q] and q >= k
            if not good:
                print(f"FEHLER k {k} Schritt q {q} t {t} D {D}")
                sys.exit(1)
            killed.add(q)
            ok += 1
    print(f"Ketten {len(chains)} Schritte {nstep} bestaetigt {ok}")


if __name__ == '__main__':
    main()
