#!/usr/bin/env python3
"""Unabhaengiger Gegenpruefer fuer arcs.c (nur Standardbibliothek).

Zaehlt fuer einzelne Lagen (V, a, b) und Tripel tau alle Boegen der Form durch
{V} u tau mit einem eigenen Verfahren (Punktmasken der ganzen Ebene statt
Schnitttabellen, eigene Dualisierung, eigene Geradenbestimmung) und vergleicht die
Bogenmengen mit der Ausgabe von arcs.c fuer dieselben tau.

Aufruf: check_arcs.py ARBEITSVERZEICHNIS (mit arcs und den Ebenendateien aus run.py
oder ohne: die Ebenen werden hier neu geschrieben).
"""
import os
import random
import subprocess
import sys

import planes as P

WORK = sys.argv[1]
FAILS = []


def out(*a):
    print(*a, flush=True)


class Geom:
    def __init__(self, lines, dual):
        n = len(lines)
        if dual:
            t = [[] for _ in range(n)]
            for li, L in enumerate(lines):
                for p in L:
                    t[p].append(li)
            lines = t
        self.n, self.lines = n, lines
        self.mask = [sum(1 << p for p in L) for L in lines]
        self.on = [[] for _ in range(n)]
        for li, L in enumerate(lines):
            for p in L:
                self.on[p].append(li)
        self.onset = [set(x) for x in self.on]

    def join(self, p, r):
        (L,) = self.onset[p] & self.onset[r]
        return L


def enum_python(G, V, a, b, tau):
    gens = [L for L in G.on[V] if L not in (a, b)]
    vbit = 1 << V
    vis = {g: G.mask[g] & ~vbit for g in gens}
    used = {g for g in gens for p in tau if (vis[g] >> p) & 1}
    if len(used) != 3:
        return None
    blocked = 0
    for i in range(3):
        for j in range(i + 1, 3):
            blocked |= G.mask[G.join(tau[i], tau[j])]
    if (G.mask[G.join(tau[0], tau[1])] >> tau[2]) & 1:
        return None                               # tau kollinear
    free = [g for g in gens if g not in used]
    found = []
    stats = [0]

    def rec(chosen, blocked, free):
        stats[0] += 1
        if not free:
            found.append(tuple(sorted(chosen)))
            return
        best, bm, bc = None, 0, 99
        for g in free:
            m = vis[g] & ~blocked
            c = m.bit_count()
            if c < bc:
                best, bm, bc = g, m, c
                if c == 0:
                    return
        rest = [g for g in free if g != best]
        m = bm
        while m:
            low = m & -m
            p = low.bit_length() - 1
            m ^= low
            nb = blocked
            for c in chosen:
                nb |= G.mask[G.join(p, c)]
            rec(chosen + [p], nb, rest)
    rec(list(tau), blocked, free)
    return sorted(found), stats[0]


def enum_c(fn, V, a, b, tau):
    res = subprocess.run([os.path.join(WORK, "arcs"), fn, str(V), str(a), str(b)],
                         input="3 %d %d %d\n" % tuple(tau), capture_output=True, text=True, check=True).stdout
    arcs = []
    for line in res.split("\n"):
        w = line.split()
        if w and w[0] == "A":
            arcs.append(tuple(sorted(int(x) for x in w[2:])))
    return sorted(arcs)


def write(G, name):
    fn = os.path.join(WORK, "chk_" + name + ".txt")
    with open(fn, "w") as f:
        f.write("%d %d\n" % (G.n, len(G.lines[0])))
        for L in G.lines:
            f.write(" ".join(map(str, sorted(L))) + "\n")
    return fn


def compare(label, G, fn, V, a, b, tau, need=None):
    py = enum_python(G, V, a, b, tau)
    if py is None:
        FAILS.append(label)
        out("FEHLER: tau ungueltig", label)
        return
    arcs_py, nodes = py
    arcs_c = enum_c(fn, V, a, b, tau)
    ok = arcs_py == arcs_c
    if need is not None:
        ok &= need in arcs_py
    out("%s: V=%d a=%d b=%d tau=%s: Python %d Boegen (%d Knoten), arcs.c %d Boegen, gleich: %s%s" % (
        label, V, a, b, tau, len(arcs_py), nodes, len(arcs_c), "ja" if arcs_py == arcs_c else "NEIN",
        "" if need is None else ", Ovalbogen enthalten: %s" % ("ja" if need in arcs_py else "NEIN")))
    if not ok:
        FAILS.append(label)


