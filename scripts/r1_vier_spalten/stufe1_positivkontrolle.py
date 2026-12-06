#!/usr/bin/env python3
"""R1-VIER-SPALTEN Stufe 1, Teil 4: Positivkontrolle und Mischungstest.

Aufruf: python3 stufe1_positivkontrolle.py DATEI q [DATEI q ...]
Jede Datei: N Zeilen mit k = q+2 Symbolen aus 0..q-1.

Je Array (Gewicht 1 je Zeilenindex, g = 1 fuer verschiedene Indizes):
  Ueberdeckung t = 3;  (B) trivial;
  (F): Zahl der anderen Zeilen in F_J(r) = n_J(r|J) - 1, paarweise gezaehlt;
  (L): 4q T >= q^2 - 1 - 2q D + 2(q+1) E fuer alle r, j, sigma != r_j, mit
       T = sum_{s != r, s_j = sigma} C(a(r,s),3),
       D = sum_{i != j} (n_ji(sigma, r_i) - q),
       E = sum_{i<i', beide != j} (n_jii'(sigma, r_i, r_i') - 1);
  (U_1): m_J(r) <= w(F_J(r) ohne U_r) fuer alle r, J.
Mischungstest: w = (A + A')/2 mit einer isotopen Kopie A' (Spalten- und
Symbolpermutationen, fester Startwert). Geprueft wird (U_1) exakt.
Alles ganzzahlig bzw. mit Fraction.
"""
import sys
import hashlib
import itertools
import random
from fractions import Fraction as F
from math import comb


def load(path):
    rows = [tuple(int(x) for x in ln.split()) for ln in open(path)
            if ln.strip()]
    return rows


def proj(words, k):
    """words: Liste (wort, gewicht). Gewichtete Zellzahlen fuer 2 und 3."""
    n2, n3 = {}, {}
    for r, w in words:
        for i, j in itertools.combinations(range(k), 2):
            key = (i, j, r[i], r[j])
            n2[key] = n2.get(key, 0) + w
        for J in itertools.combinations(range(k), 3):
            key = (J, r[J[0]], r[J[1]], r[J[2]])
            n3[key] = n3.get(key, 0) + w
    return n2, n3


def cell3(n3, r, J):
    J = tuple(sorted(J))
    return n3.get((J, r[J[0]], r[J[1]], r[J[2]]), 0)


def u1(words, k, n3):
    """(U_1) fuer ein gewichtetes Mass. Rueckgabe (Zahl der Pruefungen,
    Zahl der Verletzungen, groesstes m/w (None = Nenner 0 bei m > 0))."""
    trip = list(itertools.combinations(range(k), 3))
    nchk = nviol = 0
    worst = F(0)
    inf = False
    for r, wr in words:
        unit = {J for J in trip if cell3(n3, r, J) == 1}
        avail = {J: 0 for J in trip}
        for s, ws in words:
            A = [i for i in range(k) if r[i] == s[i]]
            if len(A) < 3:
                continue
            tA = list(itertools.combinations(A, 3))
            if any(J in unit for J in tA):
                continue                      # s liegt in U_r
            for J in tA:
                avail[J] += ws
        for J in trip:
            m = cell3(n3, r, J) - 1
            nchk += 1
            if m > avail[J]:
                nviol += 1
                if avail[J] == 0:
                    inf = True
                else:
                    worst = max(worst, F(m) / avail[J])
            elif m > 0:
                worst = max(worst, F(m) / avail[J])
    return nchk, nviol, (None if inf else worst)


