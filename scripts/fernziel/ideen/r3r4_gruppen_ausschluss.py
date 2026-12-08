#!/usr/bin/env python3
"""Gegenlese zweier Ausschlusskriterien fuer Gruppenfaerbungen (ChatGPT, 08.12.2026); Pruefer: Claude. Exakt, Standardbibliothek.

  1  Ungerade Ordnung: {b : b^-1 in S b S} = {sqrt(s^-1 t) t^-1 : s, t in S}, symmetrisch in (s, t), also hoechstens q(q+1)/2 Elemente.
     Geprueft in F_21 = Z_7 x| Z_3 und Z_3^3 x| ... (hier: F_21, F_39, F_55) fuer zufaellige S.
  2  Baustein fuer AGL(1,s): Eine Menge B in AG(2,s), die jede nichtvertikale Gerade trifft und auf genau d vertikalen Geraden liegt,
     hat mindestens s + d - 1 Punkte? Kleinste Groesse erschoepfend fuer s = 3, 4, 5.
"""
import importlib.util
import itertools
import os
import random

_spec = importlib.util.spec_from_file_location("ab", os.path.join(os.path.dirname(os.path.abspath(__file__)), "r3r4_abnahme_1208.py"))
AB = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(AB)


def frobenius(p, m):
    """Z_p x| <g>, g von Ordnung m in Z_p^*: Elemente (a, c), a in <g>; (a1,c1)(a2,c2) = (a1 a2, a1 c2 + c1)."""
    g = next(x for x in range(2, p) if pow(x, m, p) == 1 and all(pow(x, d, p) != 1 for d in range(1, m)))
    A = [pow(g, i, p) for i in range(m)]
    els = [(a, c) for a in A for c in range(p)]
    mul = lambda x, y: (x[0] * y[0] % p, (x[0] * y[1] + x[1]) % p)
    return els, mul


def part1():
    print("## 1  Ungerade Ordnung: Zahl der b mit b^-1 in S b S gegen q(q+1)/2")
    print("# Gruppe |G| q | Versuche | groesste Zahl getroffener b | q(q+1)/2 | Formel sqrt(s^-1 t) t^-1 stimmt | Verletzungen")
    rng = random.Random(8128)
    for p, m in [(7, 3), (13, 3), (11, 5)]:
        els, mul = frobenius(p, m)
        N = len(els)
        one = (1, 0)
        inv = {x: next(y for y in els if mul(x, y) == one) for x in els}
        sqrt = {mul(y, y): y for y in els}
        assert len(sqrt) == N
        for q in (3, 4, 5, 6, 7):
            worst, okform, viol = 0, True, 0
            for _ in range(300):
                S = [one] + rng.sample([x for x in els if x != one], q - 1)
                hit = {b for b in els if inv[b] in {mul(mul(s, b), t) for s in S for t in S}}
                form = {mul(sqrt[mul(inv[s], t)], inv[t]) for s in S for t in S}
                okform &= hit == form
                worst = max(worst, len(hit))
                viol += len(hit) > q * (q + 1) // 2
            print("Z_%d x| Z_%d" % (p, m), N, q, "|", 300, "|", worst, "|", q * (q + 1) // 2, "|", "ja" if okform else "NEIN", "|", viol)


def part2():
    print("\n## 2  AG(2,s): kleinste Menge auf genau d vertikalen Geraden, die jede nichtvertikale Gerade trifft")
    print("# s | d: kleinste Groesse (s + d - 1) ...")
    for s in (3, 4, 5):
        K = AB.GF(s)
        pts = [(x, y) for x in range(s) for y in range(s)]
        # Gerade y = m x + c  <->  Bitmaske der Punkte
        masks = []
        for m in range(s):
            for c in range(s):
                masks.append(sum(1 << i for i, (x, y) in enumerate(pts) if K.add[K.mul[m][x]][c] == y))
        # je Punkt: Maske der Geraden durch ihn
        through = [sum(1 << j for j, mk in enumerate(masks) if mk >> i & 1) for i in range(len(pts))]
        full = (1 << len(masks)) - 1
        best = {}
        for size in range(s, 2 * s):
            for comb in itertools.combinations(range(len(pts)), size):
                cov = 0
                for i in comb:
                    cov |= through[i]
                if cov == full:
                    d = len({pts[i][0] for i in comb})
                    best.setdefault(d, size)
            if len(best) == s:
                break
        print(s, "|", " ".join("d=%d: %s (%d)" % (d, best.get(d, "> %d" % (2 * s - 1)), s + d - 1) for d in range(1, s + 1)))


if __name__ == "__main__":
    print("# r3r4_gruppen_ausschluss: Gegenlese der Ausschlusskriterien fuer Gruppenfaerbungen")
    part1()
    part2()