def random_tau(G, V, a, b, rnd):
    gens = [L for L in G.on[V] if L not in (a, b)]
    while True:
        gs = rnd.sample(gens, 3)
        ps = [rnd.choice([p for p in G.lines[g] if p != V]) for g in gs]
        L = G.join(ps[0], ps[1])
        if ps[2] not in G.lines[L]:
            return ps


def conic_oval(G, comps, rnd):
    """Ein Oval der Hall-Ebene aus einem Kegelschnitt von AG(2,25), eigene Suche."""
    F = P.f25()
    while True:
        co = [rnd.randrange(25) for _ in range(6)]
        a, b, c, d, e, f = co
        if c == 0:
            continue
        pts = [x + 25 * y for x in range(25) for y in range(25)
               if F.add[F.add[F.add[F.mul[a][F.mul[x][x]]][F.mul[b][F.mul[x][y]]]][F.add[F.mul[c][F.mul[y][y]]][F.mul[d][x]]]][F.add[F.mul[e][y]][f]] == 0]
        sl = [m for m in range(25) if F.add[F.add[a][F.mul[b][m]]][F.mul[c][F.mul[m][m]]] == 0]
        if len(pts) + len(sl) != 26 or any(m < 5 for m in sl):
            continue
        S = pts + [625 + comps.index(frozenset(x + 25 * F.mul[m][x] for x in range(25))) for m in sl]
        lines = set()
        ok = True
        for i in range(26):
            for j in range(i + 1, 26):
                L = G.join(S[i], S[j])
                if L in lines:
                    ok = False
                lines.add(L)
        if ok:
            return S


def main():
    rnd = random.Random(4711)
    comps = P.spread("hall")
    _, hl = P.translation_plane(comps)
    H = Geom(hl, False)
    Hd = Geom(hl, True)
    fH, fHd = write(H, "H25"), write(Hd, "H25dual")
    # 1. Hall: Lage aus einem Oval, tau auf dem Oval
    O = conic_oval(H, comps, rnd)
    out("Oval aus Kegelschnitt in H25: %d Punkte, Fernpunkte %s" % (len(O), [p for p in O if p >= 625]))
    for V, R in ((O[0], O[5]), (O[0], O[-1]), (O[-1], O[3]), (O[-2], O[-1])):
        tang = [L for L in H.on[V] if len(set(H.lines[L]) & set(O)) == 1]
        a, b = sorted((tang[0], H.join(V, R)))
        arc = tuple(sorted(p for p in O if p not in (V, R)))
        tau = rnd.sample(list(arc), 3)
        compare("H25 Ovallage, tau auf dem Oval", H, fH, V, a, b, tau, need=arc)
    compare("H25 Ovallage, tau zufaellig", H, fH, V, a, b, random_tau(H, V, a, b, rnd))
    # 2. dual Hall, Translationslage V = Ferngerade
    compare("H25dual V=Ferngerade, tau zufaellig", Hd, fHd, 650, 625, 626, random_tau(Hd, 650, 625, 626, rnd))
    compare("H25dual V=Ferngerade, tau zufaellig", Hd, fHd, 650, 631, 632, random_tau(Hd, 650, 631, 632, rnd))
    # 3. PG(2,25): genau zwei Boegen
    _, pl, _ = P.pg2(25)
    G = Geom(pl, False)
    fG = write(G, "pg25")
    V = 7
    a, b = sorted(rnd.sample(G.on[V], 2))
    compare("PG(2,25) homogen, tau zufaellig", G, fG, V, a, b, random_tau(G, V, a, b, rnd))
    out("Fehler: %d" % len(FAILS))
    out("OK" if not FAILS else "NICHT OK")


if __name__ == "__main__":
    main()
