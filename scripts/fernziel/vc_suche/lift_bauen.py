#!/usr/bin/env python3
"""Baut den Lift S' = {(y + c t, c)} aus einem Index-Zustand bzw. Zeugen und bestimmt vc(S') exakt.
Aufruf: lift_bauen.py q r zustand.idx t zeit ausgabe"""
import sys
from huelle import Huelle, schreibe
from alpha import alpha
q, r, f, tsp, zeit, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], float(sys.argv[5]), sys.argv[6]
t = tuple(int(c) for c in tsp)
H, H1 = Huelle(q, r), Huelle(q, r + 1)
S = [int(w) for w in open(f).read().split()]
assert H.ist_ueberdeckung(S)
a0, _, st0, _ = alpha(H, S)
S1 = [H1.idx[tuple(H.add[a][H.mul[c][b]] for a, b in zip(H.L[y], t)) + (c,)] for y in S for c in range(q)]
assert H1.ist_ueberdeckung(S1) and H1.e(S1) == q * H.e(S)
a1, ob, st, _ = alpha(H1, S1, zeit)
e, e1 = H.e(S), H1.e(S1)
print(f"S: q={q} r={r} e={e} vc={len(S)-a0} ({st0}); Lift t={tsp}: r={r+1} e'={e1} "
      f"vc'={len(S1)-a1} ({st}, vc' >= {len(S1)-ob}; Lemma >= {q*(len(S)-a0)}) vc'/e'={(len(S1)-a1)/e1:.4f}")
schreibe(f"zeugen/{out}_r{r}.txt", H, S, f"vc={len(S)-a0} methode=sa+liftbar t={tsp}")
schreibe(f"zeugen/{out}_r{r+1}.txt", H1, S1, f"vc={len(S1)-a1} ({st}) methode=lift t={tsp}")
