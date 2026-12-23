#!/usr/bin/env python3
"""Satz P: Ebenen gerader planarer Funktionen tragen eine Schicht (STAERKE5-SCHICHT).

Aufruf: planar.py [voll]

f sei planar auf GF(q), q ungerade (x -> f(x+d) - f(x) bijektiv fuer d != 0), und gerade.  Die
Ebene Pi(f) hat die Geraden y = f(x-a) + b (Fernpunkt (a)), x = c (Fernpunkt (unendlich)) und die
Ferngerade.  Geprueft wird je Funktion:
  1. f planar, gerade; Dembowski-Ostrom (f(x+y) - f(x) - f(y) biadditiv) ja/nein.
  2. Satz P: K = Graph von -f trifft jede Gerade y = f(x-a) + b in hoechstens zwei Punkten, und
     -f(x) = -f(x-a) + b hat fuer a != 0 genau eine Loesung.  Mit der Gruppe (x, y) -> (x+u, y+v)
     ist dann {-f(x-a) + b} eine Schicht jeder Lage ((unendlich), {Ferngerade, [x = c]}).
Mit Argument "voll" zusaetzlich fuer x^14 ueber GF(81) (Coulter-Matthews) an der Geradenliste:
  3. Ebenenaxiome vollstaendig.
  4. Die 6561 Woerter -f(x-a) + b (x != 0) direkt: Bogen der Form, jedes Punktpaar genau einmal.
  5. Alle Elationen mit Zentrum (unendlich) aus der Geradenliste (zentral.py): |E_V|.
Eigenes Programm; die Gegenlese hat dieselbe Ebene unabhaengig in C gerechnet (gegenlese/gl_planar.c).
"""
import os
import sys
from collections import Counter

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', 'staerke5_ohne_e'))
import halbkoerper   # noqa: E402


def funktion(p, h, e):
    F = halbkoerper.GF(p, h)
    q = F.q
    add = F.addtab()
    neg = F.neg
    f = [F.pw(x, e) for x in range(q)]
    return q, add, neg, f


def pruefe(name, q, add, neg, f):
    R = range(q)
    sub = [[add[a][neg[b]] for b in R] for a in R]
    planar = all(len({sub[f[add[x][d]]][f[x]] for x in R}) == q for d in range(1, q))
    gerade = all(f[neg[x]] == f[x] for x in R)
    B = [[sub[sub[f[add[x][y]]][f[x]]][f[y]] for y in R] for x in R]
    do = all(B[add[x][y]][z] == add[B[x][z]][B[y][z]] for x in R for y in (1, 3, 9, 27)[:4] if y < q for z in R)
    mx2 = 0
    for a in R:                                   # -f(x) = f(x-a) + b  <=>  -f(x) - f(x-a) = b
        c = Counter(sub[neg[f[x]]][f[sub[x][a]]] for x in R)
        mx2 = max(mx2, max(c.values()))
    eins = all(max(Counter(sub[f[sub[x][a]]][f[x]] for x in R).values()) == 1 for a in range(1, q))
    ok = planar and gerade and mx2 == 2 and eins
    print('%-22s q=%4d planar %s, gerade %s, Dembowski-Ostrom %s | Graph von -f gegen Geraden: hoechstens %d Treffer | '
          'Translate von -f paarweise genau ein Treffer: %s | Schicht: %s' %
          (name, q, planar, gerade, do, mx2, eins, 'ja' if ok else 'NEIN'))
    return 0 if ok else 1


def voll(q, add, neg, f):
    import ebenen
    import zentral
    R = range(q)
    sub = [[add[a][neg[b]] for b in R] for a in R]
    geraden = []
    for a in R:
        for b in R:
            geraden.append(sorted([x + q * add[f[sub[x][a]]][b] for x in R] + [q * q + a]))
    for c in R:
        geraden.append(sorted([c + q * y for y in R] + [q * q + q]))
    geraden.append([q * q + a for a in range(q + 1)])
    ebenen.axiome(geraden, q)
    E = zentral.Ebene(geraden)
    V = q * q + q
    n = E.n
    fehler = 0
    # Schicht direkt: Woerter -f(x-a)+b auf x != 0
    gesehen = bytearray(n * n)
    paare = 0
    for a in R:
        for b in R:
            w = [x + q * add[neg[f[sub[x][a]]]][b] for x in range(1, q)]
            ls = set()
            for i in range(q - 1):
                row = E.lin[w[i]]
                wi = w[i] * n
                for j in range(i + 1, q - 1):
                    ls.add(row[w[j]])
                    if gesehen[wi + w[j]]:
                        fehler += 1
                    gesehen[wi + w[j]] = 1
                    paare += 1
            if len(ls) != (q - 1) * (q - 2) // 2:
                fehler += 1
    soll = q * q * (q - 1) * (q - 2) // 2
    if paare != soll:
        fehler += 1
    el = E.elationen(V)
    fern = next(L for L, g in enumerate(geraden) if all(pt >= q * q for pt in g))
    achsen = Counter(a for a, _ in el)
    print('  x^14 ueber GF(81) an der Geradenliste: Axiome ok; %d Woerter, Bogen der Form und Punktpaare genau einmal '
          '(%d von %d): %s' % (q * q, paare, soll, 'ja' if fehler == 0 else 'NEIN'))
    print('  Elationen mit Zentrum (unendlich): |E_V| = %d (q = %d, q^2 = %d), davon mit Achse Ferngerade %d; '
          'Translationspunkt: %s' % (len(el) + 1, q, q * q, achsen.get(fern, 0) + 1, 'ja' if len(el) + 1 == q * q else 'nein'))
    if len(el) + 1 != q:
        fehler += 1
    return fehler


def main():
    fehler = 0
    faelle = [('x^2 (Kontrolle)', 3, 3, 2), ('x^4 (tw27)', 3, 3, 4), ('x^2 (Kontrolle)', 3, 4, 2),
              ('x^14 Coulter-Matthews', 3, 4, 14), ('x^14 Coulter-Matthews', 3, 5, 14)]
    for name, p, h, e in faelle:
        fehler += pruefe(name, *funktion(p, h, e))
    if len(sys.argv) > 1 and sys.argv[1] == 'voll':
        fehler += voll(*funktion(3, 4, 14))
    print('Fehler %d' % fehler)
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
