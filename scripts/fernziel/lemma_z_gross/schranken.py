"""Schranken aus Lemma B, Satz C und Korollar D (Kegel-/Hyperoval-Spalten), exakt mit Fractions.

Bezeichnungen wie in docs/fernziel/LEMMA_Z_GROSS_OPUS.md, Abschnitt 3:
  n = q + d (|W|), d = delta' (Ueberschuss der W-Schicht), |Sec| = C(q,2) fuer einen q-Bogen,
  s_* = (q-3)/2 (q ungerade, K = Kegelschnitt ohne einen Punkt),
  s_* = (q-2)/2 (q gerade,   K = Hyperoval ohne zwei Punkte),
  N  <= |Sec| C(d+1,2) / s_*                       (Lemma B)
  tau_W <= 2N/n + 2N/(n-1-2N/n), falls n-1-2N/n > 0 (Satz C), sonst tau_W <= n.
(St_{1/q}) auf dem Lift: M(T) <= q^{q-3} tau_W und c_T = d q^{q-3}; es genuegt tau_W < q d/(7(C-2)).
"""
from fractions import Fraction as Fr
import sys


def s_stern_bogen(q):
    return Fr(q - 3, 2) if q % 2 else Fr(q - 2, 2)


def n_schranke(q, d):
    return Fr(q * (q - 1) // 2 * (d + 1) * d // 2) / s_stern_bogen(q)


def tau_bar_kegel_exakt(q, d):
    n = q + d
    N = n_schranke(q, d)
    a = n - 1 - 2 * N / n
    if a <= 0:
        return Fr(n)
    return min(Fr(n), 2 * N / n + 2 * N / a)


def tau_bar_kegel(q, d):
    return float(tau_bar_kegel_exakt(q, d))


def st1q_auf_kegel_lift(q, C):
    """(St_{1/q}) fuer alle Kegel-Lifts mit 1 <= d <= 3(C-2) aus Satz C bewiesen?"""
    for d in range(1, 3 * (C - 2) + 1):
        if not tau_bar_kegel_exakt(q, d) < Fr(q * d, 7 * (C - 2)):
            return False
    return True


def ist_primpotenz(q):
    p = next(p for p in range(2, q + 1) if q % p == 0)
    while q % p == 0:
        q //= p
    return q == 1


def q0(C, qmax=100000):
    """Kleinstes q0 mit: fuer alle Primpotenzen q >= q0 (bis qmax) gilt st1q_auf_kegel_lift."""
    letzt = None
    for q in range(5, qmax + 1):
        if ist_primpotenz(q) and not st1q_auf_kegel_lift(q, C):
            letzt = q
    return (letzt + 1) if letzt else 5


def tau_E_baer_exakt(r, d):
    """Satz E fuer K = affine Baer-Unterebene, q = r^2: |Sec| = q + r, sigma = 1, |D_l| = r + 1.
    Liefert None, wenn die Voraussetzung N_x < n^2/4 verletzt ist."""
    q = r * r
    n = q + d
    b = Fr(d * (d + 1), 2)
    Nx = (q + r) * b
    if not Nx < Fr(n * n, 4):
        return None
    return 2 * Nx / n + (r + 1) * b


def q0_baer(C, rmax=400):
    letzt = None
    for r in range(2, rmax + 1):
        if not ist_primpotenz(r):
            continue
        q = r * r
        for d in range(1, 3 * (C - 2) + 1):
            t = tau_E_baer_exakt(r, d)
            if t is None or not t < Fr(q * d, 7 * (C - 2)):
                letzt = q
                break
    return letzt


if __name__ == "__main__":
    qmax = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    print("Satz C, Kegel-Lifts: tau_bar(q,d) fuer kleine q (Schranke fuer tau_W, trivial: q+d)")
    for q in (5, 7, 8, 9, 11, 13, 16, 25, 49, 101):
        print(" q=%3d " % q + " ".join("d=%d:%7.2f" % (d, tau_bar_kegel(q, d)) for d in (1, 2, 3, 6)))
    print("asymptotisch tau_bar/d -> 2(d+1); Bedingung 2(d+1) < q/(7(C-2)) fuer d = 3(C-2): q > 14(C-2)(3C-5)")
    for C in (3, 4, 5, 6):
        print(" C=%d: q0(C) (Primpotenzen bis %d) = %d, Vergleich 14(C-2)(3C-5) = %d"
              % (C, qmax, q0(C, qmax), 14 * (C - 2) * (3 * C - 5)))
    print("analytische Schwelle aus Abschnitt 3.4: q >= 18(C-2)(3C-5); Pruefung bis 3000:")
    for C in (3, 4, 5, 6):
        q1 = 18 * (C - 2) * (3 * C - 5)
        ok = all(st1q_auf_kegel_lift(q, C) for q in range(q1, 3001) if ist_primpotenz(q))
        print(" C=%d: 18(C-2)(3C-5) = %d, alle Primpotenzen in [%d, 3000] erfuellen die Bedingung: %s" % (C, q1, q1, ok))
    print("Satz E, Baer-Spalten (q = r^2): groesstes q = r^2 (r <= 400), an dem die Schranke versagt")
    for C in (3, 4, 5, 6):
        print(" C=%d: letzte Ausnahme q = %s" % (C, q0_baer(C)))
