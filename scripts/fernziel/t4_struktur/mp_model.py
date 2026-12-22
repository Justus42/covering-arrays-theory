#!/usr/bin/env python3
"""Paarwort-Geruest ueber alle Schichten: Pruefer und das Modell HL(q).

Nur Standardbibliothek.  Siehe T4_STRUKTUR_FABLE.md, Abschnitte 3 und 4.

words[(e, lam)] = {x: Wert}: Wort mit Nullstellen genau e (Paar aus den
q+2 Koordinaten 0..q+1), Werte in 1..q-1 an den uebrigen q Stellen.

Regeln (notwendig fuer die Woerter eines (q+2, q^4, q-1)_q-Codes, die mit
einem festen Codewort an genau zwei Stellen uebereinstimmen):
  B   je Buendel e und Spalte: alle Werte genau einmal;
  H   Paare mit genau einer gemeinsamen Koordinate: 0 oder 2 gleiche Stellen;
  P2  zu A und zwei Punkten in verschiedenen Spalten: 0 oder 2 Woerter mit
      Nullstelle A durch beide;
  D   disjunkte Paare: hoechstens 3 gleiche Stellen.
"""
from itertools import combinations as C


def violations(q, words):
    """Zaehlt Verstoesse je Regel; dazu das Maximum gleicher Stellen bei
    disjunkten Paaren."""
    n = q + 2
    N = range(n)
    vals = set(range(1, q))
    bad = {"B": 0, "H": 0, "P2": 0, "D": 0}
    for (e, lam), w in words.items():
        if set(w) != set(N) - set(e) or not set(w.values()) <= vals:
            bad["B"] += 1
    for e in {e for e, _ in words}:
        for x in N:
            if x not in e and {words[e, lam][x] for lam in vals} != vals:
                bad["B"] += 1
    dmax = 0
    for (k1, w1), (k2, w2) in C(words.items(), 2):
        h = len(k1[0] & k2[0])
        a = sum(1 for x in w1 if x in w2 and w1[x] == w2[x])
        if h == 2:
            bad["B"] += a != 0
        elif h == 1:
            bad["H"] += a not in (0, 2)
        else:
            bad["D"] += a > 3
            dmax = max(dmax, a)
    for A in N:
        cnt = {}
        for (e, lam), w in words.items():
            if A in e:
                for x, y in C(sorted(w), 2):
                    key = (x, w[x], y, w[y])
                    cnt[key] = cnt.get(key, 0) + 1
        bad["P2"] += sum(1 for v in cnt.values() if v != 2)
    return bad, dmax


def verify(q, words, p2=True, dis=True):
    bad, _ = violations(q, words)
    assert bad["B"] == 0 and bad["H"] == 0
    assert not p2 or bad["P2"] == 0
    assert not dis or bad["D"] == 0
    return True


def HL(q):
    """Gehobenes harmonisches Modell, q Primzahl.  Koordinaten 0..q-1 = F_q,
    q = oo, q+1 = Zusatzkoordinate i.
      x^lam_{AB}(C) = lam ((A-B)/((C-A)(C-B)))^2,  x^lam_{AB}(i) = lam,
      x^lam_{iA}(C) = lam (C-A)^(-4),
    an oo jeweils der Grenzwert nach Streichen des Faktors, der nur von der
    Spalte abhaengt."""
    INF, I = q, q + 1

    def inv(x):
        return pow(x % q, q - 2, q)

    def phi(A, B, X):
        if A == INF:
            A, B = B, A
        if B == INF:
            return inv((X - A) ** 2)
        if X == INF:
            return (A - B) ** 2 % q
        return ((A - B) * inv((X - A) * (X - B))) ** 2 % q

    def phii(A, X):
        if A == INF or X == INF:
            return 1
        return inv(pow(X - A, 4, q))
    words = {}
    for A, B in C(range(q + 2), 2):
        for lam in range(1, q):
            w = {}
            for x in range(q + 2):
                if x in (A, B):
                    continue
                if B == I:
                    w[x] = lam * phii(A, x) % q
                elif x == I:
                    w[x] = lam
                else:
                    w[x] = lam * phi(A, B, x) % q
            words[frozenset((A, B)), lam] = w
    return words


if __name__ == "__main__":
    for q in (3, 5, 7, 11, 13, 17, 19, 23):
        bad, dmax = violations(q, HL(q))
        print("HL q=%d (q mod 4 = %d): Verstoesse %s, max. gleiche Stellen "
              "disjunkter Paare %d" % (q, q % 4, bad, dmax))
