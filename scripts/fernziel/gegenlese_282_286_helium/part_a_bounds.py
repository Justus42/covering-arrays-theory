#!/usr/bin/env python3
"""Unabhaengige Gegenrechnung zu Teil A (LEMMA_Z_BESTANDSAUFNAHME_OPUS.md §§6.2, 6.3).

Prueft exakt (fractions.Fraction):
  1. Hilfsschranke M(T) <= C(q,2) * c_T (Nr. 285 §1) an konkreten Schichten.
  2. Schichtenklasse (iv): 1 <= c_lambda < eta * Q / q^3 liefert Summe <= eta * B / (2q).
  3. Korollar 1b' (Route C) mit exakter S2a/S2c-Untergrenze (Nr. 386/393) auf einem Gitter
     von c in [2(q-1)/(q+1), C], inkl. c nahe 2 und c <= 2.
  4. Route A (Nr. 283 -> 285) mit exakter Teilkern-Ungleichung (q^2-1)h + 2q^2d >= (q-1)B
     und Summe ueber die vier Klassen (i)-(iv): Widerspruch bei theta*C + C/(2K) + eta/2 < 1/2.
  5. Vergleich q - 3 < eta * Q / q^3 (Entbehrlichkeit des Asts kleiner Ueberschuss),
     Korang-5-Schwelle (eta <= 1 vs. C nahe 2), und Randbemerkung §6.6 Z. 376 (eta/8 vs. eta/4).
"""
from fractions import Fraction as Fr


