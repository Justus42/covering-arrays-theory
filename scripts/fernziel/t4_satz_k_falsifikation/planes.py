"""Laguerre-Ebenen als Tabellen: Zeile = Kreis, Spalte = Erzeuger, Eintrag = Symbol.

ovoidal(q, f): Kreise z(s) = a f(s) + b s + c (s in GF(q)), z(oo) = a.
  f(s) = s^2 gibt die miquelsche Ebene L(q). Fuer gerades q und ein o-Polynom f,
  das keinen Kegelschnitt beschreibt, ist die Ebene ovoidal und nicht miquelsch.
  Das ist zugleich die elation Laguerre-Ebene L(O) zum dualen Oval O
  (Spalten des [q+1,3]-Codes = Punkte des Ovals {(1,s,f(s))} u {(0,0,1)}).
"""
import numpy as np
from gf import GF


def ovoidal(q, f=None):
    F = GF(q)
    if f is None:
        f = [F.mul[s][s] for s in range(q)]
    rows = []
    for a in range(q):
        for b in range(q):
            for c in range(q):
                row = [F.add[F.add[F.mul[a][f[s]]][F.mul[b][s]]][c] for s in range(q)]
                row.append(a)
                rows.append(row)
    return np.array(rows, dtype=np.int64)


def opoly(q, e):
    F = GF(q)
    return [F.pow(s, e) for s in range(q)]


def write_table(T, path):
    q = T.shape[1] - 1
    with open(path, "w") as fh:
        fh.write(f"{q} {T.shape[0]}\n")
        for r in T:
            fh.write(" ".join(map(str, r)) + "\n")
