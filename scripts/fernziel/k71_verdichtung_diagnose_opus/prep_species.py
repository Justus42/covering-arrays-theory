"""Messung 3, Vorbereitung: schreibt für eine Spezies X = (6, 9², 5)-Code die Eingabe von ofix.c.
Kandidaten (Übereinstimmung <= 2 mit jedem Wort von X) und Muster-IDs wie lean_export/export.py
(`cand_levels_np`, `pat_ids`, Sortierung `skey`, wie mk_segp.py); zulässige Muster = von X nicht getroffen.
Aut(X): nauty-Erzeuger (mds_q9_t7/sym.py, `word_actions`), Abschluss zur vollen Elementliste; jedes
Element wird gegen X geprüft (bildet X auf X ab).
Format (Text): N NP G / N Zeilen: 6 Ziffern / N Zeilen: 20 Muster-IDs / NP Zeichen 0/1 (zulässig) /
G Zeilen: cm[6] sm[6][9] (Wort w -> w' mit w'[cm[i]] = sm[i][w[i]]) /
ROOT p0 m r_1..r_m: Wurzelmuster und Vertreter der heutigen Wurzel-Symmetrie (mds_q9_t7/sym.py `root_reduction`).
Aufruf: prep_species.py KLASSE AUSGABE"""
import sys, itertools
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'lean_export')); sys.path.insert(0, str(HERE.parent / 'mds_q9_t7'))
import export as E
from sym import word_actions, apply, root_reduction
cid, out = sys.argv[1], sys.argv[2]
cl = E.classes()
X, _ = E.words(cid, cl); X = sorted(X, key=E.enc)
n, t, k, q = 6, 2, 3, 9
Pc, _ = E.cand_levels_np(X, t)
L = sorted((E.enc(tuple(int(v) for v in w)) for w in Pc), key=lambda e: E.skey(e, n))
C = np.array([E.dec(e, n) for e in L], dtype=np.int64)
N = len(C)
PX, NP = E.pat_ids(np.array(X, dtype=np.int64), k)
adm = np.ones(NP, bool); adm[PX.ravel()] = False
PID, _ = E.pat_ids(C, k)
gens, grp = word_actions([tuple(x) for x in X], n, q)
def key(a): return (tuple(a[0]), tuple(tuple(r) for r in a[1]))
def comp(a, b):  # a nach b: w -> a(b(w))
    cmb, smb = b; cma, sma = a
    return ([cma[cmb[i]] for i in range(n)], [[sma[cmb[i]][smb[i][s]] for s in range(q)] for i in range(n)])
ident = (list(range(n)), [list(range(q)) for _ in range(n)])
G = {key(ident): ident}; frontier = [ident]
while frontier:
    nf = []
    for g in frontier:
        for h in gens:
            c = comp(h, g)
            if key(c) not in G:
                G[key(c)] = c; nf.append(c)
    frontier = nf
els = sorted(G.values(), key=key)   # Identität zuerst (kleinster Schlüssel)
assert key(els[0]) == key(ident)
assert abs(len(els) - float(grp)) < 0.5, (len(els), grp)
Xs = set(tuple(x) for x in X)
for g in els:
    assert set(apply(g, x) for x in X) == Xs
cset = set(map(tuple, C.tolist()))
for g in els[:50]:
    assert all(apply(g, tuple(w)) in cset for w in C.tolist()[:2000])
with open(out, "w") as f:
    f.write(f"{N} {NP} {len(els)}\n")
    for w in C.tolist(): f.write(" ".join(map(str, w)) + "\n")
    for r in PID.tolist(): f.write(" ".join(map(str, r)) + "\n")
    f.write("".join("1" if a else "0" for a in adm) + "\n")
    for cm, sm in els: f.write(" ".join(map(str, cm + [s for r in sm for s in r])) + "\n")
    # Wurzel-Symmetrie wie heute (mds_q9_t7/sym.py, root_reduction): Wurzelspalte c0 und Vertreterzeilen
    rows, ncols, c0, reps, weights, info = root_reduction([tuple(x) for x in X], [tuple(w) for w in C.tolist()], q, n, k, log=lambda s: None)
    col = {}
    for r, cs in enumerate(rows):
        for a, c in enumerate(cs): col.setdefault(c, int(PID[r, a]))
    p0 = col[c0]
    assert adm[p0] and all(p0 in PID[r].tolist() for r in reps)
    f.write(f"ROOT {p0} {len(reps)} " + " ".join(map(str, reps)) + "\n")
print(f"{cid}: N={N} NP={NP} adm={int(adm.sum())} |Aut|={len(els)} (nauty {grp})")
