#!/usr/bin/env python3
"""Satz S3 (LEMMA_Z_KD_NEON.md §4): der explizite Zeuge im 2x2-Hamming-Schema-Relax, exakt mit Bruechen.

Variablen je Grad w (in Einheiten B^2): e^K_w, x_w, e^S_w, getragen auf w in {0, q-1, q, q+1, q+2}, Definition
woertlich aus §4. Geprueft werden:
  (a) die Gleichungen fuer i = 0, 1, 2 (alle drei Paare KK, KR, RR; P_KR = 0),
  (b) M'_w PSD fuer alle w (Diagonale >= 0, Determinante >= 0),
  (c) Krawtchouk a_i >= 0 fuer KK, KR, RR und alle 0 <= i <= q+2 (K_i(w) exakt, ganzzahlig),
  (d) L(S)/B, die S2-Schwelle, der gewichtete Defekt gegen q/(2C) (KD), q/C (KD*), (3/2)(q-4)/C (F4c),
  (e) zusaetzliche, in 2-Punkt-Groessen ausdrueckbare gueltige Ungleichungen, die nicht in Neons Liste stehen:
      Flaechen:  Summe_F (m_F - 1)(q - m_F) >= 0   <=>  2 P2 <= q J d;
      Wuerfel:   Summe_c p(|K n c|, |S n c|) >= 0 fuer die sechs Produkte gueltiger linearer Schranken
                 0 <= |K n c| <= q, q <= |S n c| <= q^2;
      F4 (Nr. 372): (q-1) B <= 5 P_KR + (6/q) Summe_c u(c) k(c).
Dazu die Schranke |K_i(w)|/K_i(0) <= 34/(q-1)^3 fuer 3 <= i <= q+2, w in {q-1, ..., q+2}, q = 9 ... 200.
"""
from fractions import Fraction as Fr
from math import comb, lcm


def kraw(n, q, i, w):
    m = n - w
    return sum((-1) ** (i - a) * comb(m, a) * comb(w, i - a) * (q - 1) ** a for a in range(0, min(m, i) + 1))


def zeuge(q, C, eps, alpha, eta):
    n = q + 2
    J = comb(n, 2)
    dB = Fr(C, q * q)
    KB, SB, RB = 1 - eps, 1 + dB, eps + dB
    theta = alpha / (1 - eps)
    AS = (1 + eta) * 4 * (1 - eps) / eps
    AK = KB * (q * (q + 1) * eps - 2 * (q - 1))
    W = [0, q - 1, q, q + 1, q + 2]
    eS = {0: SB * SB, q - 1: theta / 2 * AS, q + 2: (1 - theta) / 2 * AS}
    eS[q] = eS[q + 2] + (q - 1) - 2 * dB - (q + 1) * dB * dB - 2 * eS[q - 1]
    eS[q + 1] = q * q * SB - sum(v for k, v in eS.items())
    eK = {0: KB * KB, q - 1: theta / 2 * AK, q + 2: (1 - theta) / 2 * AK}
    eK[q] = J * KB * eps - 3 * eK[q - 1]
    eK[q + 1] = q * q * KB - sum(v for k, v in eK.items())
    x = {0: KB * SB, q - 1: -alpha * q}
    x[q] = -3 * x[q - 1] - J * KB * dB
    x[q + 2] = -x[q - 1] - (q - 1) * KB - Fr(q * (q + 1), 2) * KB * dB
    x[q + 1] = q * q * KB - sum(v for k, v in x.items())
    return dict(q=q, n=n, J=J, dB=dB, KB=KB, SB=SB, RB=RB, AS=AS, AK=AK, W=W, eS=eS, eK=eK, x=x)


