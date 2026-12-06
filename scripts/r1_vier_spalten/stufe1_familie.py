#!/usr/bin/env python3
"""R1-VIER-SPALTEN Stufe 1, Teil 2: die ganze Einblock-Familie gegen K_1.

Familie: alle (M, p) mit p auf Laengen 3..k, die beide Momentgleichungen
erfuellen (M >= 0 reell, d = q M). Geprueft wird (B)+(F) in der Form
  (U_C)  M <= C * w(F_J(r) ohne U_r)   fuer jeden Traegertyp,
gleichwertig  bad_L := sum_L' omega_L' (1 - K(L,L')) <= rho := 1 + M(1-1/C).

Zertifikat (exakt, unabhaengig von M bis auf rho):
  f(L) = (L)_2 (k-L),  g(L) = (L)_2 (k+1-L).  Fuer jedes Mitglied gilt
    E[g] = k(k-1)                                  (aus den Momenten)
    nu4 = Lambda/(q-1),  Lambda = E[f(L)(L-2)]/E[f]   (Viererzellenmasse)
    bad_L >= (k-L) nu4 - C(k-L,2) nu4/(q-2)        (Bonferroni)
  also Lambda <= rho * Lam0(L_m),
    Lam0(L) = 2(q-1)(q-2)/((k-L)(q-5+L)),  L_m = kleinste Traegerlaenge.
  Typ A (L_m >= Lg): g(L) > k(k-1) fuer alle L in [L_m, k-1]; mit
    g(k) = k(k-1) folgt p_k = 1, Widerspruch zu E[(L)_2] < (k)_2.
  Typ B: es gibt gamma > 0 mit
    h(L) = k(k-1) - g(L) + gamma f(L) (L-2-rho Lam0) > 0 auf [L_m, k-1];
    Summation mit p gibt gamma E[f] (Lambda - rho Lam0) > 0, Widerspruch.
    Fuer L >= 2 + rho Lam0 + 2/gamma ist h >= k(k-1) + (L)_2 (k-L-1) > 0,
    exakt zu pruefen bleibt nur das Anfangsstueck.
Gilt das Zertifikat fuer alle L_m in [3, k-1], so erfuellt kein Mitglied
(U_C). Fuer C = 1 ist rho = 1 und M faellt heraus.

Obere Schranken fuer das kleinste C der Familie: Mitglieder mit drei
Laengen, C* exakt (obere Einschliessung von K eingesetzt -> obere Schranke).
"""
import sys
from fractions import Fraction as F
from math import isqrt, comb
from einblock import moments, solve3, check_member, cstar_F, dec

GAMMAS = [F(1), F(1, 2), F(2), F(1, 4), F(4), F(1, 8), F(8), F(1, 16),
          F(16), F(1, 64), F(64), F(1, 512), F(1, 4096)]


def Lg_of(q):
    k = q + 2
    KK = k * (k - 1)
    Lg = 3
    for L in range(3, k):
        if L * (L - 1) * (k + 1 - L) <= KK:
            Lg = L + 1
    return Lg


def typB(q, Lm, rho):
    k = q + 2
    KK = k * (k - 1)
    lam = F(rho) * F(2 * (q - 1) * (q - 2), (k - Lm) * (q - 5 + Lm))
    a, b = lam.numerator, lam.denominator
    for gam in GAMMAS:
        gn, gd = gam.numerator, gam.denominator
        top = min(k - 1, int(2 + lam + 2 / gam) + 1)
        ok = True
        for L in range(Lm, top + 1):
            l2 = L * (L - 1)
            if gd * b * (KK - l2 * (k + 1 - L)) + \
                    gn * l2 * (k - L) * (b * (L - 2) - a) <= 0:
                ok = False
                break
        if ok:
            return gam
    return None


def cert(q, rho, Lg):
    """True, wenn fuer jedes L_m in [3, k-1] Typ A oder Typ B greift."""
    for Lm in range(3, min(Lg, q + 2)):
        if typB(q, Lm, rho) is None:
            return False, Lm
    return True, None