def kontrolle(path, q):
    rows = load(path)
    N, k = len(rows), len(rows[0])
    sha = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    assert k == q + 2 and all(len(r) == k and 0 <= min(r) and max(r) < q
                              for r in rows)
    words = [(r, 1) for r in rows]
    n2, n3 = proj(words, k)
    trip = list(itertools.combinations(range(k), 3))
    cov = all(len([1 for key in n3 if key[0] == J]) == q ** 3 for J in trip)
    print(f"Array {path.split('/')[-1]} sha256={sha}")
    print(f"  N={N} k={k} q={q} d={N - q**3} Ueberdeckung t=3: {cov} "
          f"verschiedene Zeilen: {len(set(rows))}")
    # paarweise Uebereinstimmungen
    agree = [[None] * N for _ in range(N)]
    for a in range(N):
        ra = rows[a]
        for b in range(a + 1, N):
            rb = rows[b]
            A = tuple(i for i in range(k) if ra[i] == rb[i])
            agree[a][b] = agree[b][a] = A
    # (F)
    fok = True
    for a in range(N):
        cnt = {}
        for b in range(N):
            if b != a and len(agree[a][b]) >= 3:
                for J in itertools.combinations(agree[a][b], 3):
                    cnt[J] = cnt.get(J, 0) + 1
        for J in trip:
            if cnt.get(J, 0) != cell3(n3, rows[a], J) - 1:
                fok = False
    print(f"  (B): True (g in {{0,1}});  (F) fuer alle {N * len(trip)} "
          f"Paare (r,J): {fok}")
    # (L)
    nchk = nviol = 0
    minsl = None
    for a in range(N):
        r = rows[a]
        for j in range(k):
            T = [0] * q
            for b in range(N):
                if b != a:
                    s = rows[b]
                    if s[j] != r[j]:
                        T[s[j]] += comb(len(agree[a][b]), 3)
            others = [i for i in range(k) if i != j]
            for sg in range(q):
                if sg == r[j]:
                    continue
                D = sum(n2.get((min(i, j), max(i, j),
                                r[i] if i < j else sg,
                                sg if i < j else r[i]), 0) - q
                        for i in others)
                E = 0
                for i, i2 in itertools.combinations(others, 2):
                    J = tuple(sorted((j, i, i2)))
                    sym = {j: sg, i: r[i], i2: r[i2]}
                    E += n3.get((J, sym[J[0]], sym[J[1]], sym[J[2]]), 0) - 1
                sl = 4 * q * T[sg] - (q * q - 1 - 2 * q * D + 2 * (q + 1) * E)
                nchk += 1
                nviol += int(sl < 0)
                if minsl is None or sl < minsl:
                    minsl = sl
    print(f"  (L) fuer alle {nchk} Tripel (r,j,sigma): Verletzungen={nviol} "
          f"kleinste Reserve T-RHS={F(minsl, 4 * q)}")
    c, v, wst = u1(words, k, n3)
    print(f"  (U_1) fuer alle {c} Paare (r,J): Verletzungen={v} "
          f"groesstes m/w={wst}")
    ok = cov and fok and nviol == 0 and v == 0
    print(f"  K_1 am Array: {'ERFUELLT' if ok else 'VERLETZT'}")
    # Mischung
    rnd = random.Random(20261206 + q)
    perm = list(range(k))
    rnd.shuffle(perm)
    sym = []
    for _ in range(k):
        sp = list(range(q))
        rnd.shuffle(sp)
        sym.append(sp)
    rows2 = [tuple(sym[i][r[perm[i]]] for i in range(k)) for r in rows]
    mix = {}
    for r in rows + rows2:
        mix[r] = mix.get(r, 0) + F(1, 2)
    mw = sorted(mix.items())
    m2, m3 = proj(mw, k)
    covm = all(m3.get((J,) + u, 0) >= 1 for J in trip
               for u in itertools.product(range(q), repeat=3))
    c, v, wst = u1(mw, k, m3)
    print(f"  Mischung (A + A')/2: Traeger={len(mw)} Masse={sum(mix.values())}"
          f" alle Tripelzellen >= 1: {covm}")
    print(f"  Mischung (U_1): Pruefungen={c} Verletzungen={v} "
          f"groesstes m/w={'unendlich (w=0, m>0)' if wst is None else wst}")
    if wst is None:
        print("  -> Mischung verletzt (F) fuer jedes g >= 0: K_1 und K_2 "
              "VERLETZT, beide Klassen sind nicht konvex")
    elif v:
        print("  -> Mischung verletzt K_1; K_2 nicht entschieden")
    else:
        print("  -> (U_1) an der Mischung erfuellt; (F) nicht geprueft")
    return ok


def main():
    args = sys.argv[1:]
    print("R1-VIER-SPALTEN Stufe 1, Positivkontrolle")
    res = [kontrolle(args[i], int(args[i + 1])) for i in range(0, len(args), 2)]
    print("GESAMT " + ("PASS" if all(res) else "FAIL"))


if __name__ == '__main__':
    main()
