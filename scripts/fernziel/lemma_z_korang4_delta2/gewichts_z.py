"""Gewichteter Zylindersatz: Gegenbeispiele pruefen. Nur Standardbibliothek.

Zeugen (CP-SAT, cpsat/wz.py, cpsat/wzg.py) aus gewichts_z_zeugen.json:
  m = 1_S - sum_{x in N} 1_x auf F_p^3, N die negativen Punkte (nicht in S),
  Masse p^2, jede affine Ebene hat m-Masse = 0 mod p.
  Typ "graph": zusaetzlich hat jede Gerade in Richtung e3 die m-Masse 1
  (wie die Projektion einer Schicht laengs e in Lemma P mit einem
  verbleibenden negativen Punkt).
"""
import json
import os
from itertools import product

here = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(here, "gewichts_z_zeugen.json")))
for wit in data:
    p = wit["p"]
    S = {tuple(x) for x in wit["S"]}
    N = [tuple(x) for x in wit["negativ"]]
    assert not (S & set(N)) and len(S) == p*p + len(N)
    m = {x: 0 for x in product(range(p), repeat=3)}
    for x in S:
        m[x] += 1
    for x in N:
        m[x] -= 1
    planes = 0
    for u in product(range(p), repeat=3):
        if not any(u):
            continue
        for t in range(p):
            mass = sum(v for x, v in m.items() if (u[0]*x[0] + u[1]*x[1] + u[2]*x[2]) % p == t)
            assert mass % p == 0
            planes += 1
    extra = ""
    if wit["typ"] == "graph":
        for a, b in product(range(p), repeat=2):
            assert sum(m[(a, b, c)] for c in range(p)) == 1
        extra = ", jede e3-Gerade Masse 1"
    print(f"p={p} Typ {wit['typ']:9s} negative Punkte {len(N)}: |S|={len(S)}, "
          f"alle affinen Ebenen = 0 mod p{extra}: Gegenbeispiel bestaetigt")
