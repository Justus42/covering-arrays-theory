#!/usr/bin/env python3
"""STAERKE5-DREIECK: Rechnungen zum Bericht docs/fernziel/STAERKE5_DREIECK_FABLE.md.

Nur Standardbibliothek, deterministisch, kein Seed.
Teil A  Zusatzklassen, Ergaenzungen, (FL) und (SY) fuer q = 3, 4, 5, 7.
Teil B  Lemma PR (Profile) und flacher Graph, q = 5, 7 vollstaendig, q = 11 Stichprobe.
Teil C  Arithmetik: (FL) => (SY) ab q = 5; Mantel-Schranke.
Teil D  Momentidentitaeten fuer Aussenwoerter in einer ergaenzten Ebene (RS-Modell).
Teil E  Zulaessigkeit der Momentgleichungen ohne Konzentration (exaktes LP).
Teil F  Beruehrzahl z_p(A, B) in der Fastebene.
"""
import sys
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb

from fastebene import Fastebene, miquel, reduzierte_wuerfel, wuerfel_fastebene


def teil_a():
    print("== Teil A: Klassen, Ergaenzungen, (FL), (SY) ==")
    # q = 3: [3]^3
    N3 = Fastebene(list(product(range(3), repeat=3)), 3)
    assert N3.ist_oa()
    kl = Counter(len(N3.klassen(P)) for P in N3.points)
    e, fl, sy = N3.ergaenzungen(), len(N3.alle_sy(nur_fl=True)), len(N3.alle_sy())
    print(f"q=3 [3]^3: Klassen je Punkt {dict(kl)}, Ergaenzungen {e}, (FL)-Wahlen {fl}, (SY)-Wahlen {sy}")
    assert (e, sy) == (4, 4)
    # q = 4: alle reduzierten lateinischen Wuerfel
    cubes = reduzierte_wuerfel(4)
    stat = Counter()
    for f in cubes:
        N = wuerfel_fastebene(f, 4)
        assert N.ist_oa()
        nk = tuple(sorted(Counter(len(N.klassen(P)) for P in N.points).items()))
        e, fl, sy = N.ergaenzungen(), len(N.alle_sy(nur_fl=True)), len(N.alle_sy())
        assert e == sy
        stat[(nk, e, fl, sy)] += 1
    print(f"q=4: {len(cubes)} reduzierte Wuerfel")
    for (nk, e, fl, sy), v in sorted(stat.items()):
        print(f"  {v:2d} Wuerfel: (Klassenzahl, Punkte) {nk}, Ergaenzungen {e}, (FL) {fl}, (SY) {sy}")
    assert sum(v for (nk, e, fl, sy), v in stat.items() if e > 0) == 1
    # q = 5, 7: miquelsch
    for q in (5, 7):
        N, om = miquel(q)
        assert N.ist_oa()
        kl = Counter(len(N.klassen(P)) for P in N.points)
        fl = N.alle_sy(nur_fl=True)
        sy = N.alle_sy()
        e = N.ergaenzungen(limit=3) if q == 5 else None
        print(f"q={q} miquelsch: Klassen je Punkt {dict(kl)}, (FL)-Wahlen {len(fl)}, (SY)-Wahlen {len(sy)}"
              + (f", Ergaenzungen {e}" if e is not None else ""))
        assert kl == {2: q * q} and len(fl) == 1 and len(sy) == 1
        # die eine Wahl ist die omega-Klasse
        ch = sy[0]
        for P, i in zip(N.points, ch):
            for l in N.klassen(P)[i]:
                assert len({om[c] for c in l}) == 1
        print(f"  die einzige Wahl ist an allen {q*q} Punkten die omega-Klasse")


def omega_index(N, om, P):
    """Index der omega-Klasse unter den zwei Klassen an P."""
    kls = N.klassen(P)
    assert len(kls) == 2
    for i, kl in enumerate(kls):
        if all(len({om[c] for c in l}) == 1 for l in kl):
            return i
    raise AssertionError


