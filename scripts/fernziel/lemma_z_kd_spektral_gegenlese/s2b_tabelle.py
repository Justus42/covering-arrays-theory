#!/usr/bin/env python3
"""Korollar S2b (LEMMA_Z_KD_NEON.md): Satz S2 an den Zeilen des Tiefmuldenprofils (Nachtrag 243) und des
Muldenprofils (Nachtrag 240), exakt mit Bruechen. Alle Groessen in Einheiten von B = q^q.

Aus dem Profil (lemma_z_grosscode/profil2.py bzw. lemma_z_kd/profil.py):
  P_KR = 0, jede Ecke cov = 2, sonst cov <= 2 (Lambda3 = 0), schwere Flaechen mit genau m Zeilen,
  m = kleinstes m mit J d m >= (q-1) + (q^2+q-1) d  (Funktion opus_m), also 2 P2 = J d m und
  L = H0 = J d m - (q-1) - (q^2+q-1) d   (Verlustidentitaet, N14).
Satz S2 (geteilt durch B^4):  A_KS^2 <= A_K * A_S  mit
  A_KS = 2(q-1) K_B + q(q+1) K_B d_B - 2 P_KR/B,  A_K = K_B (q(q+1) eps - 2(q-1)),
  A_S  = 2 L/B + (q^2-q) d_B - q(q+1) d_B^2.
"""
from fractions import Fraction as Fr
from math import comb


def opus_m(q, d):
    J = comb(q + 2, 2)
    m = 2
    while J * d * m < (q - 1) + (q * q + q - 1) * d:
        m += 1
    return m


def s2(q, C, eps, pkr_frac):
    J = comb(q + 2, 2)
    d = Fr(C, q * q)
    m = opus_m(q, d)
    L = J * d * m - (q - 1) - (q * q + q - 1) * d
    KB = 1 - eps
    PKR = pkr_frac * J * d
    AKS = 2 * (q - 1) * KB + q * (q + 1) * KB * d - 2 * PKR
    AK = KB * (q * (q + 1) * eps - 2 * (q - 1))
    AS = 2 * L + (q * q - q) * d - q * (q + 1) * d * d
    return m, L, AKS, AK, AS


def eps_min(q, C, pkr=1):
    """Kleinstes eps (Bisektion, 50 Schritte) mit A_KS^2 <= A_K A_S bei P_KR = pkr * J d (pkr = 1: guenstigster Fall)."""
    lo, hi = Fr(2 * (q - 1), q * (q + 1)), Fr(1)
    for _ in range(50):
        mid = (lo + hi) / 2
        m, L, AKS, AK, AS = s2(q, C, mid, pkr)
        if AKS > 0 and AKS * AKS > AK * AS:
            lo = mid
        else:
            hi = mid
    return hi


def main():
    print("Korollar S2b: Satz S2 an den Profilzeilen (exakt)")
    rows = [("Tiefmulde", 64, 5, Fr(1, 10)), ("Tiefmulde", 256, 5, Fr(1, 20)), ("Tiefmulde", 1024, 5, Fr(1, 100)),
            ("Tiefmulde", 4096, 5, Fr(1, 1000)), ("Tiefmulde", 4096, 8, Fr(1, 100)), ("Tiefmulde", 4096, 16, Fr(1, 100)),
            ("Mulde N240", 64, 4, Fr(1, 10)), ("Mulde N240", 256, 4, Fr(1, 20)), ("Mulde N240", 1024, 4, Fr(1, 100)),
            ("Mulde N240", 4096, 8, Fr(1, 100))]
    fails = 0
    for art, q, C, eps in rows:
        m, L, AKS0, AK, AS = s2(q, C, eps, 0)
        _, _, AKS1, _, _ = s2(q, C, eps, 1)
        widerlegt0 = AKS0 * AKS0 > AK * AS
        widerlegt1 = AKS1 > 0 and AKS1 * AKS1 > AK * AS
        em = eps_min(q, C)
        em0 = eps_min(q, C, 0)
        lam = L
        asym = Fr(4) / (4 + C + 2 * lam)
        print(f"{art}: q={q} C={C} eps={eps}: m={m} L/B=H0/B={float(L):.4f} | A_KS^2(P_KR=0)={float(AKS0 * AKS0):.1f}"
              f" A_KS^2(P_KR=Jd)={float(AKS1 * AKS1):.1f} A_K*A_S={float(AK * AS):.1f}"
              f" | Faktor {float(AKS0 * AKS0 / (AK * AS)):.1f} bzw. {float(AKS1 * AKS1 / (AK * AS)):.1f}"
              f" | S2 widerlegt: {widerlegt0} / {widerlegt1} | eps_min(P_KR=0)={float(em0):.4f} eps_min(P_KR=Jd)={float(em):.4f}"
              f" (asymptotisch 4/(4+C+2L/B)={float(asym):.4f})")
        if art == "Tiefmulde" and not (widerlegt0 and widerlegt1):
            fails += 1
    # Gegenprobe zu Neons Paragraph 6: m um ceil(4/(C eps)) anheben (Loch-Tiefmulde) -> S2 wieder erfuellt?
    print("Gegenprobe (Neon §6): m -> m + ceil(4/(C eps)) bei cov <= 2, L = H0 waechst um J d * ceil(4/(C eps))")
    for q, C, eps in ((64, 5, Fr(1, 10)), (1024, 5, Fr(1, 100)), (4096, 16, Fr(1, 100))):
        J = comb(q + 2, 2)
        d = Fr(C, q * q)
        m0 = opus_m(q, d)
        dm = -(-4 * eps.denominator // (C * eps.numerator))
        m = m0 + dm
        L = J * d * m - (q - 1) - (q * q + q - 1) * d
        KB = 1 - eps
        AKS = 2 * (q - 1) * KB + q * (q + 1) * KB * d
        AK = KB * (q * (q + 1) * eps - 2 * (q - 1))
        AS = 2 * L + (q * q - q) * d - q * (q + 1) * d * d
        print(f"    q={q} C={C} eps={eps}: m={m0}+{dm}={m}, (V) 2m <= q+1: {2 * m <= q + 1}, L/B={float(L):.3f},"
              f" S2 erfuellt (P_KR=0): {AKS * AKS <= AK * AS}")
    print(f"Tiefmuldenzeilen nicht widerlegt: {fails}")


if __name__ == "__main__":
    main()
