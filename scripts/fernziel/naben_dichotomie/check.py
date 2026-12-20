#!/usr/bin/env python3
"""Nachrechnung zu docs/fernziel/claude/R3_TQ_NABEN_DICHOTOMIE_FABLE.md.

Prueft an vorhandenen Arrays CA(N; q, q+2, q) die exakten Bausteine der
Naben-Dichotomie (Paarbilanz, Geradenidentitaet, Matchingschranke) und gibt
je Ankerpaar die Kenngroessen aus. Nur Standardbibliothek, deterministisch.

Aufruf ab Repo-Wurzel:
    python3 scripts/fernziel/naben_dichotomie/check.py
"""
import itertools
import sys
from collections import defaultdict
from fractions import Fraction

ARRAYS = [
    (3, "scripts/fernziel/kriterium_b_naben/modelle/CA_33_3_5_3_s1.txt"),
    (4, "scripts/fernziel/nachopt464/out/CA_328_4_6_4_start_c0.txt"),
    (4, "scripts/fernziel/konstruktiv464/out/best_fam2_d2n0_B85_340.txt"),
    (5, "results/phase7/CA_4250_5_7_5.txt"),
]


def load(path):
    rows = []
    with open(path) as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(tuple(int(x) for x in line.split()))
    return rows


def flats(rows, n, a, b):
    """Zeilenindizes je 2-Flaeche der Richtung {a, b}."""
    fl = defaultdict(list)
    for idx, r in enumerate(rows):
        fl[r[:a] + r[a + 1:b] + r[b + 1:]].append(idx)
    return fl


def greedy_matching(cliques, nrows):
    """Zeilendisjunktes Matching in der Vereinigung von Cliquen.

    Erst je Clique gierig paaren (grosse Cliquen zuerst), dann ein
    Verbesserungsdurchgang ueber freie Knoten. Liefert eine untere Schranke.
    """
    used = [False] * nrows
    size = 0
    for cl in sorted(cliques, key=len, reverse=True):
        free = [v for v in cl if not used[v]]
        for i in range(0, len(free) - 1, 2):
            used[free[i]] = used[free[i + 1]] = True
            size += 1
    return size


