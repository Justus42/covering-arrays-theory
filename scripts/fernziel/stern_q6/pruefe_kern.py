#!/usr/bin/env python3
"""Prueft eine --nur-W-Loesung des Modells kern direkt an der Kernbedingung (stern_kern.py):
Lam lateinisch auf {1..q-1}; mu(x,y) = Farbe von (x,y,Lam(x,y)); Zeile x bijektiv auf F\\{x},
Spalte y bijektiv auf F\\{y}, Symbolklasse d bijektiv auf F\\{d}.  Aufruf: pruefe_kern.py <cnf> <ausgabe>"""
import sys
from pruefe_stern import lies
q, karte, wahr = lies(sys.argv[1], sys.argv[2])
F1 = range(1, q)
W, lam = set(), {}
for n, k in karte.items():
    if n in wahr:
        if k[0] == "s":
            W.add(tuple(map(int, k[1:])))
        else:
            lam[tuple(map(int, k[1:4]))] = int(k[4])
Lam = {}
for (x, y, z) in W:
    if x and y and z:
        assert (x, y) not in Lam
        Lam[x, y] = z
assert len(W) == q * q + q - 1 and len(Lam) == (q - 1) ** 2
mu = {k: lam[k + (Lam[k],)] for k in Lam}
for x in F1:
    assert sorted(Lam[x, y] for y in F1) == list(F1) == sorted(Lam[y, x] for y in F1)
    assert sorted(mu[x, y] for y in F1) == [a for a in range(q) if a != x]
    assert sorted(mu[y, x] for y in F1) == [a for a in range(q) if a != x]
for d in F1:
    assert sorted(mu[k] for k in Lam if Lam[k] == d) == [a for a in range(q) if a != d]
print("kern_geprueft")
