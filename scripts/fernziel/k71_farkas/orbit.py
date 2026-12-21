"""Bahnen von G = Aut(X) (nauty, sym.word_actions der bestehenden Kette) auf Kandidaten und offenen Mustern.
Das LP A x = 1, x >= 0 ist G-invariant; mitteln über G zeigt: zulässig <=> das Bahnen-LP zulässig ist
(Variable z_O je Kandidatenbahn O, Gleichung je Musterbahn P mit Koeffizient a_PO = #{c in O : c trifft p_P}).
Ausgabe: work/orb_{i}.npz mit corb (Bahn je Kandidat), porb (Bahn je Muster), grp (|G| als Text)."""
import json, os, sys
import numpy as np
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mds_q9_t7")
sys.path.insert(0, SRC)
from sym import word_actions, apply, UF
from build import pats

def orbits(i):
    sp = json.load(open(os.path.join(SRC, "species4.json")))
    X = [tuple(w) for w in sp[i][1]]
    d = np.load(f"work/A_{i}.npz")
    C = [tuple(map(int, w)) for w in d["C"]]; need = d["need"]
    pidx = {int(p): j for j, p in enumerate(need)}
    acts, grp = word_actions(X, 6, 9)
    cidx = {w: j for j, w in enumerate(C)}
    uc, up = UF(len(C)), UF(len(need))
    Xs = set(X)
    for a in acts:
        assert {apply(a, w) for w in X} == Xs
        for j, w in enumerate(C):
            w2 = apply(a, w); j2 = cidx[w2]
            uc.u(j, j2)
    from build import SUBS
    sidx = {S: s for s, S in enumerate(SUBS)}
    for a in acts:
        cm, sm = a
        for j, p in enumerate(need):
            s, v = divmod(int(p), 729); S = SUBS[s]; vals = (v // 81, (v // 9) % 9, v % 9)
            img = sorted((cm[c], sm[c][x]) for c, x in zip(S, vals))
            S2 = tuple(c for c, _ in img); v2 = img[0][1] * 81 + img[1][1] * 9 + img[2][1]
            up.u(j, pidx[sidx[S2] * 729 + v2])
    cr = np.array([uc.f(j) for j in range(len(C))]); pr = np.array([up.f(j) for j in range(len(need))])
    _, corb = np.unique(cr, return_inverse=True); _, porb = np.unique(pr, return_inverse=True)
    np.savez_compressed(f"work/orb_{i}.npz", corb=corb, porb=porb, grp=str(grp))
    return corb.max() + 1, porb.max() + 1, grp

if __name__ == "__main__":
    for i in map(int, sys.argv[1:]):
        print(i, *orbits(i), flush=True)
