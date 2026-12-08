#!/usr/bin/env python3
"""Unabhaengige Pruefung im Wortmodell (eigener Code, keine Funktionen aus polychrom_sat.py).

Prueft fuer eine Faerbung chi der Woerter ueber L = {1..q-1}: fuer ALLE (alpha, beta, gamma) mit
|alpha|+|beta|+|gamma| <= k-2 (nicht nur minimale Familien) traegt {alpha x beta y gamma : x, y in L oder leer}
alle M Farben.

Modi:
  model q k M enc datei      SAT-Belegung (Kodierung A oder B) dekodieren und pruefen
  sumfiber q n l1,...,l_{q-1} k
                             chi(w) = Summe l_{w_i} mod n (Symbol 0 = leer hat Label 0)
  group datei k              Gruppenfaerbung aus JSON {"q","n","mult","S":[1-Indizes ohne Eins],"one","H":[...]}:
                             chi(w) = Rechtsnebenklasse H*g_{w_1}*...*g_{w_k}; prueft zusaetzlich direkt in der
                             Gruppe: H a S b S = G fuer alle a, b.
"""
import itertools
import json
import sys


def all_words(q, k):
    for j in range(k + 1):
        yield from itertools.product(range(1, q), repeat=j)


def check_word_model(q, k, M, chi):
    ins = [()] + [(a,) for a in range(1, q)]
    bad = 0
    ntrip = 0
    for tot in range(0, k - 1):
        for la in range(tot + 1):
            for lb in range(tot - la + 1):
                lc = tot - la - lb
                for al in itertools.product(range(1, q), repeat=la):
                    for be in itertools.product(range(1, q), repeat=lb):
                        for ga in itertools.product(range(1, q), repeat=lc):
                            ntrip += 1
                            cols = {chi(al + x + be + y + ga) for x in ins for y in ins}
                            if len(cols) != M:
                                bad += 1
    allc = {chi(w) for w in all_words(q, k)}
    return bad, ntrip, len(allc)


def main():
    a = sys.argv[1:]
    mode = a[0]
    if mode == "model":
        q, k, M = map(int, a[1:4])
        enc, path = a[4], a[5]
        lits = {int(x) for x in open(path).read().split() if int(x) > 0}
        words = list(all_words(q, k))
        col = {}
        for i, w in enumerate(words):
            if enc == "A":
                cs = [c for c in range(M) if i * M + c + 1 in lits]
                if len(cs) != 1:
                    print("FEHLER: Wort", w, "Farben", cs)
                    return
                col[w] = cs[0]
            else:
                col[w] = sum(1 for c in range(1, M) if i * (M - 1) + c in lits)
        bad, nt, nc = check_word_model(q, k, M, lambda w: col[w])
        print("Pruefung Wortmodell: %d Tripel, %d verletzt, %d Farben benutzt -> %s" % (nt, bad, nc, "OK" if bad == 0 and nc == M else "FEHLER"))
    elif mode == "sumfiber":
        q, n = int(a[1]), int(a[2])
        lab = [0] + [int(x) for x in a[3].split(",")]
        k = int(a[4])
        assert len(lab) == q
        chi = lambda w: sum(lab[x] for x in w) % n
        bad, nt, nc = check_word_model(q, k, n, chi)
        print("Summenfaser q=%d Z_%d L=%s k=%d: %d Tripel, %d verletzt -> %s" % (q, n, lab, k, nt, bad, "OK" if bad == 0 and nc == n else "FEHLER"))
    elif mode == "group":
        d = json.load(open(a[1]))
        k = int(a[2])
        n, mult, one = d["n"], d["mult"], d["one"]
        S = [one] + d["S"]
        q = len(S)
        H = d.get("H", [one])
        Hs = frozenset(H)
        # Gruppenaxiome der Tafel (Assoziativitaet, Eins, Inverse) und H Untergruppe
        assoc = all(mult[mult[x][y]][z] == mult[x][mult[y][z]] for x in range(n) for y in range(n) for z in range(n))
        unit = all(mult[one][x] == x == mult[x][one] for x in range(n))
        inv = all(any(mult[x][y] == one for y in range(n)) for x in range(n))
        sub = all(mult[x][y] in Hs for x in H for y in H)
        if not (assoc and unit and inv and sub):
            print("FEHLER: Tafel ist keine Gruppe oder H keine Untergruppe", assoc, unit, inv, sub)
            return
        # Nebenklassen-Index
        cos = {}
        for g in range(n):
            key = frozenset(mult[h][g] for h in H)
            cos.setdefault(key, len(cos))
        cosid = {g: cos[frozenset(mult[h][g] for h in H)] for g in range(n)}
        M = len(cos)
        # direkt in der Gruppe: H a S b S = G fuer alle a, b
        gbad = 0
        for x in range(n):
            for b in range(n):
                prod = {mult[mult[mult[mult[h][x]][s]][b]][t] for h in H for s in S for t in S}
                if len(prod) != n:
                    gbad += 1
        def chi(w):
            g = one
            for x in w:
                g = mult[g][S[x]]
            return cosid[g]
        bad, nt, nc = check_word_model(q, k, M, chi)
        ok = gbad == 0 and bad == 0 and nc == M
        print("Gruppe %s |G|=%d q=%d |H|=%d M=%d: Gruppenbedingung %d Paare (a,b) verletzt; Wortmodell k=%d: %d Tripel, %d verletzt -> %s"
              % (d.get("name", "?"), n, q, len(H), M, gbad, k, nt, bad, "OK" if ok else "FEHLER"))


if __name__ == "__main__":
    main()
