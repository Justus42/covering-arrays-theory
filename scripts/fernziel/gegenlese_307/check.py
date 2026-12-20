#!/usr/bin/env python3
"""Pruefer zur Abnahme der Gegenlese Nr. 307 (Nachtrag 114). Nur Standardbibliothek, exakt in Q.

A: Dots Zusatzpruefer zu K2 (neun quadratische Polynome), aus R3_TQ_GEGENLESE_307_DOT.md.
B: eigene Kontrolle: die echten Koeffizienten gamma_r, gamma_a aus Satz 2b fuer alle k und q0 <= q <= QMAX.
C: K2: Neons faktorisierte Ableitung gegen die richtige; Nullstelle alpha*.
D: K6: Schranke c/Q >= (1-rho^2) a(1-a) aus a(1-b) <= rho^2 (1-a) b mit b = a + c/Q.
E: Konstanten aus Nr. 302, Korollar 4, gegen die Schwelle K < kappa^2/32 aus Nr. 307 Par. 6.2.
"""
from fractions import Fraction as F

QMAX = 1500


def b(x):
    return F(x) * (x - 1) / 2


def coefficients_at(q, z, lam):
    return (
        lam * b(q - z) - z * (q - z) - b(z),
        b(q - z - 1) - lam * (q - z - 1) - lam * b(z + 1),
        b(q - z - 2) - lam * b(z + 2),
    )


CONF = [
    (F(1, 4), F(3, 2), 16, 6),
    (F(1, 3), F(7, 4), 40, 9),
    (F(2, 5), F(19, 10), 200, 34),
]

print("A: Dots Polynompruefung")
for q in (42, 45):
    assert min(coefficients_at(q, q // 3, F(2))) < b(q) / 9
for alpha, lam, q0, C in CONF:
    for j in range(3):
        v0, v1, v2 = [coefficients_at(q, alpha * q, lam)[j] - b(q) / C for q in range(q0, q0 + 3)]
        a2 = (v2 - 2 * v1 + v0) / 2
        a1 = v1 - v0 - a2
        assert min(v0, a1, a2) > 0
    print(f"  alpha={alpha} lam={lam} q0={q0} C={C}: OK")


def true_min_ok(q, alpha, lam, C):
    """min ueber alle k von gamma_r, gamma_a mindestens b(q)/C, ganzzahlig nach Skalierung."""
    R0 = (alpha.numerator * q) // alpha.denominator
    n, d = lam.numerator, lam.denominator
    need = d * q * (q - 1)  # 2*d*b(q); Bedingung C*gamma*2d >= need
    for k in range(R0 + 1):
        g = n * (q - k) * (q - k - 1) - 2 * d * k * (q - k) - d * k * (k - 1)
        if C * g < need:
            return False
    for k in range(R0 + 3):
        g = d * (q - k) * (q - k - 1)
        if 1 <= k <= R0 + 1:
            g -= 2 * n * (q - k)
        if k >= 2:
            g -= n * k * (k - 1)
        if C * g < need:
            return False
    return True


print(f"B: echte Koeffizienten, alle k, q0 <= q <= {QMAX}")
for alpha, lam, q0, C in CONF:
    bad = [q for q in range(q0, QMAX + 1) if not true_min_ok(q, alpha, lam, C)]
    print(f"  alpha={alpha} lam={lam} C={C}: Fehlstellen {bad}")
    assert not bad
bad = [q for q in range(40, QMAX + 1) if not true_min_ok(q, F(1, 3), F(2), 9)]
print(f"  Neons Wahl alpha=1/3 lam=2 C=9 ab q=40: Fehlstellen {bad}")

print("C: Ableitung und Nullstelle")


def p(x):
    return 2 * x**4 - 6 * x**3 + 6 * x**2 - 4 * x + 1


def dp(x):
    return 8 * x**3 - 18 * x**2 + 12 * x - 4


def dp_neon(x):
    return -2 * (1 - 2 * x) * (2 * x**2 - 3 * x + 2)


print(f"  p'(1/4) = {dp(F(1,4))}, Neons Faktorisierung dort = {dp_neon(F(1,4))}")
assert dp(F(1, 4)) != dp_neon(F(1, 4))
for x in (F(1, 10), F(1, 4), F(2, 5)):
    assert p(x) == (1 - x) ** 4 - x**2 * (2 * x - x**2)
lo, hi = F(0), F(1, 2)
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if p(mid) > 0 else (lo, mid)
print(f"  alpha* = {float(lo):.10f}")

print("D: K6-Schranke auf rationalem Gitter")
cnt = 0
for r in range(0, 20):
    rho2 = F(r, 20) ** 2
    for i in range(0, 41):
        a = F(i, 40)
        for j in range(i, 41):
            be = F(j, 40)
            if a * (1 - be) <= rho2 * (1 - a) * be:
                assert be - a >= (1 - rho2) * a * (1 - a)
                cnt += 1
print(f"  {cnt} zulaessige Tripel, keine Verletzung")

print("E: Nr. 302 Kor. 4 gegen K < kappa^2/32")
# K = 4C/mu, kappa = mu^2/(8C): K < kappa^2/32  <=>  8192 C^3 < mu^5.  mu < 1/(16 t).
for t in (1, 2, 10):
    mu = F(1, 16 * t)
    c_max = float(mu**5 / 8192) ** (1 / 3)
    print(f"  t={t}: nur moeglich fuer C < {c_max:.3e}")
assert F(1, 16) ** 5 / 8192 == F(1, 2**11) ** 3
print("ALLES OK")
