#!/usr/bin/env python3
"""Gegenlese Nachtrag 332, Satz KH: die zwei rein kombinatorischen Schritte
an Zufallsbeispielen (feste Seeds; Kontrolle, kein Beweis).

In AG(3,p) sei U eine Punktmenge, C eine beliebige Menge 'sicherer' Richtungen
in PG(2,p); ein Paar heisst sicher, wenn seine Richtung in C liegt; D = die
realisierten sicheren Richtungen.
(A) §1.1: fuer jedes sichere Paar (a,b), z = [b-a], ist die Abbildung
    c -> ([c-a],[c-b]) auf den gemeinsamen sicheren Partnern ausserhalb der
    Geraden ab injektiv, ihre Bilder sind geordnete Paare verschiedener Punkte
    aus D auf einer Geraden durch z, beide != z; also #c <= rho_D(z).
(B) §1.2: liegen die Richtungen zweier sicherer Partner b, c von a in
    verschiedenen Komponenten des Dreier-Hypergraphen von C (bzw. von D),
    so ist (b,c) nicht sicher.
"""
import random
from itertools import combinations
from collections import defaultdict


def nrm(v, p):
    v = [x % p for x in v]
    for a in v:
        if a:
            ia = pow(a, -1, p)
            return tuple(x * ia % p for x in v)
    return None


def join(a, b, p):
    return nrm((a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]), p)


def rho(D, p):
    L = defaultdict(set)
    for a, b in combinations(D, 2):
        l = join(a, b, p)
        L[l] |= {a, b}
    r = dict.fromkeys(D, 0)
    for Q in L.values():
        s = len(Q)
        for z in Q:
            r[z] += (s - 1) * (s - 2)
    return r, L


def comp_of(D, p):
    _, L = rho(D, p)
    par = {z: z for z in D}

    def fd(z):
        while par[z] != z:
            par[z] = par[par[z]]
            z = par[z]
        return z
    for Q in L.values():
        if len(Q) >= 3:
            Q = sorted(Q)
            for z in Q[1:]:
                par[fd(z)] = fd(Q[0])
    return {z: fd(z) for z in D}


def diff(a, b, p):
    return nrm(tuple(x - y for x, y in zip(a, b)), p)


def run(p, nU, dens, seed, blocks=0):
    rnd = random.Random(seed)
    pts = [(x, y, z) for x in range(p) for y in range(p) for z in range(p)]
    dirs = sorted({diff(a, b, p) for a, b in combinations(pts[:p * p * 2], 2)} - {None})
    if blocks:
        # C = Vereinigung kollinearer Bloecke (mehrere Komponenten), U sternfoermig
        # um einen Punkt a0, damit Kreuzpaare tatsaechlich vorkommen.
        C = set()
        nb = 0
        tries = 0
        while nb < blocks and tries < 400:
            tries += 1
            l = rnd.choice(dirs)
            on_l = [d for d in dirs if sum(x * y for x, y in zip(l, d)) % p == 0]
            new = C | set(rnd.sample(on_l, rnd.randint(3, 4)))
            # nur Bloecke annehmen, die keine neue Dreierkopplung erzeugen
            if len(new) > len(C) and len(set(comp_of(new, p).values())) == nb + 1:
                C = new
                nb += 1
        # dazu isolierte Punkte (eigene Komponenten), solange keine Kopplung entsteht
        for d in rnd.sample(dirs, int(dens * len(dirs))):
            if d not in C and all(len({join(d, x, p), join(d, y, p)}) == 2 or join(x, y, p) is None
                                  for x, y in combinations(sorted(C), 2)):
                C.add(d)
        a0 = rnd.choice(pts)
        U = {a0}
        for z in sorted(C):
            for t in rnd.sample(range(1, p), 2):
                U.add(tuple((a0[i] + t * z[i]) % p for i in range(3)))
        U = sorted(U | set(rnd.sample(pts, nU)))
    else:
        U = rnd.sample(pts, nU)
        C = {d for d in dirs if rnd.random() < dens}
    safe = {}
    for a, b in combinations(U, 2):
        d = diff(a, b, p)
        safe[a, b] = safe[b, a] = d in C
    D = {diff(a, b, p) for a, b in combinations(U, 2) if safe[a, b]}
    r, _ = rho(D, p)
    na = 0
    tight = 0
    for a, b in combinations(U, 2):
        if not safe[a, b]:
            continue
        z = diff(b, a, p)
        imgs = []
        for c in U:
            if c in (a, b) or diff(c, a, p) == z:
                continue
            if safe[a, c] and safe[b, c]:
                z1, z2 = diff(c, a, p), diff(c, b, p)
                assert z1 != z2 and z not in (z1, z2) and z1 in D and z2 in D
                assert join(z, z1, p) == join(z, z2, p)
                imgs.append((z1, z2))
        assert len(set(imgs)) == len(imgs) and len(imgs) <= r[z]
        tight += len(imgs) == r[z]
        na += 1
    nbx = 0
    for base in (C, D):
        cp = comp_of(base, p)
        for a in U:
            P = [b for b in U if b != a and safe[a, b]]
            for b, c in combinations(P, 2):
                zb, zc = diff(b, a, p), diff(c, a, p)
                if cp[zb] != cp[zc]:
                    assert not safe[b, c]
                    nbx += 1
    return na, tight, nbx, len(C), len(D)


def main():
    tot = [0, 0, 0]
    for p, nU, dens in ((5, 18, 0.5), (5, 25, 0.3), (7, 20, 0.4), (7, 30, 0.2), (11, 25, 0.15)):
        for seed in range(6):
            na, tight, nb, nc, nd = run(p, nU, dens, 1000 * p + seed)
            tot[0] += na
            tot[1] += tight
            tot[2] += nb
    for p, nb_, dens in ((7, 2, 0.05), (11, 3, 0.05), (13, 3, 0.03), (17, 3, 0.02)):
        for seed in range(6):
            na, tight, nb, nc, nd = run(p, 3, dens, 7000 * p + seed, blocks=nb_)
            tot[0] += na
            tot[1] += tight
            tot[2] += nb
    print("(A) sichere Paare geprueft:", tot[0], "davon mit Gleichheit #c = rho_D(z):", tot[1])
    print("(B) Kreuzpaare verschiedener Komponenten geprueft (alle Konflikte):", tot[2])


if __name__ == "__main__":
    main()
