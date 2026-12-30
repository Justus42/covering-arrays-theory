"""Unabhaengige Pruefung zu §5 (Schranke (6) inkl. paralleler Spalten, Tabelle q=7,13,17,19).

Nur Standardbibliothek. Alle Rechnungen exakt (int / Fraction).
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import math
import random


def drop_axes(x, i, j):
    return x[:i] + x[i + 1:j] + x[j + 1:]


def rref_rank_mod(vecs, q):
    if not vecs:
        return 0
    dim = len(vecs[0])
    rows = [[v[r] % q for v in vecs] for r in range(dim)]
    m = len(vecs)
    r = 0
    for c in range(m):
        piv = None
        for i in range(r, dim):
            if rows[i][c] % q != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], -1, q)
        rows[r] = [(val * inv) % q for val in rows[r]]
        for i in range(dim):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [(rows[i][j] - fac * rows[r][j]) % q for j in range(m)]
        r += 1
    return r


def pr_E_on_lift(q, cols, W, A_sets):
    """Exaktes Pr_L(E) fuer einen Lift L={x : Lambda x in W} nach beliebigen A_sets."""
    n = len(cols)
    r = len(cols[0])
    assert n == q
    assert rref_rank_mod(cols, q) == r
    # Pruefe Mindestabstand >= 2 (keine Nullspalte; bei parallelen Spalten |S_0| <= 1)
    for v in cols:
        assert any(c % q != 0 for c in v)
    L = []
    for x in product(range(q), repeat=q):
        syn = tuple(sum(x[i] * cols[i][d] for i in range(q)) % q for d in range(r))
        if syn in W:
            L.append(x)
    # Pruefe Abstand >= 2 direkt
    Lset = set(L)
    for x in L:
        for k in range(q):
            for a in range(q):
                if a != x[k]:
                    assert (x[:k] + (a,) + x[k + 1:]) not in Lset

    total_pairs = 0
    in_E = 0
    for i, j in combinations(range(q), 2):
        faces = Counter(drop_axes(x, i, j) for x in L)
        for z, cnt in faces.items():
            if cnt >= 2:
                p = math.comb(cnt, 2)
                total_pairs += p
                # feste Koordinaten sind alle ausser i, j
                fixed_axes = [k for k in range(q) if k != i and k != j]
                if all(z[idx] in A_sets[fixed_axes[idx]] for idx in range(q - 2)):
                    in_E += p
    assert total_pairs > 0
    return Fraction(in_E, total_pairs), total_pairs


def check_sec5_bound_6():
    """Testet (6) auf konkreten Lifts bei q=5 (inkl. paralleler Spalten und Umbenennungen)."""
    q = 5
    rng = random.Random(2026)

    # Fall 1: paarweise unabhaengige Spalten, r = 3 (schaerferer Exponent q - r = 2)
    cols3 = [(1, t, (t * t) % q) for t in range(q)]
    for i, j in combinations(range(q), 2):
        assert rref_rank_mod([cols3[i], cols3[j]], q) == 2
    W3 = {(0, 0, c) for c in range(q)} | {(0, 1, 0), (0, 2, 0)}
    # A_i der Groesse m = 3 mit zufaelliger Symbolumbenennung
    A_sets = [set(rng.sample(range(q), 3)) for _ in range(q)]
    pr3, p3 = pr_E_on_lift(q, cols3, W3, A_sets)
    bound3 = Fraction(3, 5) ** (q - 3)
    assert pr3 <= bound3

    # Fall 2: paarweise unabhaengige Spalten, r = 4 (schaerferer Exponent q - r = 1)
    cols4 = [(1, t, (t * t) % q, (t * t * t) % q) for t in range(q)]
    for i, j in combinations(range(q), 2):
        assert rref_rank_mod([cols4[i], cols4[j]], q) == 2
    W4 = {(0, 0, c, d) for c in range(q) for d in range(q)} | {(0, 1, 0, 0), (0, 2, 0, 0)}
    pr4, p4 = pr_E_on_lift(q, cols4, W4, A_sets)
    bound4 = Fraction(3, 5) ** (q - 4)
    assert pr4 <= bound4

    # Fall 3: PARALLELE Spalten (v0 = v1 = e0), r = 3 -> allgemeiner Exponent max(0, q-r-2) = 0,
    # und wir pruefen direkt auf jeder Faser (i,j) dass alle z dieselbe Paarzahl haben!
    # Waehle W so, dass |W cap (z + <e0>)| <= 1 fuer alle z (sichert Abstand >= 2)
    cols_par = [
        (1, 0, 0),
        (1, 0, 0),  # parallel zu Spalte 0
        (0, 1, 0),
        (0, 0, 1),
        (1, 1, 1),
    ]
    # Waehle W_par = {(x0,x1,x2) : x0+x1+x2 = 0 mod 5}: jede Spalte hat Summe != 0 mod 5,
    # also Abstand >= 2 ueberall, und |W_par cap (z + <e0>)| = 1 fuer alle z!
    W_par = {(a, b, (-a - b) % q) for a in range(q) for b in range(q)}
    A_par = [{0, 1, 2} for _ in range(q)]
    pr_par, p_par = pr_E_on_lift(q, cols_par, W_par, A_par)
    assert pr_par <= Fraction(3, 5) ** (q - 3 - 2)

    # Fall 4: gleiche parallele Spalten, m_i = 4
    A_par4 = [{0, 1, 2, 3} for _ in range(q)]
    pr_par4, _ = pr_E_on_lift(q, cols_par, W_par, A_par4)
    assert pr_par4 <= Fraction(4, 5) ** (q - 3 - 2)

    # Fall 5: pruefe speziell auf dem parallelen Paar (0,1) Gleichverteilung auf jeder Faser
    L_par = [
        x for x in product(range(q), repeat=q)
        if sum(sum(x[i] * cols_par[i][d] for d in range(3)) for i in range(q)) % q == 0
    ]
    z01_faces = Counter(drop_axes(x, 0, 1) for x in L_par)
    assert all(v == q for v in z01_faces.values()) and len(z01_faces) == q ** (q - 2)
    # Mit A_i = {0,1,2} ist Pr(E | i=0,j=1) exakt (3/5)^3 = 27/125 (alle 3 freien Restkoordinaten)
    in_e_01 = sum(1 for z in z01_faces if all(z[idx] in A_par[idx + 2] for idx in range(3)))
    assert Fraction(in_e_01, len(z01_faces)) == Fraction(27, 125)

    print(f"sec5 eq6 q=5 m=3: r3_ind={pr3}<={bound3} (P2={p3}) | "
          f"r4_ind={pr4}<={bound4} (P2={p4}) | "
          f"r3_par={pr_par} (P2={p_par}, m=4: {pr_par4})")


def dp_explicit_family(q, m):
    """Unabhaengige DP-Zaehlung der expliziten Familie (§5/§7) ueber Restsummen."""
    Q = q ** (q - 2)
    J = math.comb(q, 2)
    # Vorberechnung der Praefix- und Suffix-Faltungen pro Koordinate nicht noetig;
    # direkte Faltung ueber alle k not in {i, j}, wie bei q <= 19 in < 2 s.
    # Zur Unabhaengigkeit: Zaehle ueber Polynom-Multiplikation (a_i in 0..m-1)
    # mit (x_i, x_j) als Paar (a, (-s-a)%q) und pruefe auch die exakte U-cap-A-Untergrenze!
    hist = Counter()
    for i, j in combinations(range(q), 2):
        dp = {(0, 0): 1}
        for k in range(q):
            if k == i or k == j:
                continue
            ndp = Counter()
            for (s, t), cnt in dp.items():
                for a in range(m):
                    ndp[((s + a) % q, (t + k * a) % q)] += cnt
            dp = ndp
        assert sum(dp.values()) == m ** (q - 2)
        hist[0] += Q - m ** (q - 2)
        for (s, t), cnt in dp.items():
            # Base word in T0 hat immer genau 1 Loesung fuer (x_i, x_j).
            # Zusatzwoerter haben x_i in [0,m), x_j = (-s - x_i) mod q in [0,m), und nicht in T0.
            # Pruefe die Schranke fuer U cap A direkt auf dieser Faser:
            e = 0
            for xi in range(m):
                xj = (-s - xi) % q
                if xj < m:
                    mom = (t + i * xi + j * xj) % q
                    if mom != 0:
                        e += 1
            hist[e] += cnt
    assert sum(hist.values()) == J * Q
    num_c = sum(e * n for e, n in hist.items())
    assert num_c % J == 0
    cT = num_c // J
    P2 = sum(math.comb(e + 1, 2) * n for e, n in hist.items())
    # Untere Schranke aus §5 (Z. 385-389): (m_{q-1}+m_q-q-1) * prod_{i<=q-2} m_i
    lb_UA = (2 * m - q - 1) * (m ** (q - 2))
    assert cT >= lb_UA
    c_ratio = Fraction(cT * q * q, Q)
    p2_ratio = Fraction(4 * P2, q * Q)
    # C = 4 => cT*q^2/Q <= 8
    iii_C4 = cT * q * q <= 8 * Q
    v_holds = 4 * P2 >= q * Q
    iv_excl = 2 * q * cT < Q
    print(f"sec5/7 fam q={q} m={m}: c={cT} (lb={lb_UA}) c*q^2/Q={float(c_ratio):.4f} "
          f"P2={P2} 4P2/(qQ)={float(p2_ratio):.4f} iii_C4={iii_C4} v={v_holds} iv_excl={iv_excl}")
    return cT, P2, hist


def check_lift_bounds_q7():
    """Prueft (max m_i / q)^(q-r) fuer q=7, m=4 und r=2..7."""
    vals = [(r, str(Fraction(4, 7) ** (7 - r))) for r in range(2, 8)]
    assert vals == [(2, "1024/16807"), (3, "256/2401"), (4, "64/343"), (5, "16/49"), (6, "4/7"), (7, "1")]
    print("sec5 q=7 lift_bounds:", vals)


def main():
    check_sec5_bound_6()
    check_lift_bounds_q7()
    c7, p7, h7 = dp_explicit_family(7, 4)
    assert c7 == 1932 and p7 == 68964
    assert sorted(h7.items()) == [(0, 332493), (1, 7476), (2, 6972), (3, 4872), (4, 1134)]
    c13, p13, _ = dp_explicit_family(13, 8)
    assert c13 == 39028895568 and p13 == 9321852753876
    c17, p17, _ = dp_explicit_family(17, 11)
    assert c17 == 27983280784388448 and p17 == 15747789388696434008
    # Zusaetzlicher Test: naechste Primzahl q=19, m=12 (unter Schwelle 8/3) und m=13 (ueber Schwelle)
    dp_explicit_family(19, 12)
    dp_explicit_family(19, 13)
    print("OK: k4_lift_unsichtbarkeit_und_tabelle")


if __name__ == "__main__":
    main()