def pruefe(q, C, eps, alpha, eta, verbose=True):
    z = zeuge(q, C, eps, alpha, eta)
    n, J, dB, KB, SB, RB, W = z["n"], z["J"], z["dB"], z["KB"], z["SB"], z["RB"], z["W"]
    eS, eK, x = z["eS"], z["eK"], z["x"]
    eR = {w: eS[w] - 2 * x[w] + eK[w] for w in W}
    xKR = {w: x[w] - eK[w] for w in W}
    fails = []
    # (b) PSD
    for w in W:
        if eK[w] < 0 or eS[w] < 0 or eK[w] * eS[w] - x[w] ** 2 < 0:
            fails.append(f"PSD w={w}")
    # (a)+(c) Krawtchouk, alle i
    PKR = 0
    P2B = None
    ai = {}
    # ganzzahlig: alle Werte mit dem gemeinsamen Nenner D multiplizieren (Vorzeichen bleiben erhalten)
    D = 1
    for dct in (eK, xKR, eR):
        for v in dct.values():
            D = lcm(D, v.denominator)
    iK = {w: int(eK[w] * D) for w in W}
    iX = {w: int(xKR[w] * D) for w in W}
    iR = {w: int(eR[w] * D) for w in W}
    for i in range(0, n + 1):
        Kw = {w: kraw(n, q, i, w) for w in W}
        aKK = sum(Kw[w] * iK[w] for w in W)
        aKR = sum(Kw[w] * iX[w] for w in W)
        aRR = sum(Kw[w] * iR[w] for w in W)
        ai[i] = (Fr(aKK, D), Fr(aKR, D), Fr(aRR, D)) if i <= 2 else None
        if i >= 3 and (aKK < 0 or aKR < 0 or aRR < 0):
            fails.append(f"Krawtchouk i={i}")
    q2 = q * q
    eq_ok = (ai[0] == (q2 * KB, 0, q2 * RB) and ai[1] == (0, 0, 0) and ai[2][0] == 0 and ai[2][1] == q2 * PKR
             and ai[2][2] >= 0)
    if not eq_ok:
        fails.append("Gleichungen i=0,1,2")
    # 2 P2(S)/B aus a_2^{SS} = a_2^{KK} + 2 a_2^{KR} + a_2^{RR} = q^2 * 2 P2 / B
    twoP2 = (ai[2][0] + 2 * ai[2][1] + ai[2][2]) / q2
    L = twoP2 - (q - 1) - (q * q + q - 1) * dB
    LS2 = 2 * (1 - eps) / eps - Fr(C, 2)
    # exakte S2-Schwelle fuer A_S bei P_KR = 0
    AKS = 2 * (q - 1) * KB + q * (q + 1) * KB * dB
    AS_exact = 2 * L + (q * q - q) * dB - q * (q + 1) * dB * dB
    s2_rand = AKS * AKS / z["AK"]
    # (d) gewichteter Defekt: Summe_c u k / Summe_c k
    T3 = comb(n, 3)
    sum_uk_B = T3 * (eps * dB) * q + q * alpha * q          # in Einheiten B: C(n,3) U d / q^{q-1} / B + q * alpha q
    sum_k_B = T3 * dB
    wd = sum_uk_B / sum_k_B
    # (e) Zusatzungleichungen
    extra = {}
    extra["Flaechen 2P2 <= qJd"] = q * J * dB - twoP2
    # Wuerfel: X = |K n c|, Y = |S n c|; Summe_c X Y = q B (T3 K_B S_B + x_{q-1}) usw. (Einheiten B)
    XX = q * (T3 * KB * KB + eK[q - 1])
    XY = q * (T3 * KB * SB + x[q - 1])
    YY = q * (T3 * SB * SB + eS[q - 1])
    X1, Y1, N1 = T3 * KB, T3 * SB, Fr(T3, q)          # Summe_c X, Summe_c Y, Zahl der Wuerfel (alle / B)
    q3 = q ** 2
    extra["Wuerfel X(q-X)"] = q * X1 - XX
    extra["Wuerfel (q-X)(Y-q) = Summe u k"] = q * Y1 - q * q * N1 - XY + q * X1
    extra["Wuerfel X(Y-q) = Summe |K n c| k"] = XY - q * X1
    extra["Wuerfel (Y-q)(q^2-Y)"] = (q3 + q) * Y1 - YY - q * q3 * N1
    extra["Wuerfel (q-X)(q^2-Y)"] = q * q3 * N1 - q * Y1 - q3 * X1 + XY
    extra["Wuerfel X(q^2-Y)"] = q3 * X1 - XY
    extra["F4: 5 P_KR + (6/q) Summe uk - (q-1)B"] = Fr(6, q) * sum_uk_B - (q - 1)
    if verbose:
        print(f"q={q} C={C} eps={eps} alpha={alpha} eta={eta}: "
              f"{'alle Bedingungen (a)-(c) erfuellt' if not fails else 'VERLETZT: ' + ', '.join(fails[:6])}")
        print(f"    L/B={float(L):.4f} (Neon: (1+eta)2(1-eps)/eps - C/2 + O(C/q) = {float((1 + eta) * 2 * (1 - eps) / eps - Fr(C, 2)):.4f})"
              f" | S2-Schwelle asymptotisch {float(LS2):.4f}, exakt A_S >= {float(s2_rand):.4f} gegen A_S={float(AS_exact):.4f}"
              f" (Faktor {float(AS_exact / s2_rand):.4f})")
        print(f"    gewichteter Defekt {float(wd):.2f} | (KD) q/(2C)={q / (2 * C):.1f} | (KD*) q/C={q / C:.1f}"
              f" | F4c (3/2)(q-4)/C={1.5 * (q - 4) / C:.1f} -> Zeuge liegt ueber F4c: {wd >= Fr(3, 2) * (q - 4) / C}")
        print("    Zusatz: " + "; ".join(f"{k}: {'ok' if v >= 0 else 'VERLETZT'} ({float(v):.4g})" for k, v in extra.items()))
    return fails, extra