def member_exists(q, M):
    """Gibt es p auf 3..k mit beiden Momenten? (konvexe Huelle, exakt)"""
    k = q + 2
    A, B = moments(q, M)
    x = lambda L: L * (L - 1)
    y = lambda L: L * (L - 1) * (L - 2)
    if A < x(3) or A > x(k):
        return False
    if B > y(3) + (A - x(3)) * F(y(k) - y(3), x(k) - x(3)):
        return False
    L = (1 + isqrt(1 + 4 * (A.numerator // A.denominator))) // 2
    while x(L) > A:
        L -= 1
    while L < k and x(L + 1) <= A:
        L += 1
    if L == k:
        return B >= y(k)
    return B >= y(L) + (A - x(L)) * F(y(L + 1) - y(L), x(L + 1) - x(L))


def c_lower(q, M, Lg):
    """Groesstes x = 1 - 1/C (Raster 2^-16) mit Zertifikat; C_lb = 1/(1-x)."""
    lo, hi = 0, 1 << 16          # cert gilt bei lo (falls C = 1 zertifiziert)
    if not cert(q, F(1), Lg)[0]:
        return None
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if cert(q, 1 + F(M) * F(mid, 1 << 16), Lg)[0]:
            lo = mid
        else:
            hi = mid
    assert cert(q, 1 + F(M) * F(lo, 1 << 16), Lg)[0]
    return 1 / (1 - F(lo, 1 << 16))


def c_upper(q, M):
    k = q + 2
    s = isqrt(q)
    best = None
    L1s = range(max(3, s - 6), s + 8)
    for L1 in L1s:
        for dl in (1, 2, 3, 5, 8, max(9, s // 2), s, 2 * s):
            L2 = L1 + dl
            for L3 in (k, k - 1, k // 2, 12 * s):
                if not (L2 < L3 <= k):
                    continue
                p = solve3(q, M, [L1, L2, L3])
                if p is None or min(p) <= 0:
                    continue
                C = cstar_F(q, M, [L1, L2, L3], p, 0)[0]
                if best is None or C < best[0]:
                    best = (C, [L1, L2, L3], p)
    if best is not None:
        check_member(q, M, best[1], best[2])
    return best


def main():
    print("R1-VIER-SPALTEN Stufe 1, Familie gegen K_1")
    print("Teil A: Zertifikat 'kein Einblock-Mitglied erfuellt (U_1)', "
          "jedes reelle M")
    fails = []
    qs = list(range(3, 500, 2)) + [1001, 10001, 100001]
    for q in qs:
        Lg = Lg_of(q)
        ok, Lm = cert(q, F(1), Lg)
        if not ok:
            fails.append((q, Lm))
        if q in (9, 151, 1001, 10001, 100001):
            gs = sorted({str(typB(q, Lm2, F(1)))
                         for Lm2 in range(3, min(Lg, q + 2))})
            print(f"  q={q}: Lg={Lg} Zertifikat={ok} "
                  f"(Typ B fuer L_m<Lg mit gamma in {gs}, Typ A sonst)")
    print(f"  alle ungeraden q in [3,499] und 1001, 10001, 100001: "
          f"{len(qs)} Werte, Zertifikat scheitert bei "
          f"{[q for q, _ in fails] if fails else 'keinem'}")
    for q, Lm in fails:
        print(f"    q={q}: kein gamma fuer L_m={Lm}")
    print("Teil B: kleinstes C der Familie bei d = q*M, M = ceil(c sqrt q)")
    print("  q c M existiert | C_lb (Zertifikat) | C_ub (Mitglied) | "
          "(C_ub-1)*c | Mitglied L, p")
    for q in (151, 1001, 10001, 100001):
        Lg = Lg_of(q)
        Mex = 0
        while not member_exists(q, Mex):
            Mex += 1
        print(f"  q={q}: kleinstes ganzes M mit Mitglied = {Mex} "
              f"(M/sqrt q = {Mex/q**0.5:.4f})")
        for c in (1, 2, 4, 8, 16, 40, 100):
            M = isqrt(c * c * q)
            M += int(M * M < c * c * q)
            ex = member_exists(q, M)
            if not ex:
                print(f"  {q} {c} {M} nein")
                continue
            lb = c_lower(q, M, Lg)
            ub = c_upper(q, M)
            if ub is None:
                print(f"  {q} {c} {M} ja | {dec(lb,6)} | kein Dreier-"
                      f"Mitglied im Raster")
                continue
            C, Ls, p = ub
            print(f"  {q} {c} {M} ja | {dec(lb,6)} | {dec(C,6)} | "
                  f"{dec((C-1)*c,4)} | L={Ls} p="
                  + " ".join(dec(x, 6) for x in p))
            sys.stdout.flush()
    print("GESAMT FERTIG")


if __name__ == '__main__':
    main()