def teil_b():
    print("== Teil B: Lemma PR (Profile), flacher Graph ==")
    for q, full in ((5, True), (7, True), (11, False)):
        N, om = miquel(q)
        pts = N.points if full else [(0, 0), (1, 0), (1, 3), (4, 7), (9, 2)]
        oi = {P: omega_index(N, om, P) for P in pts}
        soll_flach = {(0, q - 2, 1)}
        soll_sonst = {((q - 3) // 2, 1, (q - 1) // 2)}
        npairs = ncirc = 0
        for P, P2 in combinations(pts, 2):
            if P[0] == P2[0]:
                continue
            npairs += 1
            common = sorted(set(N.thru[P]) & set(N.thru[P2]))
            for c in common:
                ncirc += 1
                for i in (0, 1):
                    for j in (0, 1):
                        l1 = N.linie_von(N.klassen(P)[i], c)
                        l2 = N.linie_von(N.klassen(P2)[j], c)
                        pr = N.profil(c, P, l1, P2, l2)
                        if i == oi[P] and j == oi[P2]:
                            assert pr == soll_flach, (q, P, P2, pr)
                        else:
                            assert pr == soll_sonst, (q, P, P2, pr)
            # flacher Graph: genau eine der vier Kombinationen ist flach
            fl = [(i, j) for i in (0, 1) for j in (0, 1)
                  if N.flach(P, N.klassen(P)[i], P2, N.klassen(P2)[j])]
            assert fl == [(oi[P], oi[P2])]
        print(f"q={q}: {npairs} Punktpaare, {ncirc} (Kreis, Punktpaar): (omega,omega) hat Profil (0,{q-2},1), "
              f"die drei anderen ({(q-3)//2},1,{(q-1)//2}); flach ist genau (omega,omega)"
              + ("" if full else " [Stichprobe]"))


def teil_c():
    print("== Teil C: Arithmetik ==")
    # (FL) => (SY): (q-1)^2 Kreise durch Q gegen hoechstens (q^2+q)/2
    for q in range(3, 200):
        lhs, rhs = (q - 1) ** 2, q * q - comb(q - 1, 2) - (q - 1)
        assert 2 * rhs == q * q + q
        assert (lhs > rhs) == (q >= 5)
    print("(q-1)^2 > (q^2+q)/2 genau fuer q >= 5 (geprueft q < 200)")
    # Mantel im Punktgraphen
    print(" q | Punkte | Fastebenen N(X,Y) | hoechstens ergaenzbar (Mantel) | mindestens nicht ergaenzbar")
    for q in (15, 17, 19, 23, 25):
        n = q * (q + 2)
        tot = q * q * comb(q + 2, 2)
        mant = n * n // 4
        print(f"{q:2d} | {n:6d} | {tot:17d} | {mant:30d} | {tot - mant}")
        assert 4 * (tot - mant) >= q ** 3 * (q + 2)
    for q in range(3, 400, 2):
        n, tot = q * (q + 2), q * q * comb(q + 2, 2)
        assert 4 * (tot - n * n // 4) == q ** 3 * (q + 2) + 1
    print("total - floor(n^2/4) = (q^3 (q+2) + 1)/4 fuer ungerades q < 400")


def teil_f():
    print("== Teil F: Beruehrzahl z_p(A, B) in der Fastebene (keine Starrheit) ==")
    for q in (5, 7, 11):
        N, om = miquel(q)
        A_ = N.A
        Zp, Zp2 = N.thru[(0, 0)], N.thru[(0, 1)]
        hist = Counter()
        for A in Zp2[:3]:
            touchA = [C for C in Zp if A_[C][A] == 1]
            assert len(touchA) == 2 * (q - 1)
            tot = 0
            for B in Zp2:
                if B == A:
                    continue
                z = sum(A_[C][B] == 1 for C in touchA)
                tot += z
                conn = A_[A][B] == 2
                assert z % 2 == (1 if conn else 0)
                typ = "verbunden" if conn else ("omega-gleich" if om[A] == om[B] else "Bueschel")
                hist[(typ, z)] += 1
            assert tot == 2 * (q - 1) * (2 * q - 3)
        print(f"q={q}: Summe ueber B = 2(q-1)(2q-3) = {2*(q-1)*(2*q-3)}, Paritaet stimmt; (Lage von B, z): Anzahl "
              + ", ".join(f"({t},{z}):{v}" for (t, z), v in sorted(hist.items())))


if __name__ == "__main__":
    teil_a()
    teil_b()
    teil_c()
    import momente
    momente.teil_d()
    momente.teil_e()
    teil_f()
    print("ALLE PRUEFUNGEN BESTANDEN")