def analyse(q, path):
    rows = load(path)
    n = q + 2
    N = len(rows)
    assert all(len(r) == n for r in rows), "Spaltenzahl"
    assert len(set(rows)) == N, "wiederholte Zeile"
    B = q ** q
    Q = q ** (q - 2)
    d = N - B
    J = n * (n - 1) // 2
    rowset = set(rows)

    # --- Deckung und Flaechenprofil -------------------------------------
    fl_by_dir = {}
    excess_total = 0
    pairs_in_flats = 0
    for a, b in itertools.combinations(range(n), 2):
        fl = flats(rows, n, a, b)
        assert len(fl) == B, f"Loch in Richtung {(a, b)}"
        fl_by_dir[(a, b)] = fl
        excess_total += sum(len(v) - 1 for v in fl.values())
        pairs_in_flats += sum(len(v) * (len(v) - 1) // 2 for v in fl.values())
    assert excess_total == J * d

    # --- Abstaende 1 und 2 ----------------------------------------------
    n1 = 0
    for a in range(n):
        ln = defaultdict(int)
        for r in rows:
            ln[r[:a] + r[a + 1:]] += 1
        n1 += sum(m * (m - 1) // 2 for m in ln.values())
    n2 = pairs_in_flats - (n - 1) * n1  # Paar im Abstand 1 liegt in n-1 Flaechen
    # --- Kugelbilanz: Summe (cov-1) exakt, Summe C(cov,2) = q*n1 + 2*n2 --
    cov = defaultdict(int)
    for r in rows:
        cov[r] += 1
        for a in range(n):
            for s in range(q):
                if s != r[a]:
                    cov[r[:a] + (s,) + r[a + 1:]] += 1
    total_pts = q ** n
    sum_cov_minus_1 = sum(cov.values()) - total_pts
    assert sum_cov_minus_1 == (q - 1) * B + (q * q + q - 1) * d
    sum_binom = sum(c * (c - 1) // 2 for c in cov.values())
    assert sum_binom == q * n1 + 2 * n2
    uncovered = total_pts - len(cov)
    assert q * n1 + 2 * n2 >= (q - 1) * B + (q * q + q - 1) * d  # Satz 1

    # --- Geradenidentitaet (*) an allen Geraden einer Richtung -----------
    for a in (0, n - 1):
        others = [b for b in range(n) if b != a]
        for base in itertools.product(range(q), repeat=n - 1):
            pts = [base[:a] + (s,) + base[a:] for s in range(q)]
            lhs = sum(cov.get(p, 0) - 1 for p in pts)
            mL = sum(1 for p in pts if p in rowset)
            rhs = 1 - mL
            for b in others:
                lo, hi = min(a, b), max(a, b)
                key = pts[0][:lo] + pts[0][lo + 1:hi] + pts[0][hi + 1:]
                rhs += len(fl_by_dir[(lo, hi)][key]) - 1
            assert lhs == rhs, "Geradenidentitaet"

    C = Fraction(d, Q)
    m0 = Fraction(q - 4, 1) / C  # Schwelle fuer "schwer": m_F > (q-4)/C
    print(f"## {path}")
    print(f"q={q} N={N} B={B} Q={Q} d={d} C=d/Q={float(C):.4f} J={J}")
    print(f"n1={n1} n2={n2} (q-1)B/2={(q - 1) * B // 2} "
          f"A2=2*n2/N={2 * n2 / N:.4f} unbedeckt={uncovered}")
    hist = defaultdict(int)
    for fl in fl_by_dir.values():
        for v in fl.values():
            hist[len(v)] += 1
    print("Flaechengroessen m:Anzahl " +
          " ".join(f"{m}:{hist[m]}" for m in sorted(hist)))
    print(f"Schwelle schwer: m > (q-4)/C = {float(m0):.3f}")

    # --- je Ankerpaar ----------------------------------------------------
    nr283 = Fraction((q - 1) * B - 2 * q * q * d, 2 * (q * q - 1))
    stats = []
    for u, v in itertools.combinations(range(n), 2):
        heavy = []
        n2old = 0
        for (a, b), fl in fl_by_dir.items():
            if a in (u, v) or b in (u, v):
                continue
            for key, v_rows in fl.items():
                m = len(v_rows)
                n2old += m * (m - 1) // 2
                if m >= 2 and m > m0:
                    heavy.append(v_rows)
        tcount = defaultdict(int)
        for cl in heavy:
            for r in cl:
                tcount[r] += 1
        W = len(tcount)
        F = len(heavy)
        inc = sum(len(cl) for cl in heavy)
        th = max(tcount.values()) if tcount else 0
        lower = Fraction(W - F, 2)
        # Cliquen liegen je in einer Schicht (gleiches Ankerpaar)
        for cl in heavy:
            lab = {(rows[r][u], rows[r][v]) for r in cl}
            assert len(lab) == 1
        g = greedy_matching(heavy, N)
        assert g >= 0 and 2 * g <= W
        # Schichtueberschuesse
        lay = defaultdict(int)
        for r in rows:
            lay[(r[u], r[v])] += 1
        assert len(lay) == q * q
        cl_ = [lay[k] - Q for k in lay]
        assert min(cl_) >= 0 and sum(cl_) == d
        stats.append((n2old, inc, W, F, th, lower, g, min(cl_), max(cl_)))
    k = len(stats)
    def col(i):
        return [s[i] for s in stats]
    def mm(i):
        c = col(i)
        return f"{float(min(c)):.1f}/{float(sum(c)) / k:.1f}/{float(max(c)):.1f}"
    print(f"Ankerpaare: {k}; Angaben min/mittel/max")
    print(f"  n2_alt                 {mm(0)}")
    print(f"  Inzidenzen (Zeile, schwere alte Flaeche)  {mm(1)}")
    print(f"  |W_h| Zeilen in schweren alten Flaechen   {mm(2)}")
    print(f"  |F_h| schwere alte Flaechen               {mm(3)}")
    print(f"  t_h (max. schwere Flaechen je Zeile)      {mm(4)}")
    print(f"  Schranke (|W_h|-|F_h|)/2                  {mm(5)}")
    print(f"  Matching (gierig, untere Schranke)        {mm(6)}")
    print(f"  c_lambda min je Ankerpaar                 {mm(7)}")
    print(f"  c_lambda max je Ankerpaar                 {mm(8)}")
    print(f"  Nr. 283: (q-1)B-2q^2 d)/(2(q^2-1)) = {float(nr283):.1f}; "
          f"d/q^2 = {d / q ** 2:.2f}")
    # Matchingschranke: gierig >= (W-F)/2 ist nicht garantiert, aber das
    # Maximum ist es; pruefe die schwaechere sichere Folgerung 2*g >= (W-F)/2.
    for s in stats:
        assert 4 * s[6] >= s[2] - s[3]
    print()


def main():
    for q, path in ARRAYS:
        analyse(q, path)
    print("alle Pruefungen bestanden")


if __name__ == "__main__":
    sys.exit(main())
