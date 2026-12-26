#!/usr/bin/env python3
"""SAT-Kodierung des Dreierstern-Modells V(p) (siehe Dokument §3).

Fixiere drei Koordinaten U = {a,b,i} eines hypothetischen (p+2, p^(p-2), 5)_p-
Codes mit 0 im Code.  Die Gewicht-5-Woerter mit Traeger U u {j,k} sind durch
die Kanten jk des K_{p-1} auf den uebrigen p-1 Koordinaten indiziert.  Jedes
Wort gibt einen Punkt (s,t,c) des Wuerfels [p-1]^3 (Symbole an a,b,i).

Bedingungen:
  (T) jede Kante traegt p-1 Punkte, die sich in allen drei Koordinaten
      unterscheiden (Transversale);
  (D) alle Punkte verschieden (Traeger mit Schnitt U);
  (A) Punkte benachbarter Kanten liegen nie auf einer gemeinsamen Achsengerade
      (Traeger mit Schnitt U u {j}: hoechstens eine Uebereinstimmung);
  (G) jede Achsengerade traegt (p-3)/2 oder (p-1)/2 Punkte (Gradbedingung fuer
      jedes der drei Paare in U; Obergrenze folgt aus (A)).
Option 'sym': Kante {0,1} traegt die Diagonale (Umbenennung von b- und i-Symbolen).
  (H) optional 'hole': kein Lochdreieck (Dokument §4).
Aufruf: enc_vertex.py p [sym,hole] > cnf
"""
import itertools, sys

p = int(sys.argv[1])
opts = set(sys.argv[2].split(',')) if len(sys.argv) > 2 else set()
sym = 'sym' in opts
q = p - 1
V = range(p - 1)
E = list(itertools.combinations(V, 2))
lo = (p - 3) // 2

nv = 0
cl = []


def new():
    global nv
    nv += 1
    return nv


def amo(lits):
    n = len(lits)
    if n <= 1:
        return
    if n <= 6:
        for x, y in itertools.combinations(lits, 2):
            cl.append([-x, -y])
        return
    s = [new() for _ in range(n - 1)]
    cl.append([-lits[0], s[0]])
    for k in range(1, n - 1):
        cl.append([-lits[k], s[k]])
        cl.append([-s[k - 1], s[k]])
        cl.append([-lits[k], -s[k - 1]])
    cl.append([-lits[n - 1], -s[n - 2]])


def exactly_one(lits):
    cl.append(list(lits))
    amo(lits)


def atleast(lits, k):
    n = len(lits)
    prev = [None] * (k + 1)
    for i in range(1, n + 1):
        cur = [None] * (k + 1)
        x = lits[i - 1]
        for j in range(1, min(i, k) + 1):
            v = new()
            cur[j] = v
            a = prev[j]
            b = prev[j - 1] if j >= 2 else None
            if a is None:
                cl.append([-v, x])
                if j >= 2:
                    cl.append([-v, b])
            else:
                cl.append([-v, a, x])
                if j >= 2:
                    cl.append([-v, a, b])
        prev = cur
    cl.append([prev[k]])


X = {(e, s, t, c): new() for e in range(len(E)) for s in range(q) for t in range(q) for c in range(q)}
R = range(q)
for e in range(len(E)):
    for u in R:
        exactly_one([X[(e, u, t, c)] for t in R for c in R])
        exactly_one([X[(e, s, u, c)] for s in R for c in R])
        exactly_one([X[(e, s, t, u)] for s in R for t in R])
# (D) und Belegung je Punkt
occ = {}
for s in R:
    for t in R:
        for c in R:
            lits = [X[(e, s, t, c)] for e in range(len(E))]
            amo(lits)
            o = new()
            cl.append([-o] + lits)
            occ[(s, t, c)] = o
# Geraden
lines = []
for u in R:
    for w in R:
        lines.append([(u, w, z) for z in R])
        lines.append([(u, z, w) for z in R])
        lines.append([(z, u, w) for z in R])
for L in lines:
    for j in V:
        amo([X[(e, ) + pt] for e, ed in enumerate(E) if j in ed for pt in L])
    if lo > 0:
        atleast([occ[pt] for pt in L], lo)
if 'hole' in opts:
    # (H) Lochbedingung: fuer jede Ecke w ist P_w (Punkte der Kanten an w) eine
    # partielle lateinische Teilmenge mit genau einem Loch je Achsengerade-Klasse;
    # kein Lochdreieck: es gibt kein (s,t,c), dessen drei Achsengeraden durch
    # (s,t,*), (s,*,c), (*,t,c) alle P_w verfehlen.
    for w in V:
        Ew = [e for e, ed in enumerate(E) if w in ed]
        cov = {}
        for u in R:
            for v in R:
                for kind in ('st', 'sc', 'tc'):
                    o = new()
                    if kind == 'st':
                        pts = [(u, v, z) for z in R]
                    elif kind == 'sc':
                        pts = [(u, z, v) for z in R]
                    else:
                        pts = [(z, u, v) for z in R]
                    cl.append([-o] + [X[(e, ) + pt] for e in Ew for pt in pts])
                    cov[(kind, u, v)] = o
        for s in R:
            for t in R:
                for c in R:
                    cl.append([cov[('st', s, t)], cov[('sc', s, c)], cov[('tc', t, c)]])
if sym:
    for s in R:
        cl.append([X[(0, s, s, s)]])
print(f"p cnf {nv} {len(cl)}")
print('\n'.join(' '.join(map(str, c)) + ' 0' for c in cl))
