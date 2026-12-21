#!/usr/bin/env python3
"""H4-Moonshot, Rechnung 4: gemeinsame Merkmale der 96 Spezies von 4-MOLS(9).

Fuer jeden der 96 Vertreter (Bildung wie in ../mds_q9_t7/species4.py: Spaltenstreichungen der 56 Spezies
von 5-MOLS(9) und die 22 maximalen nach Egan-Wanless) wird gezaehlt:
  - |Aut| (Aequivalenzen des (6, 81, 5)-Codes auf sich: Spaltenpermutation, Symbolpermutation je Spalte),
  - wie viele seiner 20 lateinischen Quadrate (Spaltentripel) planar sind, d. h. als Spaltentripel in einer
    der affinen Ebenen der Ordnung 9 vorkommen (Spezies der lateinischen Quadrate = Aequivalenz der
    (3, 81, 2)-Codes), und wie viele seiner 15 Paare (Spaltenquadrupel) in einer Ebene vorkommen.
Braucht dreadnaut (nauty 2.8.8) und die Programme und Daten aus ../mds_q9_t7.

Aufruf: planar.py
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T7 = os.path.join(HERE, '..', 'mds_q9_t7')
sys.path.insert(0, T7)
os.chdir(T7)

from nets import net_species            # noqa: E402
from species import code_graph          # noqa: E402
from nautyutil import canon_hash, aut   # noqa: E402
from species4 import all_4mols          # noqa: E402

q = 9
quiet = lambda *a: None
planar_ls = {canon_hash(*code_graph(X, 3, q)) for _, X in net_species(q, 7, log=quiet)}
planar_pairs = {canon_hash(*code_graph(X, 4, q)) for _, X in net_species(q, 6, log=quiet)}
emb4 = {canon_hash(*code_graph(X, 6, q)) for _, X in net_species(q, 4, log=quiet)}
print(f"planare Quadrate (Spezies): {len(planar_ls)}; Paare aus Ebenen (Spezies): {len(planar_pairs)}; "
      f"einbettbare 4-MOLS: {len(emb4)}")
sp = all_4mols()
cache = {}
rows = []
for name, X in sp:
    n, adj, cells = code_graph(X, 6, q)
    grp = int(float(aut(n, adj, cells)[1]))
    ls = 0
    for S in itertools.combinations(range(6), 3):
        Y = tuple(sorted(tuple(w[i] for i in S) for w in X))
        if Y not in cache:
            cache[Y] = canon_hash(*code_graph(list(Y), 3, q)) in planar_ls
        ls += cache[Y]
    pr = sum(canon_hash(*code_graph([tuple(w[i] for i in S) for w in X], 4, q)) in planar_pairs
             for S in itertools.combinations(range(6), 4))
    e = canon_hash(n, adj, cells) in emb4
    rows.append((name, grp, ls, pr, e))
    print(f"{name:28s} |Aut| {grp:6d}  planare Quadrate {ls:2d}/20  Paare aus Ebenen {pr:2d}/15  einbettbar {'ja' if e else 'nein'}",
          flush=True)
print(f"Spezies: {len(rows)}; einbettbar {sum(r[4] for r in rows)}")
print(f"|Aut| gerade: {sum(r[1] % 2 == 0 for r in rows)}; durch 3 teilbar: {sum(r[1] % 3 == 0 for r in rows)}; kleinste Ordnung {min(r[1] for r in rows)}")
print(f"ohne planares Quadrat: {sum(r[2] == 0 for r in rows)}; kleinste Zahl planarer Quadrate {min(r[2] for r in rows)}")
print(f"ohne Paar aus einer Ebene: {sum(r[3] == 0 for r in rows)}; kleinste Zahl {min(r[3] for r in rows)}")
print("nicht einbettbare Spezies mit lauter planaren Quadraten:", sum(1 for r in rows if not r[4] and r[2] == 20))