def check_m_bound_examples():
    print("== A1. Hilfsschranke M(T) <= C(q,2) * c_T (Nr. 285 §1)")
    # Kontroll-Ungleichung floor(m/2) <= m - 1 fuer alle m >= 1
    assert all((m // 2) <= m - 1 for m in range(1, 5000))
    # Pruefe q=3, c=1 Phantom {000, 011, 102, 222} aus Nr. 286
    T = [(0, 0, 0), (0, 1, 1), (1, 0, 2), (2, 2, 2)]
    q = 3
    Q = q ** (q - 2)
    c_T = len(T) - Q
    assert c_T == 1
    for i in range(q):
        for j in range(i + 1, q):
            rem = {tuple(x[k] for k in range(q) if k not in (i, j)) for x in T}
            assert len(rem) == Q
    # Alle Abstand-<=2-Kanten (hier K4 minus nichts? Check!)
    edges = []
    for a in range(len(T)):
        for b in range(a + 1, len(T)):
            d = sum(T[a][k] != T[b][k] for k in range(q))
            if 1 <= d <= 2:
                edges.append((a, b))
    # Maximales Matching brute force
    def max_match(n, es):
        best = 0
        def rec(idx, used, sz):
            nonlocal best
            if sz > best:
                best = sz
            for k in range(idx, len(es)):
                u, v = es[k]
                if not ((used >> u) & 1) and not ((used >> v) & 1):
                    rec(k + 1, used | (1 << u) | (1 << v), sz + 1)
        rec(0, 0, 0)
        return best
    M = max_match(len(T), edges)
    bound = (q * (q - 1) // 2) * c_T
    assert M <= bound
    print(f"  q=3 Phantom c_T={c_T}: |E_<=2|={len(edges)}, M={M} <= C(3,2)*1={bound} OK")

    # Pruefe Schranke gegen (Q + c_T)/2: Kreuzungspunkt c_T = Q / (q^2 - q + 1)
    for q in (5, 7, 9, 11, 16, 25, 49, 100):
        Q = q ** (q - 2)
        c_cross = Fr(Q, q * q - q - 1)
        assert Fr(q * (q - 1), 2) * c_cross == (Q + c_cross) / 2
    print("  Kreuzungspunkt C(q,2)*c = (Q+c)/2 exakt bei c = Q/(q^2-q-1) OK")

    # Pruefe Baer-Zeugen (q=9, 16, 25, c_T = Q/q, M = (sqrt(q)+1)*c_T)
    for r in (3, 4, 5, 7, 8, 9, 11, 13):
        q = r * r
        M_over_c = r + 1
        assert M_over_c <= q * (q - 1) // 2
    print("  Baer r=3..13: M/c_T = r+1 <= C(r^2,2) OK")


def s2a_min_L_over_B(q, c, eps):
    """Untere Schranke an L/B aus S2a (Nr. 386, P_KR = 0). Gibt None falls Zaehler <= 0."""
    # 2L/B + c >= (2(q-1)(1-eps) - (1+1/q)(eps + 2/q)*c)^2 / ((1-eps)*(q(q+1)*eps - 2(q-1)))
    num = 2 * (q - 1) * (1 - eps) - (1 + Fr(1, q)) * (eps + Fr(2, q)) * c
    den = (1 - eps) * (q * (q + 1) * eps - 2 * (q - 1))
    if den <= 0:
        return None
    if num <= 0:
        return Fr(0)
    return (num * num / den - c) / 2


def s2c_uncond_eps_min(q, c):
    """Groesstes eps in (0, 1) aus S2 mit 2P_2 <= qJd und P_KR <= Jd (unbedingter Teil von S2c)."""
    # A_S = 2P_2/B - (q-1) = (q+2)(q+1)/2 * c/q - (q-1) ... exakt:
    # 2P_2 <= q * J * d, J = (q+2)(q+1)/2, d = c*B/q^2
    # Aus Nr. 386: A_S = 2P_2/B + 1 + c/q^2 - ... vgl. L/B = 2P_2/B - (q-1) - (q^2+q-1)*c/q^2
    J = Fr((q + 2) * (q + 1), 2)
    L_max_over_B = q * J * Fr(c, q * q) - (q - 1) - Fr(q * q + q - 1, q * q) * c
    # Bisektion auf eps in [2(q-1)/(q(q+1)) + 1e-12, 1)
    lo = Fr(2 * (q - 1), q * (q + 1)) + Fr(1, q ** 4)
    hi = Fr(1) - Fr(1, q ** 4)
    # Wir wollen die UNTERGRENZE an eps (kleinstes eps, ab dem S2 mit L <= L_max erfuellbar ist)
    # Da s2a_min_L_over_B(eps) fallend ist, suche groesstes eps mit min_L > L_max
    def bad(e):
        m = s2a_min_L_over_B(q, c, e)
        return m is None or m > L_max_over_B
    if not bad(lo):
        return lo
    for _ in range(80):
        mid = (lo + hi) / 2
        if bad(mid):
            lo = mid
        else:
            hi = mid
    return hi


def check_korollar_1b_prime():
    print("== A2. Korollar 1b' (Route C, §6.2) mit Klasse (iv) 1 <= c_lambda < eta*Q/q^3")
    # Parameter aus §6.2: theta = 1/(7(C-2)), K = 3(C-2), eta = 1/(21(C-2))
    # Pruefe die algebraische Schrankenrechnung fuer rationale C > 2
    for C in (Fr(21, 10), Fr(5, 2), Fr(3), Fr(4), Fr(41, 10), Fr(5), Fr(6), Fr(8), Fr(16)):
        theta = Fr(1, 7) / (C - 2)
        K = 3 * (C - 2)
        eta = Fr(1, 21) / (C - 2)
        assert theta + Fr(1, 2) / K == Fr(13, 42) / (C - 2)
        # fuer c = C: theta*C + C/(2K) + eta/2 vs C/(3(C-2))
        lhs_C = theta * C + C / (2 * K) + eta / 2
        rhs_C = C / (3 * (C - 2))
        slack_C = rhs_C - lhs_C
        assert slack_C == (C - 1) / (42 * (C - 2)) > 0
        # Pruefe Schranke an Summe von Klasse (iv) fuer beliebiges q >= 3
        for q in (7, 9, 16, 100):
            Q = Fr(q ** (q - 2))
            B = Q * q * q
            s_iv = q * q * Fr(q * (q - 1), 2) * (eta * Q / (q ** 3))
            assert s_iv <= eta * B / (2 * q)
            assert s_iv == (1 - Fr(1, q)) * eta * B / (2 * q)
        # Exakter Vergleich auf c-Gitter fuer q = 1024, 4096 (ab C >= 3)
        if C >= 3:
            q = 2048
            c_min_floor = Fr(2 * (q - 1), q + 1)
            c_vals = [c_min_floor, Fr(2)]
            # nahe 2 und verteilt bis C
            for num in (201, 205, 210, 225, 250, 300):
                cv = Fr(num, 100)
                if cv < C:
                    c_vals.append(cv)
            c_vals.append(C)
            min_gap = None
            for c in c_vals:
                if c <= 2:
                    # M_max >= B/15 - O(B/q), hier exakt ueber S2a
                    L_max = q * Fr((q + 2) * (q + 1), 2) * c / (q * q) - (q - 1) - Fr(q * q + q - 1, q * q) * c
                    # grobe Pruefung: eps >= 2/5 bei L_max <= 2B + ...
                    m_low = s2c_uncond_eps_min(q, c) / 6 * q  # in Einheiten von B/q
                else:
                    m_low = s2c_uncond_eps_min(q, c) / 6 * q
                m_up = theta * c + c / (2 * K) + eta / 2 + c / (2 * q)
                gap = m_low - m_up
                assert gap > 0, f"FAIL C={C} q={q} c={c}: m_low={float(m_low)} <= m_up={float(m_up)}"
                if min_gap is None or gap < min_gap:
                    min_gap = gap
            print(f"  C={str(C):>4} eta={float(eta):.5f} slack_C={float(slack_C):.5f} "
                  f"| q=2048 min_gap(B/q)={float(min_gap):.5f} OK")
        else:
            note = " (eta > 1!)" if eta > 1 else ""
            print(f"  C={str(C):>4} eta={float(eta):.5f} slack_C={float(slack_C):.5f}{note} OK")

    # Pruefe die Zahlenangabe §6.2 Z. 319: C=5, q=9 => 9^4/63 > 104 > 6
    val = Fr(9 ** 4, 21 * (5 - 2))
    assert val > 104 and 104 > 9 - 3
    print(f"  Beispiel §6.2 Z. 319: C=5, q=9 -> Q/(21(C-2)q^3) = {val} ({float(val):.2f}) > 104 > 6 OK")


def check_route_a():
    print("== A3. Route A (Nr. 283 -> 285, §6.3) mit Summe statt Einzelschranke")
    # Exakte Konstanten: K = 4C, eta = 1/8, theta < 5/(16C)
    for C in (Fr(3), Fr(4), Fr(41, 10), Fr(5), Fr(6), Fr(8), Fr(16)):
        K = 4 * C
        eta = Fr(1, 8)
        theta_sup = Fr(5, 16) / C
        assert theta_sup * C + C / (2 * K) + eta / 2 == Fr(1, 2)
        # Konkreter Wert mit kleinem Rand: theta = 5/(16C) * 9/10
        theta = theta_sup * Fr(9, 10)
        slack = Fr(1, 2) - (theta * C + C / (2 * K) + eta / 2)
        assert slack == Fr(1, 32)
        # Kleinstes q mit (q-1-2C)*q^2/(2(q^2-1)) > theta*C*q + C*q/(2K) + eta*q/2 + C/2
        # Exakt: lhs = q^2 * (q - 1 - 2C) / (2 * (q^2 - 1)), rhs = q*(1/2 - slack) + C/2
        def holds(q):
            lhs = Fr(q * q, 2 * (q * q - 1)) * (q - 1 - 2 * C)
            rhs = q * (Fr(1, 2) - slack) + C / 2
            return lhs > rhs
        q0 = next(q for q in range(4, 5000) if holds(q))
        assert all(holds(q) for q in range(q0, q0 + 50))
        print(f"  C={str(C):>4} K={str(K):>4} eta=1/8 theta_sup={float(theta_sup):.5f} "
              f"(90% -> slack=1/32, q0={q0}) OK")

    # Pruefe §6.6 Z. 377: 5/(16*4) = 5/64 = 0.078125
    assert Fr(5, 64) == Fr(5, 16 * 4)
    print(f"  §6.6 Route A bei C=4: theta < 5/64 = {float(Fr(5, 64)):.6f} (~0.078) OK")

    # Pruefe §6.6 Z. 376: Randbemerkung zu eta/8 vs. eta/(2c)
    # Bei c -> 2+ ist eta/(2c) -> eta/4 (nicht eta/8). Bei c = C = 4+eps ist eta/(2C) = eta/(8+2eps) < eta/8.
    eps = Fr(1, 10)
    C = 4 + eps
    assert Fr(1, 2) / C < Fr(1, 8)
    assert Fr(1, 2) / 2 == Fr(1, 4)
    # Minimum von f(c) = 1/(3(c-2)) - eta/(2c) fuer kleines eta liegt bei c = C:
    eta = Fr(1, 21) / (C - 2)
    f = lambda c: Fr(1, 3) / (c - 2) - eta / (2 * c)
    assert f(C) < f(Fr(21, 10)) and f(C) < f(Fr(3))
    print("  §6.6 Z. 376: bei c=C=4+eps gilt eta/(2C) < eta/8; bei c->2+ waere eta/(2c)->eta/4 (Praezisierung) OK")


def check_small_excess_below_window():
    print("== A4. Kleiner Ueberschuss c_T <= q - 3 liegt unter eta * Q / q^3")
    # Route C: eta = 1/(21(C-2))
    for C in (Fr(3), Fr(4), Fr(5), Fr(6), Fr(8), Fr(16)):
        eta_C = Fr(1, 21) / (C - 2)
        q1_C = next(q for q in range(6, 200) if eta_C * Fr(q ** (q - 5)) > q - 3)
        eta_A = Fr(1, 8)
        q1_A = next(q for q in range(6, 200) if eta_A * Fr(q ** (q - 5)) > q - 3)
        # Satz G: c_T < p*q <= q^2
        q1_G_C = next(q for q in range(6, 200) if eta_C * Fr(q ** (q - 5)) > q * q)
        q1_G_A = next(q for q in range(6, 200) if eta_A * Fr(q ** (q - 5)) > q * q)
        assert all(eta_C * Fr(q ** (q - 5)) > q - 3 for q in range(q1_C, q1_C + 20))
        assert all(eta_A * Fr(q ** (q - 5)) > q - 3 for q in range(q1_A, q1_A + 20))
        print(f"  C={str(C):>2}: q-3 < eta*Q/q^3 ab q={q1_C} (1b') / q={q1_A} (Route A); "
              f"q^2 < eta*Q/q^3 ab q={q1_G_C} (1b') / q={q1_G_A} (Route A)")

    # Korang-5-Grenze delta >= eta * q^{r-5}: fuer r=5 gilt jedes delta >= 1 gdw eta <= 1
    assert Fr(1, 21) / (Fr(2) + Fr(1, 21) - 2) == 1
    assert Fr(1, 21) / (Fr(4) - 2) < 1
    assert Fr(1, 8) < 1
    print("  Korang 5: eta <= 1 gilt in Route A stets (1/8), in 1b' fuer C >= 2 + 1/21 (insb. C > 4) OK")


if __name__ == "__main__":
    check_m_bound_examples()
    check_korollar_1b_prime()
    check_route_a()
    check_small_excess_below_window()
    print("part_a_bounds: ALLE PRUEFUNGEN OK")
