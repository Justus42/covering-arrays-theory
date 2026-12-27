"""Lemma 4 (ternaeres Verschwinden) und Faktor F6 zu (1,t,t^3).

(a) Fuer K und eine W-Schicht W: t* = groesstes t <= p-2 mit n(t) >= t+1.
    Geprueft: e_j(u(W)) = 0 fuer alle u in F_p^3 und d < j <= t*, sowie (1) fuer n <= t*
    (Potenzsummen ueber W gegen Potenzsummen der Wurzeln von G, ueber Newton).
    Ein Polynom vom Grad < p je Variable, das auf F_p^3 verschwindet, ist null.
(b) Gegenbeispiel aus Satz 3: Voraussetzung verletzt, e_3 verschwindet nicht.
(c) F6(T,u) zerfaellt an jeder Sekantennormalen von (1,t,t^3) ueber F_p, aber nicht auf
    jedem Buendel.  Python 3, Standardbibliothek."""
import itertools
import random
from gemein import norm, cross, dot, secant_data, check_B, check_G, all_points
import gegenbeispiel


def esym(vals, jmax, p):
    e = [1] + [0] * jmax
    for v in vals:
        for j in range(jmax, 0, -1):
            e[j] = (e[j] + e[j - 1] * v) % p
    return e


def tstar(m, p):
    best = None
    for t in range(1, p - 1):
        if sum(1 for mk in m if mk > t) >= t + 1:
            best = t
    return best


def check_lemma4(K, W, d, p):
    m, secs, s, Z = secant_data(K, p)
    t = tstar(m, p)
    if t is None or t <= d:
        return t, None, None
    ok_e = ok_1 = True
    for u in itertools.product(range(p), repeat=3):
        vals = [dot(u, w, p) for w in W]
        e = esym(vals, t, p)
        if any(e[j] for j in range(d + 1, t + 1)):
            ok_e = False
        # Newton fuer die Wurzeln von G (e_1..e_d) und fuer W
        pw = [sum(pow(v, n, p) for v in vals) % p for n in range(t + 1)]
        ps = [d % p]
        for n in range(1, t + 1):
            acc = 0
            for i in range(1, min(n - 1, d) + 1):
                acc += (-1) ** (i - 1) * e[i] * ps[n - i]
            if n <= d:
                acc += (-1) ** (n - 1) * n * e[n]
            ps.append(acc % p)
        if pw != ps:
            ok_1 = False
    return t, ok_e, ok_1


def line_plus(K, p, d, rng):
    m, secs, s, Z = secant_data(K, p)
    z0 = Z[0]
    g = [tuple(c * x % p for x in z0) for c in range(p)]
    while True:
        extra = [tuple(rng.randrange(p) for _ in range(3)) for _ in range(d)]
        W = g + extra
        if len(set(W)) == p + d and check_G(W, K, p) and check_B(W, secs, p):
            return W


def f6_check(p):
    K = [(1, t, pow(t, 3, p)) for t in range(p)]
    m, secs, s, Z = secant_data(K, p)
    def F6(T, u):
        u1, u2, u3 = u
        return (T ** 6 + 6 * u2 * u3 * T ** 4 + 9 * u2 ** 2 * u3 ** 2 * T ** 2
                + 4 * u2 ** 3 * u3 ** 3 + 27 * u1 ** 2 * u3 ** 4) % p
    def nroots_mult(u):
        # Vielfachheiten ueber wiederholtes Teilen (Grad 6)
        coeffs = [27 * u[0] ** 2 * u[2] ** 4 + 4 * u[1] ** 3 * u[2] ** 3, 0,
                  9 * u[1] ** 2 * u[2] ** 2, 0, 6 * u[1] * u[2], 0, 1]
        coeffs = [c % p for c in coeffs]
        cnt = 0
        for r in range(p):
            while len(coeffs) > 1:
                # Horner-Division durch (T - r)
                q = [0] * (len(coeffs) - 1)
                acc = 0
                for i in range(len(coeffs) - 1, -1, -1):
                    acc = (acc * r + coeffs[i]) % p
                    if i > 0:
                        q[i - 1] = acc
                if acc != 0:
                    break
                coeffs = q
                cnt += 1
        return cnt
    split_sec = all(nroots_mult(n) == 6 for n in secs)
    nonsplit_pencils = 0
    for k in K:
        bad = any(nroots_mult(u) < 6 for u in all_points(p) if dot(u, k, p) == 0)
        nonsplit_pencils += bad
    return len(secs), split_sec, nonsplit_pencils


def main():
    rng = random.Random(99)
    print("(a) Lemma 4 an W-Schichten (W = Gerade in Z-Richtung + d Punkte)")
    print("  Familie        p d | t* | e_j = 0 (d<j<=t*) | (1) bis t*")
    for p in (11, 13):
        for name, K in (("Kegelschnitt", [(1, t, t * t % p) for t in range(p)]),
                        ("(1,t,t^3)", [(1, t, pow(t, 3, p)) for t in range(p)])):
            W = line_plus(K, p, 2, rng)
            t, a, b = check_lemma4(K, W, 2, p)
            print(f"  {name:13s} {p:2d} 2 | {t} | {a} | {b}")
    print("(b) Gegenbeispiel aus Satz 3 (p = 11, 13; d = 2, j = 1)")
    for p in (11, 13):
        r = gegenbeispiel.construct(p, 2, 1, 1, random.Random(5))
        K, m, secs, Z, W = r
        t = tstar(m, p)
        nz = sum(1 for u in itertools.product(range(p), repeat=3)
                 if esym([dot(u, w, p) for w in W], 3, p)[3])
        print(f"  p = {p}: n(t) >= t+1 nur fuer t <= {t}; e_3(u(W)) != 0 an {nz} von {p**3} Formen")
    print("(c) F6 zu (1,t,t^3): |Sec|, zerfaellt an allen Sekantennormalen, #Buendel mit Nichtzerfall")
    for p in (11, 13, 17):
        print(f"  p = {p}: {f6_check(p)}")


if __name__ == "__main__":
    main()