def main():
    print("Satz S3: Zeuge exakt (Brueche, ganzzahlige Krawtchouk-Werte)")
    allfails = 0
    for q, C, eps, alpha, eta in ((2048, 5, Fr(1, 20), Fr(3, 10), Fr(1, 20)),
                                  (512, 5, Fr(1, 20), Fr(3, 10), Fr(1, 20)),
                                  (1024, 5, Fr(1, 50), Fr(3, 10), Fr(1, 20)),
                                  (2048, 5, Fr(1, 100), Fr(3, 10), Fr(1, 20))):
        f, _ = pruefe(q, C, eps, alpha, eta)
        if (q, eps) == (2048, Fr(1, 20)):
            allfails += len(f)
    print("Neons weitere Kontrolllaeufe (q=512, 1024, 2048) nennen kein eta. Exakte S2-Schwelle fuer eta "
          "(A_S >= A_KS^2/A_K) und Lauf mit eta = 1/5:")
    for q, eps in ((512, Fr(1, 20)), (1024, Fr(1, 50)), (2048, Fr(1, 100))):
        z = zeuge(q, 5, eps, Fr(3, 10), Fr(1, 20))
        AKS = 2 * (q - 1) * z["KB"] + q * (q + 1) * z["KB"] * z["dB"]
        thr = AKS * AKS / z["AK"]
        AS0 = 4 * (1 - eps) / eps
        print(f"    q={q} eps={eps}: eta muss groesser sein als {float(thr / AS0 - 1):.4f}")
        f, _ = pruefe(q, 5, eps, Fr(3, 10), Fr(1, 5))
        allfails += len(f)
    print("Kleinstes q (Zweierpotenzen) mit erfuelltem Zeugen, C=5, alpha=3/10, eta=1/20:")
    for eps in (Fr(1, 10), Fr(1, 20)):
        res = []
        for q in (16, 32, 64, 128, 256, 512):
            f, _ = pruefe(q, 5, eps, Fr(3, 10), Fr(1, 20), verbose=False)
            res.append(f"q={q}: {'ok' if not f else f[0]}")
        print(f"    eps={eps}: " + " | ".join(res))
    print("Kleines C (Satz S3 verlangt nur C > 0):")
    for C in (Fr(3, 2), 2, Fr(5, 2)):
        pruefe(1024, C, Fr(1, 20), Fr(3, 10), Fr(1, 20))
    print("Krawtchouk-Schranke |K_i(w)|/K_i(0) <= 34/(q-1)^3 (3 <= i <= q+2, w = q-1..q+2):")
    worst = Fr(0)
    for q in range(9, 201):
        n = q + 2
        for i in range(3, n + 1):
            K0 = comb(n, i) * (q - 1) ** i
            for w in range(q - 1, q + 3):
                kv = abs(kraw(n, q, i, w)) * (q - 1) ** 3
                if kv * worst.denominator > worst.numerator * K0:
                    worst, arg = Fr(kv, K0), (q, i, w)
    print(f"    max (q-1)^3 |K_i(w)|/K_i(0) = {float(worst):.4f} bei (q,i,w)={arg}; Schranke 34 {'haelt' if worst <= 34 else 'FALSCH'}")
    print(f"Verletzungen im Lauf mit Neons Parametern (q=2048, eps=1/20, eta=1/20) und in den drei Laeufen mit eta=1/5: {allfails}")


if __name__ == "__main__":
    main()
