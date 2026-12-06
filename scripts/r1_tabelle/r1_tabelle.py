#!/usr/bin/env python3
"""R1-TABELLE: beste bewiesene Untergrenze d(q) <= Delta(3, q+2, q) fuer ungerades 7 <= q <= 101.

Auftrag: docs/fernziel/AUFTRAG_R1_TABELLE.md.  Nur Python-Standardbibliothek.
Alle Entscheidungen ("d ausgeschlossen") sind exakt rational (fractions.Fraction /
ganze Zahlen).  Gleitkomma wird ausschliesslich benutzt, um Kandidaten fuer die
freien Parameter b (S4, S5) und eps (S4) vorzuschlagen; jeder Kandidat wird danach
exakt geprueft.  Ein Kandidat, der die exakte Pruefung nicht besteht, zaehlt nicht.

Schranken (je: kleinstes nicht ausgeschlossenes d >= 0):
  S1  D(q) = min{2q, ceil(q^2(q-1)L/(C(q+1,3)-L))}, L = ceil(q/4)     (R1b, B)
  S2  2q, falls Bruck-Ryser eine Ebene der Ordnung q ausschliesst      (BR-CA, B)
  S3  K1-fin                                                           (B)
  S4  K3-fin, Fassung (b) wie K3FinBound (oct #67), b und eps frei     (A)
  S5  K-Kette (4.1),(7.1),(M7),(2.5),(7.3),(M8),(M9),(M11): a+g<1     (Eingaenge A/B)

Aufruf:  python3 scripts/r1_tabelle/r1_tabelle.py [--lower-bounds CSV] [--frame CSV]
Ausgabe: Protokoll auf stdout, Datei data/r1_untergrenzen.csv (mit --write).
"""
import argparse
import csv
import math
import os
import sys
from fractions import Fraction as F
from math import comb, isqrt

QS = list(range(7, 102, 2))

# R1_KOPPLUNG_SUPERLINEAR.md §8.1, Spalte K1-fin (nur q im Bereich 7..101)
K1FIN_DOC = {7: 5, 9: 8, 11: 11, 13: 14, 15: 18, 17: 21, 19: 25, 21: 29, 23: 33,
             25: 37, 31: 49, 33: 54, 49: 91, 101: 229}
# R1_EXPONENT_32_CHATGPT.md §4.3: (L, U) fuer d_M; L = S6 (Belegart C, nur Information)
DM_DOC = {7: (4, 8), 9: (7, 13), 13: (12, 25), 21: (27, 57), 31: (53, 106),
          51: (119, 231), 71: (201, 387), 101: (351, 659)}


