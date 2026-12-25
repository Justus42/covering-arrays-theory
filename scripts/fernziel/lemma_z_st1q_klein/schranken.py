"""Satz S volldimensional: Schranken (S1), (S2) alt und (S2*) neu, exakt in Bruechen.

Bezeichnungen wie im Bericht LEMMA_Z_ST1Q_KLEIN_OPUS.md, Abschnitt 2.
n Spalten (Hauptfall n = q), c = Ueberschuss, rho = |C0 \\ T|.
  (S1)  (rho + c)(rho + n - 2) >= rho * C(n,2)
  (S2)  g(n - (rho+c)/rho) <= rho + c,  g(x) = x(x-1)/2   [Nr. 392, sofern (rho+c)/rho <= n - 1/2]
  (S2*) rho * f(min((rho+c)/rho, n - 3/2)) <= (rho + c) * min(rho, C(n,2)),
        f(a) = a + (n-a)(n-a-1)/2                        [neu, Zeugenzaehlung Lemma W]
Ausgabe: kleinstes rho >= 1, das die jeweiligen Ungleichungen erfuellt, und Kontrollen.
"""
from fractions import Fraction as Fr
from math import comb, isqrt


def s1(n, c, r):
    return (r + c) * (r + n - 2) >= r * comb(n, 2)


def s2_alt(n, c, r):
    a = Fr(r + c, r)
    if a > Fr(2 * n - 1, 2):
        return True  # (S2) macht dann keine Aussage
    x = n - a
    return x * (x - 1) / 2 <= r + c


def f(n, a):
    return a + (n - a) * (n - a - 1) / 2


def s2_neu(n, c, r):
    a = min(Fr(r + c, r), Fr(2 * n - 3, 2))
    return r * f(n, a) <= (r + c) * min(r, comb(n, 2))


def rho_min(n, c, tests, cap=None):
    cap = cap or comb(n, 2) + 5
    for r in range(1, cap + 1):
        if all(t(n, c, r) for t in tests):
            return r
    return None


def rho_plus(n, c):
    """groessere Wurzel von (S1): rho^2 - B rho + D >= 0, als (B, D, ceil)."""
    B = comb(n, 2) - (n - 2) - c
    D = c * (n - 2)
    disc = B * B - 4 * D
    if disc < 0:
        return B, D, None
    s = isqrt(disc)
    # kleinste ganze Zahl r mit r >= (B + sqrt(disc))/2
    r = (B + s) // 2
    while not (2 * r - B >= 0 and (2 * r - B) ** 2 >= disc):
        r += 1
    return B, D, r


def main():
    print("== Satz S volldimensional: kleinstes rho >= 1 (rho* alt: S1+S2, rho* neu: S1+S2*) ==")
    for n in (5, 7, 8, 9, 11, 13, 17, 31, 101):
        alt = [rho_min(n, c, (s1, s2_alt)) for c in range(1, 7)]
        neu = [rho_min(n, c, (s1, s2_neu)) for c in range(1, 7)]
        rand = [(c, rho_min(n, c, (s1, s2_neu))) for c in (n - 3, n - 2, n - 1) if c >= 1]
        print(f"n={n:3d}  alt c=1..6: {alt}")
        print(f"       neu c=1..6: {neu}   Rand (c, rho*): {rand}")

    print("== Kontrolle K1: 4 <= n <= 2000, 0 <= c <= n-3: Diskriminante >= 0, untere Wurzel < 4,")
    print("   (S2*) verletzt fuer jedes rho in {1,2,3} unterhalb der oberen Wurzel, rho_plus > (n-4)(n+1)/2 - c ==")
    bad = 0; pairs = 0
    for n in range(4, 2001):
        for c in range(0, n - 2):
            pairs += 1
            B, D, rp = rho_plus(n, c)
            disc = B * B - 4 * D
            ok = disc >= 0 and (B < 8 or (B - 8) ** 2 < disc)
            for r in (1, 2, 3):
                if r < rp and s1(n, c, r) and s2_neu(n, c, r):
                    ok = False
            ok = ok and 2 * rp > (n - 4) * (n + 1) - 2 * c
            if not ok:
                bad += 1
                print("  VERLETZT", n, c)
    print(f"  Paare geprueft: {pairs}, Verletzungen: {bad}")
    print("== Kontrolle K1b: 4 <= n <= 40, 1 <= c <= n-3: kleinstes rho mit (S1),(S2*) ist >= ceil(rho_plus) ==")
    more = 0
    for n in range(4, 41):
        for c in range(1, n - 2):
            rn = rho_min(n, c, (s1, s2_neu)); rp = rho_plus(n, c)[2]
            assert rn >= rp, (n, c, rn, rp)
            more += rn > rp
    print(f"  ok; in {more} Faellen schneidet (S2*) zusaetzlich die ganzzahlige obere Wurzel ab (rho* = rho_plus + 1)")

    print("== Kontrolle K2: c = n-2 laesst rho = 1 zu (Achsenstern, Schwelle scharf), c = n-3 nicht ==")
    for n in range(4, 61):
        assert s1(n, n - 2, 1) and s2_neu(n, n - 2, 1), n
        assert not (s1(n, n - 3, 1) and s2_neu(n, n - 3, 1)), n
    print("  n = 4..60: ok")

    print("== Kontrolle K3: Lemma W, ganzzahlig: min_a (a + C(n-a,2)) = n - 1 ==")
    for n in range(3, 200):
        assert min(a + comb(n - a, 2) for a in range(0, n + 1)) == n - 1
    print("  n = 3..199: ok")

    print("== Asymptotik: rho*_neu(n, c) - (n^2/2 - 3n/2 - c) fuer c = 1, n/2, n-3 ==")
    for n in (31, 101, 401, 1001):
        row = []
        for c in (1, n // 2, n - 3):
            rn = rho_plus(n, c)[2]
            row.append((c, rn, str(Fr(rn) - (Fr(n * n, 2) - Fr(3 * n, 2) - c))))
        print(f"  n={n}: {row}")


if __name__ == "__main__":
    main()
