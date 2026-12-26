#!/usr/bin/env python3
"""Erzeugt die Symmetriefaelle (Dokument §6) als JSON-Zeilen fuer SYMSPEC.

Ordnung 5, ein Fixpunkt: pi = R (x -> x+2 mod 10, 10 fest), Zykeltypen von
alpha, beta, kappa_10 je 0, 1 oder 2 Fuenferzyklen.
Ordnung 2, ein Fixpunkt: pi = (0 1)(2 3)(4 5)(6 7)(8 9), alpha = beta = dieselbe
fixpunktfreie Involution der Symbole, kappa_10 mit 0..5 Transpositionen.
Ordnung 2 mit f = 3,5,7,9 und Ordnung 5 mit f = 6: Optionen 2f und 5f.
Auf bewegten Koordinaten ist kappa = id (Normierung, Holonomie trivial).
"""
import json, sys


def cyc5(k):  # k Fuenferzyklen auf 0..9
    p = list(range(10))
    for c in range(k):
        for j in range(5):
            p[5 * c + j] = 5 * c + (j + 1) % 5
    return p


def inv(k):  # k Transpositionen (0 1)(2 3)...
    p = list(range(10))
    for c in range(k):
        p[2 * c], p[2 * c + 1] = 2 * c + 1, 2 * c
    return p


which = sys.argv[1]
if which == '5':
    pi = [(x + 2) % 10 if x < 10 else 10 for x in range(11)]
    for a in range(3):
        for b in range(a, 3):  # a <-> b Tausch: alpha, beta symmetrisch
            for k in range(3):
                kap = {i: (cyc5(k) if i == 10 else list(range(10))) for i in range(11)}
                print(json.dumps({'name': f'Z5_a{a}_b{b}_k{k}', 'pi': pi, 'alpha': cyc5(a), 'beta': cyc5(b), 'kappa': kap}))
elif which == '2':
    pi = [x ^ 1 if x < 10 else 10 for x in range(11)]
    for k in range(6):
        kap = {i: (inv(k) if i == 10 else list(range(10))) for i in range(11)}
        print(json.dumps({'name': f'Z2_k{k}', 'pi': pi, 'alpha': inv(5), 'beta': inv(5), 'kappa': kap}))
elif which == '2f':
    # Involution mit f = 3, 5, 7, 9 Fixpunkten (Punkte 11-f .. 10 fest);
    # an festen Koordinaten kappa fixpunktfrei (Dokument §6, Lemma 6.1)
    for f in (3, 5, 7, 9):
        pi = [x ^ 1 if x < 11 - f else x for x in range(11)]
        kap = {i: (inv(5) if i >= 11 - f else list(range(10))) for i in range(11)}
        print(json.dumps({'name': f'Z2_f{f}', 'pi': pi, 'alpha': inv(5), 'beta': inv(5), 'kappa': kap}))
elif which == '5f':
    # Fuenferzyklus auf 0..4, Punkte 5..10 fest; alpha, beta, kappa fest: zwei Fuenferzyklen
    pi = [(x + 1) % 5 if x < 5 else x for x in range(11)]
    kap = {i: (cyc5(2) if i >= 5 else list(range(10))) for i in range(11)}
    print(json.dumps({'name': 'Z5_f6', 'pi': pi, 'alpha': cyc5(2), 'beta': cyc5(2), 'kappa': kap}))
