"""Satz 5 (d <= 2): explizite Schwellen.  Reine Formelrechnung.

Bedingungen bei gegebenem t (n(t) >= t+1, t <= p-2), |S| <= p + 2d:
 (a) 3t >= p + 2d, t + 1 > 2d                        (Astra §4, Matroidschritt)
 (b) Rang 3: s3 = min s mit C(s+3,3) - C(s-1,3) > p+2;  t >= 2 s3 + 2, p > 2 s3 + 3
 (c) Rang 2: s2 = min s mit C(s+2,2) > p+2;            t >= 4 s2,     p > 4 s2 + 2
 (d) Astra §5 (Ebene): p >= 4d + 33 und p + 2d <= s((p+1)/2 - 2s) fuer 3 <= s <= smax,
     smax = min s mit C(s+2,2) > p + 2d."""
from math import comb


def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))


def s3(p):
    s = 0
    while comb(s + 3, 3) - (comb(s - 1, 3) if s >= 4 else 0) <= p + 2:
        s += 1
    return s


def s2(p):
    s = 0
    while comb(s + 2, 2) <= p + 2:
        s += 1
    return s


def plane_ok(p, d):
    if p < 4 * d + 33:
        return False
    smax = 0
    while comb(smax + 2, 2) <= p + 2 * d:
        smax += 1
    tE = (p + 1) / 2
    return all(p + 2 * d <= s * (tE - 2 * s) for s in range(3, smax + 1))


def conditions(p, t, d):
    a = 3 * t >= p + 2 * d and t + 1 > 2 * d and t <= p - 2
    b = t >= 2 * s3(p) + 2 and p > 2 * s3(p) + 3
    c = t >= 4 * s2(p) and p > 4 * s2(p) + 2
    e = plane_ok(p, d)
    return a, b, c, e


def t0(p, d):
    return max(-(-(p + 2 * d) // 3), 2 * s3(p) + 2, 4 * s2(p), 2 * d)


def main():
    d = 2
    print("Satz 5, d <= 2 (gerechnet mit d = 2)")
    print("  p   s3 s2 | t0(p) = max(ceil((p+4)/3), 2 s3 + 2, 4 s2) | (1,t,t^3): t=(p-3)/2 a b c e")
    first_gen = first_cub = None
    for p in range(11, 400):
        if not is_prime(p):
            continue
        tt = t0(p, d)
        gen = all(conditions(p, tt, d)) and tt <= p - 2
        tc = (p - 3) // 2
        cub = conditions(p, tc, d)
        if first_gen is None and gen:
            first_gen = p
        if first_cub is None and all(cub):
            first_cub = p
        if p in (11, 13, 17, 29, 41, 61, 101, 127, 131, 137, 139, 149, 151, 157, 199, 293, 307, 397):
            print(f"  {p:3d} {s3(p):2d} {s2(p):2d} | {tt:3d} (zulaessig: {gen}) | "
                  + " ".join(str(int(x)) for x in cub))
    # Stabilitaet: ab first_* alle Primzahlen bis 5000
    ok_gen = all(all(conditions(p, t0(p, d), d)) and t0(p, d) <= p - 2
                 for p in range(first_gen, 5000) if is_prime(p))
    ok_cub = all(all(conditions(p, (p - 3) // 2, d)) for p in range(first_cub, 5000) if is_prime(p))
    print(f"kleinstes p (allgemein, t = t0(p)): {first_gen}; danach durchgehend bis 5000: {ok_gen}")
    print(f"kleinstes p fuer (1,t,t^3) mit t = (p-3)/2: {first_cub}; danach durchgehend bis 5000: {ok_cub}")
    last = max(p for p in range(11, 20000) if is_prime(p) and t0(p, d) != -(-(p + 4) // 3))
    print(f"t0(p) = ceil((p+4)/3) fuer alle Primzahlen p > {last} (gerechnet bis 20000)")
    print("t0(p)/p fuer p = 1009, 10007, 100003:",
          [round(t0(p, d) / p, 4) for p in (1009, 10007, 100003)])


if __name__ == "__main__":
    main()
