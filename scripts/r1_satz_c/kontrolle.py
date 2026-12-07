#!/usr/bin/env python3
"""R1-SATZ-C-SCHWELLE: Kontrollen zur Zeugen-CSV (nur Standardbibliothek).

Aufruf: kontrolle.py <zeugen.csv>
 (1) 20 Stichproben: Momente, Gewichtssumme, Kopplung, lokale Schranken und
     Mittelbudgets (S, R, P_b, h_b) exakt fuer ein Raster von b > 0,
     darunter b = 2q/3; aus den CSV-Gewichten, nicht aus den Skripten.
 (2) q = 3, 5: vollstaendige Aufzaehlung aller Woerter des Zeugen mit
     exakten Gewichten; Zellmassen n_J(u) fuer |J| = 1, 2, 3 gezaehlt,
     Ueberschuesse je Wort abgelesen, Budgets und Kopplung daraus.
 (3) Negativkontrolle: gestoerte Zeilen (Gewicht, Laengen, Kopplung)
     muessen von beiden Implementierungen abgelehnt werden.
"""
import csv
import sys
import os
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zeuge_a  # noqa: E402
import zeuge_b  # noqa: E402

STICHPROBE = [3, 5, 7, 9, 11, 17, 25, 49, 81, 119, 121, 129, 131, 1001,
              10001, 99999, 123457, 500001, 999999, 1000001]


def lies(pfad, qs):
    want = set(qs)
    rows = {}
    with open(pfad) as fh:
        for r in csv.DictReader(fh):
            q = int(r["q"])
            if q in want:
                rows[q] = r
                if len(rows) == len(want):
                    break
    return rows


def basis(q):
    k = q + 2
    m = isqrt(16 * q - 1) + 1
    d = q * m
    N = q ** 3 + d
    A = F((q - 1) * (q * q - 1), 4 * q)
    return k, m, d, N, A


def b_raster(q, m, d):
    return sorted(set([F(2 * q, 3), F(1, 2), F(1), F(m - 1), F(2 * m - 1, 2), F(m),
                       F(2 * m + 1, 2), F(m + 1), F(q, 2), F(q), F(2 * q), F(d), F(10 * d)]) - {F(0)})


def budgets_ok(q, k, m, d, N, ES, ER, EP, Eh):
    """EP, Eh: Funktionen b -> Mittelwert."""
    fehler = []
    if ES > F(k * d * (q * q + d), N):
        fehler.append("S")
    if ER > F(2 * comb(k, 3) * d, N):
        fehler.append("R")
    for b in b_raster(q, m, d):
        if EP(b) > (q + b) * comb(k, 2) * F(d, N):
            fehler.append("P_%s" % b)
        if Eh(b) > (1 + q / b) * comb(k, 2) * F(d, N):
            fehler.append("h_%s" % b)
    return fehler


def stichprobe(row):
    q = int(row["q"])
    k, m, d, N, A = basis(q)
    assert int(row["m"]) == m
    L = [int(row[x]) for x in ("L0", "L1", "L2")]
    w = [F(row[x]) for x in ("w0", "w1", "w2")]
    ok = True
    ok &= sum(w) == 1 and all(x > 0 for x in w)
    ok &= 3 <= L[0] < L[1] < L[2] <= k and all(k - x <= q - 1 for x in L)
    ok &= sum(x * (Li * (Li - 1)) for x, Li in zip(w, L)) == F(k * (k - 1) * (q + m), q * q + m)
    ok &= sum(x * (Li * (Li - 1) * (Li - 2)) for x, Li in zip(w, L)) == F(k * (k - 1) * (k - 2) * (1 + m), q * q + m)
    # Profil auf Typ L: e_i = m, delta = m auf C(L,2) Paaren, m_J = m auf C(L,3) Tripeln
    ok &= all(m * comb(Li, 3) + F(k * m, 2) >= A for Li in L)
    ok &= m <= d  # lokale Schranken 0 <= e, delta, m_J <= d; Dominanz gilt typweise trivial
    ES = F(k * m)
    ER = sum(x * comb(Li, 3) for x, Li in zip(w, L))
    EP = lambda b: sum(x * comb(Li, 2) for x, Li in zip(w, L)) * min(F(m), b)
    Eh = lambda b: sum(x * comb(Li, 2) for x, Li in zip(w, L)) * (1 if m > b else 0)
    f = budgets_ok(q, k, m, d, N, ES, ER, EP, Eh)
    # Kopplungsreserve auf dem kleinsten Typ
    res = (m * comb(L[0], 3) + F(k * m, 2)) / A
    return ok and not f, f, row["modus"], L, float(res)