# ---------------------------------------------------------------- Hilfen
def ceildiv(a, b):
    assert b > 0
    return -((-a) // b)


def root_up(x, n, m):
    """Kleinstes j/10^m mit (j/10^m)^n > x  (x >= 0 rational).  Strikt groesser."""
    x = F(x)
    s = 10 ** m
    # j^n > x * s^n  <=>  j^n * den > num * s^n
    target_num, target_den = x.numerator * s ** n, x.denominator
    j = int_root_floor(target_num // target_den, n)
    while j ** n * target_den <= target_num:
        j += 1
    while j > 0 and (j - 1) ** n * target_den > target_num:
        j -= 1
    return F(j, s)


def root_down(x, n, m):
    """Groesstes j/10^m mit (j/10^m)^n <= x."""
    x = F(x)
    s = 10 ** m
    target_num, target_den = x.numerator * s ** n, x.denominator
    j = int_root_floor(target_num // target_den, n)
    while (j + 1) ** n * target_den <= target_num:
        j += 1
    while j > 0 and j ** n * target_den > target_num:
        j -= 1
    return F(j, s)


def int_root_floor(x, n):
    """floor(x^(1/n)) fuer ganze x >= 0, ganzzahliges Newton-Verfahren."""
    if x <= 0:
        return 0
    if n == 2:
        return isqrt(x)
    j = 1 << (-(-x.bit_length() // n))  # j^n >= x
    while True:
        nj = ((n - 1) * j + x // j ** (n - 1)) // n
        if nj >= j:
            break
        j = nj
    while j ** n > x:
        j -= 1
    while (j + 1) ** n <= x:
        j += 1
    return j


# ---------------------------------------------------------------- Grundgroessen
def base(q, d):
    k = q + 2
    N = q ** 3 + d
    A = F((q - 1) * (q * q - 1), 4 * q)
    BS = F(k * d * (q * q + d), N)
    BR = F(2 * comb(k, 3) * d, N)
    K = comb(k, 2)
    return k, N, A, BS, BR, K


def Bb(q, d, b):
    k, N, A, BS, BR, K = base(q, d)
    return (q + F(b)) * K * d / N


def Cb(q, d, b):
    k, N, A, BS, BR, K = base(q, d)
    return (1 + F(q) / F(b)) * K * d / N


# ---------------------------------------------------------------- S1
def s1(q):
    L = ceildiv(q, 4)
    B = comb(q + 1, 3)
    Q = q * q * (q - 1)
    return min(2 * q, ceildiv(Q * L, B - L))


# ---------------------------------------------------------------- S2
def sum_two_squares(n):
    a = 0
    while a * a <= n:
        r = n - a * a
        if isqrt(r) ** 2 == r:
            return True
        a += 1
    return False


def bruck_ryser_excludes(q):
    return q % 4 in (1, 2) and not sum_two_squares(q)


def s2(q):
    return 2 * q if bruck_ryser_excludes(q) else None


# ---------------------------------------------------------------- S3 (K1-fin)
def k1_holds(q, d):
    """K1-fin erfuellt (d nicht ausgeschlossen)?  Exakt."""
    if d == 0:
        return False  # A_q <= 0 unmoeglich: rechte Seite 0
    k, N, A, BS, BR, K = base(q, d)
    x = A / BS - F(1, 2)
    return x <= 0 or 6 * x ** 3 <= BR ** 2


def s3(q):
    d = 0
    while not k1_holds(q, d):
        d += 1
    return d


# ---------------------------------------------------------------- S4 (K3-fin, Fassung (b))
def k3_excludes_exact(q, d, b, eps, m=12):
    """Exakter Test der Lean-Fassung (b): Gibt es Y >= 0 mit 2 B_b^3 B_R <= 9 eps^4 Y^3,
    L = A - B_S/(2 eps) - Y > 0 und 9(1-3eps)^3 L^2 > 2 d^2 C_b^3, dann ist d ausgeschlossen.
    Y wird als rationale obere Schranke der Kubikwurzel gewaehlt."""
    b, eps = F(b), F(eps)
    if not (0 < eps < F(1, 3)) or b <= 0:
        return False
    k, N, A, BS, BR, K = base(q, d)
    B = Bb(q, d, b)
    C = Cb(q, d, b)
    Y3 = 2 * B ** 3 * BR / (9 * eps ** 4)
    Y = root_up(Y3, 3, m) if Y3 > 0 else F(0)
    assert 9 * eps ** 4 * Y ** 3 >= 2 * B ** 3 * BR
    L = A - BS / (2 * eps) - Y
    if L <= 0:
        return False
    return 9 * (1 - 3 * eps) ** 3 * L * L > 2 * d * d * C ** 3


def k3_psi_float(q, d, b, eps):
    """Gleitkomma-Score (nur Vorschlag): >0 heisst vermutlich ausgeschlossen."""
    k = q + 2
    N = q ** 3 + d
    A = (q - 1) * (q * q - 1) / (4 * q)
    BS = k * d * (q * q + d) / N
    BR = 2 * comb(k, 3) * d / N
    K = comb(k, 2)
    B = (q + b) * K * d / N
    C = (1 + q / b) * K * d / N
    Y = (2 * B ** 3 * BR / (9 * eps ** 4)) ** (1 / 3)
    L = A - BS / (2 * eps) - Y
    if L <= 0:
        return L - 1e9
    return (1 - 3 * eps) ** 1.5 * L - math.sqrt(2 / 9) * d * C ** 1.5


def golden_max(f, lo, hi, it=80):
    g = (math.sqrt(5) - 1) / 2
    x1, x2 = hi - g * (hi - lo), lo + g * (hi - lo)
    f1, f2 = f(x1), f(x2)
    for _ in range(it):
        if f1 < f2:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + g * (hi - lo)
            f2 = f(x2)
        else:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - g * (hi - lo)
            f1 = f(x1)
    return (lo + hi) / 2


def k3_best_params(q, d):
    """Gleitkomma-Suche nach (b, eps); Rueckgabe rationaler Kandidaten."""
    best = None
    for e_grid in [i / 300 for i in range(1, 100)]:
        def fb(lb):
            return k3_psi_float(q, d, math.exp(lb), e_grid)
        lb = golden_max(fb, math.log(q) - 12, math.log(q) + 12)
        v = fb(lb)
        if best is None or v > best[0]:
            best = (v, lb, e_grid)
    v, lb, e0 = best
    # Verfeinerung in eps
    def fe(e):
        def fb(l):
            return k3_psi_float(q, d, math.exp(l), e)
        return fb(golden_max(fb, math.log(q) - 12, math.log(q) + 12))
    e = golden_max(fe, max(1e-6, e0 - 1 / 300), min(1 / 3 - 1e-9, e0 + 1 / 300))
    lb = golden_max(lambda l: k3_psi_float(q, d, math.exp(l), e), math.log(q) - 12, math.log(q) + 12)
    b = F(math.exp(lb)).limit_denominator(10 ** 6)
    eps = F(e).limit_denominator(10 ** 9)
    if eps >= F(1, 3):
        eps = F(1, 3) - F(1, 10 ** 9)
    return b, eps


def s4(q):
    """Kleinstes d, das K3-fin mit keinem gefundenen (b, eps) ausschliesst.
    d = 0 ist durch K3-fin ausgeschlossen (L = A > 0, rechte Seite 0)."""
    witnesses = {}
    d = 1
    while True:
        b, eps = k3_best_params(q, d)
        if k3_excludes_exact(q, d, b, eps):
            witnesses[d] = (b, eps)
            d += 1
        else:
            break
    # d = 0 einzeln
    assert k3_excludes_exact(q, 0, F(1), F(1, 4))
    return d, witnesses


# ---------------------------------------------------------------- S5 (K-Kette, M11)
def s5_terms(q, d, b):
    """X = a^4 = 2 P0^3 R0 / (9 A^3),  Y = g^2 = S0 (1/2 + h0/3) / A   (exakt rational)."""
    k, N, A, BS, BR, K = base(q, d)
    P0 = Bb(q, d, b)
    h0 = Cb(q, d, b)
    X = 2 * P0 ** 3 * BR / (9 * A ** 3)
    Y = BS * (F(1, 2) + h0 / 3) / A
    return X, Y


def s5_excludes_exact(q, d, b, mmax=40):
    """d ausgeschlossen, wenn rationale alpha, gamma mit a^4 < alpha^4, g^2 < gamma^2,
    alpha + gamma < 1 existieren (wurzelfreie Form wie K4Chain.lean).
    Rueckgabe (True, alpha, gamma) oder (False, None, None)."""
    X, Y = s5_terms(q, d, b)
    for m in range(4, mmax + 1, 4):
        al = root_up(X, 4, m)
        ga = root_up(Y, 2, m)
        assert X < al ** 4 and Y < ga ** 2
        if al + ga < 1:
            return True, al, ga
        al_lo = root_down(X, 4, m)
        ga_lo = root_down(Y, 2, m)
        if al_lo + ga_lo >= 1:  # a + g >= 1 sicher: mit diesem b kein Ausschluss
            return False, None, None
    return False, None, None


def s5_f_float(q, d, b):
    k = q + 2
    N = q ** 3 + d
    A = (q - 1) * (q * q - 1) / (4 * q)
    BS = k * d * (q * q + d) / N
    BR = 2 * comb(k, 3) * d / N
    K = comb(k, 2)
    P0 = (q + b) * K * d / N
    h0 = (1 + q / b) * K * d / N
    return (2 * P0 ** 3 * BR / (9 * A ** 3)) ** 0.25 + math.sqrt(BS * (0.5 + h0 / 3) / A)


def s5_best_b(q, d):
    lb = golden_max(lambda l: -s5_f_float(q, d, math.exp(l)), math.log(q) - 15, math.log(q) + 15, 120)
    return F(math.exp(lb)).limit_denominator(10 ** 6)


def s5_no_b_excludes(q, d, depth_max=40):
    """Zertifikat: fuer KEIN reelles b > 0 gilt a+g < 1 (bei diesem d).
    a(b) waechst, g(b) faellt in b.  Auf [b1, b2] ist a+g >= a(b1) + g(b2).
    Rand: b <= b_min: a+g >= g(b_min);  b >= b_max: a+g >= a(b_max)."""
    def a_lo(b):
        X, _ = s5_terms(q, d, b)
        return root_down(X, 4, 30)

    def g_lo(b):
        _, Y = s5_terms(q, d, b)
        return root_down(Y, 2, 30)

    b_min = F(q, 2 ** 40)
    b_max = F(q * 2 ** 40)
    if g_lo(b_min) < 1 or a_lo(b_max) < 1:
        return False, 0
    # Startpartition geometrisch
    pts = [F(q) * F(2) ** F(i, 1) if i >= 0 else F(q, 2 ** (-i)) for i in range(-40, 41)]
    stack = [(pts[i], pts[i + 1], 0) for i in range(len(pts) - 1)]
    n_iv = 0
    while stack:
        b1, b2, dep = stack.pop()
        if a_lo(b1) + g_lo(b2) >= 1:
            n_iv += 1
            continue
        if dep >= depth_max:
            return False, n_iv
        mid = (b1 + b2) / 2
        stack.append((b1, mid, dep + 1))
        stack.append((mid, b2, dep + 1))
    return True, n_iv


def s5(q):
    """Kleinstes nicht ausgeschlossenes d; Zeugen (b, alpha, gamma) fuer alle d darunter."""
    witnesses = {}
    d = 1
    while True:
        b = s5_best_b(q, d)
        ok, al, ga = s5_excludes_exact(q, d, b)
        if not ok:
            break
        witnesses[d] = (b, al, ga)
        d += 1
    return d, witnesses


# ---------------------------------------------------------------- ca-tools
def read_lower_bounds(path):
    """{q: [Zeilen]} fuer t=3, v=q, k_min <= q+2 <= k_max (Spalten t,v,k_min,k_max,bound,rule)."""
    with open(path, newline='') as fh:
        rows = list(csv.DictReader(fh))
    out = {}
    for q in QS:
        out[q] = [r for r in rows if r['t'] == '3' and int(r['v']) == q
                  and int(r['k_min']) <= q + 2 <= int(r['k_max'])]
    return out


def read_upper(frame_path, derived_path=None):
    """{q: (N, k, Datei)}: kleinstes N mit t=3, v=q, k >= q+2 (CAN monoton in k)."""
    out = {}
    for path in [frame_path, derived_path]:
        if not path:
            continue
        with open(path, newline='') as fh:
            for r in csv.DictReader(fh):
                if r['t'] != '3':
                    continue
                v, k, N = int(r['v']), int(r['k']), int(r['N'])
                if v in QS and k >= v + 2:
                    if v not in out or N < out[v][0]:
                        out[v] = (N, k, os.path.basename(path))
    return out


# ---------------------------------------------------------------- Hauptlauf
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--lower-bounds')
    ap.add_argument('--frame')
    ap.add_argument('--derived')
    ap.add_argument('--write', action='store_true')
    args = ap.parse_args()

    rows = []
    fails = []

    # ---- Pflichtkontrolle S1
    for q, want in [(9, 17), (13, 23), (25, 41)]:
        got = s1(q)
        print(f'KONTROLLE S1 q={q}: {got} (Soll {want})', 'OK' if got == want else 'FEHLER')
        if got != want:
            fails.append(f'S1 q={q}')
    # ---- Pflichtkontrolle S3
    for q, want in sorted(K1FIN_DOC.items()):
        got = s3(q)
        print(f'KONTROLLE S3 q={q}: {got} (Soll K1-fin {want})', 'OK' if got == want else 'FEHLER')
        if got != want:
            fails.append(f'S3 q={q}')
    if fails:
        print('ABBRUCH: Kontrolle fehlgeschlagen:', fails)
        sys.exit(2)

    lb = read_lower_bounds(args.lower_bounds) if args.lower_bounds else {}
    fr = read_upper(args.frame, args.derived) if args.frame else {}

    for q in QS:
        v1 = s1(q)
        v2 = s2(q)
        v3 = s3(q)
        # S3: jedes d < v3 einzeln ausgeschlossen
        assert all(not k1_holds(q, d) for d in range(v3)) and k1_holds(q, v3)
        v4, w4 = s4(q)
        # S4: jedes d < v4 einzeln exakt geprueft (Zeuge je d)
        assert all(d in w4 for d in range(1, v4))
        v5, w5 = s5(q)
        assert all(d in w5 for d in range(1, v5))
        cert5, niv = s5_no_b_excludes(q, v5)
        # Monotonie-Gegenprobe S5: Zeuge von v5-1 schliesst auch alle kleineren d aus
        if v5 > 1:
            bw = w5[v5 - 1][0]
            assert all(s5_excludes_exact(q, d, bw)[0] for d in range(1, v5))
        cand = {'S1': v1, 'S3': v3, 'S4': v4, 'S5': v5}
        if v2 is not None:
            cand['S2'] = v2
        mx = max(cand.values())
        arg = '/'.join(kk for kk, vv in sorted(cand.items()) if vv == mx)
        # S0 (ca-tools lower_bounds.csv) und Obergrenze (ca_frame.csv / derived.csv)
        s0, s0_src = None, ''
        hits = lb.get(q, [])
        if hits:
            best = max(hits, key=lambda h: int(h['bound']))
            s0 = int(best['bound']) - q ** 3
            s0_src = '/'.join(sorted({h['rule'] for h in hits}))
        up = fr[q][0] - q ** 3 if q in fr else None
        L6U = DM_DOC.get(q)
        row = dict(q=q, S0=s0, S0_quelle=s0_src, S1=v1, S2=v2, S3=v3, S4=v4, S5=v5,
                   max=mx, massgeblich=arg, CAN_unten=q ** 3 + mx,
                   Delta_oben=up, S6=(L6U[0] if L6U else None),
                   S5_zertifikat_kein_b=cert5,
                   S5_zeuge_b=(w5[v5 - 1][0] if v5 > 1 else None),
                   S5_zeuge_alpha=(w5[v5 - 1][1] if v5 > 1 else None),
                   S5_zeuge_gamma=(w5[v5 - 1][2] if v5 > 1 else None),
                   S4_zeuge_b=(w4[v4 - 1][0] if v4 > 1 else None),
                   S4_zeuge_eps=(w4[v4 - 1][1] if v4 > 1 else None))
        rows.append(row)
        print(f'q={q:3d} S0={s0} S1={v1} S2={v2} S3={v3} S4={v4} S5={v5} max={mx} ({arg}) '
              f'CAN>={q**3+mx} Delta_oben={up} S6={row["S6"]} S5_kein_b_cert={cert5}({niv})',
              flush=True)

    # ---- Pflichtkontrolle S5 bei q=101
    r101 = [r for r in rows if r['q'] == 101][0]
    ok = r101['S5'] >= 339
    print(f'KONTROLLE S5 q=101: {r101["S5"]} >= 339', 'OK' if ok else 'FEHLER')
    if not ok:
        fails.append('S5 q=101')
    # ---- Gegen oben: S4, S5 <= U
    for r in rows:
        if r['q'] in DM_DOC:
            U = DM_DOC[r['q']][1]
            for key in ('S4', 'S5'):
                good = r[key] <= U
                print(f'KONTROLLE {key} q={r["q"]}: {r[key]} <= U={U}', 'OK' if good else 'FEHLER')
                if not good:
                    fails.append(f'{key}<=U q={r["q"]}')
        if r['Delta_oben'] is not None:
            for key in ('S1', 'S2', 'S3', 'S4', 'S5'):
                if r[key] is not None and not r[key] < r['Delta_oben'] + 1:
                    fails.append(f'{key} > Delta_oben q={r["q"]}')
            good = r['max'] <= r['Delta_oben']
            print(f'KONTROLLE oben q={r["q"]}: max {r["max"]} <= Delta_oben {r["Delta_oben"]}',
                  'OK' if good else 'FEHLER')
            if not good:
                fails.append(f'oben q={r["q"]}')
    if not all(r['S5_zertifikat_kein_b'] for r in rows):
        print('HINWEIS: S5-Nichtausschluss-Zertifikat fehlt fuer',
              [r['q'] for r in rows if not r['S5_zertifikat_kein_b']])
    if fails:
        print('ABBRUCH: Kontrolle fehlgeschlagen:', fails)
        sys.exit(2)

    # ---- Ausgabe S1/S5 fuer Zweitimplementierung
    print('S1S5', ' '.join(f'{r["q"]}:{r["S1"]}:{r["S5"]}' for r in rows))

    if args.write:
        here = os.path.dirname(os.path.abspath(__file__))
        path = os.path.normpath(os.path.join(here, '..', '..', 'data', 'r1_untergrenzen.csv'))
        keys = ['q', 'S0', 'S0_quelle', 'S1', 'S2', 'S3', 'S4', 'S5', 'max', 'massgeblich',
                'CAN_unten', 'Delta_oben', 'S6', 'S5_zertifikat_kein_b', 'S5_zeuge_b',
                'S5_zeuge_alpha', 'S5_zeuge_gamma', 'S4_zeuge_b', 'S4_zeuge_eps']
        with open(path, 'w', newline='') as fh:
            w = csv.writer(fh, lineterminator='\n')
            w.writerow(keys)
            for r in rows:
                w.writerow(['' if r[k] is None else str(r[k]) for k in keys])
        print('geschrieben:', path)
    print('ALLE KONTROLLEN BESTANDEN')


if __name__ == '__main__':
    main()
