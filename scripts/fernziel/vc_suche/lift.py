#!/usr/bin/env python3
"""Lift r -> r+1: S' = {(y + c t, c) : y in S, c in F_q}, t in F_q^r, sum t = -1.

Lemma (Lift).  S' liegt in L_{r+1}.  Die (r)-Flachs vom Typ {1..r} sind
G_c = {x_{r+1} = c}; S' ∩ G_c = S + c t (Translation erhaelt alle Flaechen
vom Typ {i,j} ⊆ {1..r}).  Flaechen vom Typ {i, r+1} sind bedeckt genau dann,
wenn pr_{-i}(S) jede Gerade der Richtung pr_{-i}(t) in F_q^{r-1} trifft
(pr_{-i}: Koordinate i streichen).  Dann ist S' Ueberdeckung mit
e(S') = q e(S) und vc(S') >= sum_c vc(S + c t) = q vc(S)  (eine Packung in S'
schneidet jedes G_c in einer Packung).  Also vc(S')/e(S') >= vc(S)/e(S).

Aufruf: lift.py zeuge [max_t] [zeit_alpha]
Probiert alle t (bis max_t gueltige), bestimmt vc(S') exakt, schreibt den
besten Zeugen nach zeugen/lift_*.txt.
"""
import sys, time
from itertools import product
from huelle import Huelle, lies, schreibe
from alpha import alpha

pfad = sys.argv[1]
maxt = int(sys.argv[2]) if len(sys.argv) > 2 else 5
zeit = float(sys.argv[3]) if len(sys.argv) > 3 else 600
q, r, pts = lies(pfad)
H = Huelle(q, r)
add, mul, neg = H.add, H.mul, H.neg
S = [tuple(p) for p in pts]
e = len(S) - q ** (r - 2)
H1 = Huelle(q, r + 1)
print(f"# lift.py {pfad}: q={q} r={r} e={e} -> r={r+1}", flush=True)


def blockiert(t):
    for i in range(r):
        w = tuple(c for k, c in enumerate(t) if k != i)
        if all(c == 0 for c in w):
            return False
        pr = {tuple(c for k, c in enumerate(y) if k != i) for y in S}
        # jede Gerade z + F_q w muss pr treffen: Klassen von F_q^{r-1} modulo <w>
        getroffen = set()
        for z in pr:
            # kanonischer Vertreter der Geraden durch z: lexikographisch kleinster Punkt
            best = None
            for lam in range(q):
                p = tuple(add[a][mul[lam][b]] for a, b in zip(z, w))
                if best is None or p < best:
                    best = p
            getroffen.add(best)
        if len(getroffen) != q ** (r - 2):   # Anzahl Geraden = q^{r-1}/q
            return False
    return True


gueltig = []
for t in product(range(q), repeat=r):
    s = 0
    for c in t:
        s = add[s][c]
    if s == neg[1] and blockiert(t):
        gueltig.append(t)
print(f"gueltige t: {len(gueltig)}", flush=True)
best = None
for t in gueltig[:maxt]:
    S1 = []
    for y in S:
        for c in range(q):
            x = tuple(add[a][mul[c][b]] for a, b in zip(y, t)) + (c,)
            S1.append(H1.idx[x])
    assert H1.ist_ueberdeckung(S1) and H1.e(S1) == q * e
    t0 = time.time()
    a, ob, st, _ = alpha(H1, S1, zeit)
    vc = len(S1) - a
    print(f"t={t}: e'={q*e} vc'={vc} ({st}, vc' >= {len(S1)-ob}) vc'/e'={vc/(q*e):.4f} [{time.time()-t0:.1f} s]", flush=True)
    if st == "OPTIMAL" and (best is None or vc > best[0]):
        best = (vc, t, S1)
if best:
    vc, t, S1 = best
    name = pfad.split("/")[-1].replace(".txt", "")
    out = f"zeugen/lift_{name}_r{r+1}.txt"
    schreibe(out, H1, S1, f"vc={vc} methode=lift t={''.join(map(str,t))} aus {name}")
    print("Zeuge:", out)