def aufzaehlung(row):
    """Alle Woerter: Typ L, Wiederholungssymbol a, Positionsmenge, Injektion."""
    q = int(row["q"])
    k, m, d, N, A = basis(q)
    L = [int(row[x]) for x in ("L0", "L1", "L2")]
    w = [F(row[x]) for x in ("w0", "w1", "w2")]
    worte = []  # (wort, masse)
    for wi, Li in zip(w, L):
        pos_mengen = list(combinations(range(k), Li))
        anzahl = 0
        typ = []
        for a in range(q):
            andere = [s for s in range(q) if s != a]
            for P in pos_mengen:
                rest = [i for i in range(k) if i not in P]
                for inj in permutations(andere, len(rest)):
                    r = [a] * k
                    for i, s in zip(rest, inj):
                        r[i] = s
                    typ.append(tuple(r))
                    anzahl += 1
        masse = N * wi / anzahl
        worte += [(r, masse) for r in typ]
    # Zellmassen
    n1, n2, n3 = {}, {}, {}
    for r, mu in worte:
        for i in range(k):
            n1[(i, r[i])] = n1.get((i, r[i]), 0) + mu
        for i, j in combinations(range(k), 2):
            n2[(i, j, r[i], r[j])] = n2.get((i, j, r[i], r[j]), 0) + mu
        for J in combinations(range(k), 3):
            key = J + tuple(r[x] for x in J)
            n3[key] = n3.get(key, 0) + mu
    ok = sum(mu for _, mu in worte) == N
    # Vollstaendigkeit der Zellen und Ueberschuesse
    ok &= len(n1) == k * q and len(n2) == comb(k, 2) * q * q and len(n3) == comb(k, 3) * q ** 3
    ok &= all(v == q * q + m for v in n1.values())
    ok &= all(v == (q + m if key[2] == key[3] else q) for key, v in n2.items())
    ok &= all(v == (1 + m if key[3] == key[4] == key[5] else 1) for key, v in n3.items())
    # Profile je Wort aus den gezaehlten Zellmassen
    ES = ER = F(0)
    sumP = {}
    sumh = {}
    raster = b_raster(q, m, d)
    for b in raster:
        sumP[b] = F(0)
        sumh[b] = F(0)
    koppl = True
    for r, mu in worte:
        e = [n1[(i, r[i])] - q * q for i in range(k)]
        de = {(i, j): n2[(i, j, r[i], r[j])] - q for i, j in combinations(range(k), 2)}
        mj = {J: n3[J + tuple(r[x] for x in J)] - 1 for J in combinations(range(k), 3)}
        assert all(0 <= x <= d for x in e + list(de.values()) + list(mj.values()))
        assert all(de[(i, j)] <= min(e[i], e[j]) for i, j in de)
        assert all(mj[J] <= min(de[(J[0], J[1])], de[(J[0], J[2])], de[(J[1], J[2])]) for J in mj)
        S = sum(e)
        H = sum(mj.values())
        R = sum(1 for x in mj.values() if x > 0)
        koppl &= H + F(S, 2) >= A
        ES += mu * S
        ER += mu * R
        for b in raster:
            sumP[b] += mu * sum(min(F(x), b) for x in de.values())
            sumh[b] += mu * sum(1 for x in de.values() if x > b)
    ES /= N
    ER /= N
    f = budgets_ok(q, k, m, d, N, ES, ER, lambda b: sumP[b] / N, lambda b: sumh[b] / N)
    return ok and koppl and not f, len(worte), f


def negativ():
    """Gestoerte Eingaben muessen abgelehnt werden (A: pruefe, B: zulaessig)."""
    faelle = []
    # (q, Laengen): L2 > k; L0 < 3; Kopplung verletzt (L0 = 3 bei q = 1001); Gewicht <= 0
    faelle.append((131, (8, 22, 134)))
    faelle.append((131, (2, 22, 132)))
    faelle.append((1001, (3, 62, 372)))
    faelle.append((131, (100, 110, 120)))   # Punkt ausserhalb des Dreiecks
    faelle.append((131, (8, 8, 132)))       # nicht streng geordnet
    abgelehnt = 0
    for q, Ls in faelle:
        k, m, A, U, V = zeuge_a.parameter(q)
        ra = zeuge_a.pruefe(q, Ls, k, m, A, U, V)
        rb = zeuge_b.Fall(q).zulaessig(Ls)
        abgelehnt += (ra is None) + (rb is None)
    # positive Gegenprobe: Standardlaengen bei q = 131 werden angenommen
    k, m, A, U, V = zeuge_a.parameter(131)
    pa = zeuge_a.pruefe(131, zeuge_a.standard(131), k, m, A, U, V) is not None
    pb = zeuge_b.Fall(131).zulaessig(zeuge_a.standard(131)) is not None
    return abgelehnt, 2 * len(faelle), pa and pb


def main():
    pfad = sys.argv[1]
    rows = lies(pfad, STICHPROBE)
    alle = True
    print("(1) Stichproben (Momente, Gewichte, Kopplung, Budgets; %d b-Werte je q)" % len(b_raster(131, 46, 6026)))
    for q in STICHPROBE:
        ok, f, modus, L, res = stichprobe(rows[q])
        alle &= ok
        print("  q=%-8d %-8s L=%-16s Kopplungsreserve(Typ0)=%9.3f  %s %s" % (q, modus, L, res, "OK" if ok else "FEHLER", f))
    print("(2) vollstaendige Aufzaehlung der Woerter")
    for q in (3, 5):
        ok, n, f = aufzaehlung(rows[q])
        alle &= ok
        print("  q=%d: %d Woerter, Zellmassen = Formel, Profile, Budgets, Kopplung: %s %s" % (q, n, "OK" if ok else "FEHLER", f))
    a, n, p = negativ()
    alle &= (a == n) and p
    print("(3) Negativkontrolle: %d/%d gestoerte Faelle abgelehnt; Gegenprobe q=131 angenommen: %s" % (a, n, p))
    print("GESAMT:", "BESTANDEN" if alle else "NICHT BESTANDEN")
    sys.exit(0 if alle else 1)


if __name__ == "__main__":
    main()
