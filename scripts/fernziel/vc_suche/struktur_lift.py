#!/usr/bin/env python3
"""Inzidenzstruktur fuer sa.c mit Zusatzbloecken fuer einen m-fachen Lift.

Lift: S^(m) = {(y + sum_k c_k t_k, c_1, ..., c_m) : y in S, c in F_q^m},
t_k in F_q^r mit sum t_k = -1.  S^(m) ist genau dann Ueberdeckung von L_{r+m},
wenn S Ueberdeckung von L_r ist und S jeden Zusatzblock trifft:
 (a) je k und i: {y in L_r : pr_{-i}(y) in z + F_q pr_{-i}(t_k)}  (Typ {i, r+k}),
 (b) je k < l:   {y0 + lam (t_k - t_l) : lam in F_q}, y0 in L_r     (Typ {r+k, r+l}).
Zusatzbloecke sind reine Bedeckungsbedingungen (keine Konflikte in S).
Aufruf: struktur_lift.py q r datei t1 [t2 ...]   (t als Ziffernfolge, z. B. 1113)
"""
import sys
from huelle import Huelle

q, r, pfad = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
ts = [tuple(int(c) for c in a) for a in sys.argv[4:]]
H = Huelle(q, r)
add, mul, neg = H.add, H.mul, H.neg
for t in ts:
    assert len(t) == r and H.summe(t) == neg[1], t
bloecke = set()
for t in ts:
    for i in range(r):
        w = tuple(c for k, c in enumerate(t) if k != i)
        assert any(w), "pr_{-i}(t) = 0: Lift unmoeglich"
        kl = {}
        for n, y in enumerate(H.L):
            z = tuple(c for k, c in enumerate(y) if k != i)
            rep = min(tuple(add[a][mul[l][b]] for a, b in zip(z, w)) for l in range(q))
            kl.setdefault(rep, []).append(n)
        for B in kl.values():
            assert len(B) == q
            bloecke.add(tuple(sorted(B)))
for a in range(len(ts)):
    for b in range(a + 1, len(ts)):
        u = tuple(add[x][neg[y]] for x, y in zip(ts[a], ts[b]))
        assert any(u)
        for n, y in enumerate(H.L):
            B = tuple(sorted(H.idx[tuple(add[p][mul[l][s]] for p, s in zip(y, u))]
                             for l in range(q)))
            bloecke.add(B)
flaechen = {tuple(sorted(F)) for F in H.flaechen}
extra = sorted(bloecke - flaechen)
with open(pfad, "w") as f:
    f.write(f"{len(H.L)} {len(H.flaechen)} {q} {len(H.typen)} {q**(r-2)} {len(extra)}\n")
    for F in H.flaechen:
        f.write(" ".join(map(str, F)) + "\n")
    for B in extra:
        f.write(" ".join(map(str, B)) + "\n")
print(f"{pfad}: {len(H.flaechen)} Flaechen, {len(extra)} Zusatzbloecke")
