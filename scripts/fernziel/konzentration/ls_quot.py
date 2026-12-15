#!/usr/bin/env python3
"""Lokale Suche fuer Quotientenmodelle (wie quot.py, aber ohne Optimalitaetsbeweis).

Fester Umfang |C| = q^{c-1} + m; minimiert die Zahl ungetroffener Geraden mit
Richtung in D(P).  Zug: ungetroffene Gerade zufaellig, darauf den Punkt mit
groesstem Gewinn hinzunehmen, dann unter allen Punkten von C (bei |C| > 800: 200
Zufallskandidaten) den mit kleinstem Verlust (nicht tabu) entfernen, mit
Wahrscheinlichkeit 0,05 einen Zufallspunkt.  Startet bei m0 und senkt m nach
jedem Erfolg um 1 (Erfolg = 0 ungetroffen; dann wird ein Punkt mit kleinstem
Verlust entfernt).
Aufruf: ls_quot.py q c P m0 zuege_je_m saat
Ausgabe wie quot.py ('q=..', 'P ..', '|C|=..', 'C ..') fuer das kleinste m mit Erfolg.
"""
import sys, random
from quot import Koerper, waehle_P, richtungen, geraden, punkte


def main():
    q, c, art, m0, zuege, saat = (int(sys.argv[1]), int(sys.argv[2]), sys.argv[3],
                                  int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]))
    rnd = random.Random(saat)
    K = Koerper(q)
    P = waehle_P(K, c, art)
    R = richtungen(K, P)
    pts = punkte(K, c)
    idx = {p: k for k, p in enumerate(pts)}
    G = []
    for d in R:
        for g in geraden(K, c, d):
            G.append([idx[p] for p in g])
    durch = [[] for _ in pts]
    for li, g in enumerate(G):
        for p in g:
            durch[p].append(li)
    N = len(pts)
    inC = [False] * N
    cnt = [0] * len(G)
    # Start: zufaellige Menge der Groesse q^{c-1}+m0
    for p in rnd.sample(range(N), q ** (c - 1) + m0):
        inC[p] = True
        for li in durch[p]:
            cnt[li] += 1
    offen = set(li for li in range(len(G)) if cnt[li] == 0)
    Cl = [p for p in range(N) if inC[p]]
    pos = {p: k for k, p in enumerate(Cl)}

    def add(p):
        inC[p] = True
        pos[p] = len(Cl); Cl.append(p)
        for li in durch[p]:
            cnt[li] += 1
            if cnt[li] == 1:
                offen.discard(li)

    def rem(p):
        inC[p] = False
        k = pos.pop(p); last = Cl.pop()
        if last != p:
            Cl[k] = last; pos[last] = k
        for li in durch[p]:
            cnt[li] -= 1
            if cnt[li] == 0:
                offen.add(li)

    def verlust(p):
        return sum(1 for li in durch[p] if cnt[li] == 1)

    bestes = None
    m = m0
    tabu = {}
    schritt = 0
    while True:
        erfolg = False
        for _ in range(zuege):
            if not offen:
                erfolg = True
                break
            schritt += 1
            li = rnd.choice(tuple(offen)) if len(offen) < 64 else rnd.sample(sorted(offen), 1)[0]
            kand = G[li]
            bestg, wahl = -1, []
            for p in kand:
                g = sum(1 for lj in durch[p] if cnt[lj] == 0)
                if g > bestg:
                    bestg, wahl = g, [p]
                elif g == bestg:
                    wahl.append(p)
            p_neu = rnd.choice(wahl)
            add(p_neu)
            tabu[p_neu] = schritt + 7
            bestv, wahl = None, []
            if rnd.random() < 0.05:
                kandC = [rnd.choice(Cl)]
            else:
                kandC = Cl if len(Cl) <= 800 else rnd.sample(Cl, 200)
            for p in kandC:
                if p == p_neu or tabu.get(p, 0) > schritt:
                    continue
                v = verlust(p)
                if bestv is None or v < bestv:
                    bestv, wahl = v, [p]
                elif v == bestv:
                    wahl.append(p)
            if not wahl:
                wahl = [q_ for q_ in Cl if q_ != p_neu]
            p_alt = rnd.choice(wahl)
            rem(p_alt)
            tabu[p_alt] = schritt + 3
        if not offen:
            erfolg = True
        if not erfolg:
            break
        bestes = (m, [pts[p] for p in sorted(Cl)])
        print(f'# m={m} erreicht nach {schritt} Zuegen', flush=True)
        # einen Punkt mit kleinstem Verlust entfernen
        p = min(Cl, key=verlust)
        rem(p)
        m -= 1
    print(f'q={q} c={c} P={art} Richtungen={len(R)} status=LOKALE_SUCHE saat={saat}')
    print('P', P)
    if bestes is None:
        print('kein Erfolg bei m0')
        return
    mm, C = bestes
    print(f'|C|={len(C)} m={mm} sigma={mm * q ** (3 - c) if c <= 3 else mm / q ** (c - 3):.3f}')
    print('C', C)


if __name__ == '__main__':
    main()
