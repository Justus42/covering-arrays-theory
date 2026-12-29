"""Zaehlungen und Identitaeten zu §§4-6 (delta = 2). Nur Standardbibliothek.

(a) P(H_0), p = 13, 17, 19: Zahl der freien Formen (nur Nullstelle 0) = 3 + p(p-1)/2;
    fuer jede Gerade lambda von P(H_0), die keine Spaltengerade H_0 cap H_i ist:
    phi = #freie Punkte auf lambda = 2 + kappa, kappa = #Formen mit drei Nullstellen
    auf lambda; Minimum von phi.
(b) Wurzelfreie Formen (keine Nullstelle in F_p): Anzahl = (p^3-p)/3 + (p^2-p)/2 + 1,
    gezaehlt fuer p = 7, 11, 13; Vergleich mit dem Budget (p^2+3p)/2 (§5.4).
(c) Die Ungleichungen der Doppelzaehlungen (§5.3, §5.4) fuer 3 <= p < 1000.
(d) p-adische Lesart der Stammform: F(u) = Phi(u) - lambda(u) mit
    Phi(u) = sum_t t n_t(u)/p, an signierten Summen von Zylindern in F_p^4, p = 5, 7.
"""
import random
from itertools import product

SEED = 7


def primes(lo, hi):
    return [n for n in range(max(lo, 2), hi) if all(n % d for d in range(2, int(n**0.5) + 1))]


def roots(u, p):
    """Nullstellen a in F_p von f_u(t) = u0 + u1 t + u2 t^2 + u3 t^3."""
    return [a for a in range(p) if (u[0] + u[1]*a + u[2]*a*a + u[3]*a**3) % p == 0]


def proj_points(n, p):
    out = []
    for v in product(range(p), repeat=n):
        if any(v) and v[next(i for i in range(n) if v[i])] == 1:
            out.append(v)
    return out


def part_a(p):
    # H_0 = {u0 = 0}; Punkte von P(H_0) als (u1,u2,u3)
    P = proj_points(3, p)
    nroots = {}
    for v in P:
        nroots[v] = len(roots((0,) + v, p))   # 0 ist immer Nullstelle
    free = [v for v in P if nroots[v] == 1]
    assert len(free) == 3 + p*(p - 1)//2
    # Geraden von P(H_0) <-> Normalen x in P(F_p^3): {v : x.v = 0}
    col_normals = set()
    for i in range(1, p):
        x = (i % p, i*i % p, i**3 % p)    # u(k_i) = u1 i + u2 i^2 + u3 i^3
        f = next(c for c in x if c)
        iv = pow(f, p - 2, p)
        col_normals.add(tuple(c*iv % p for c in x))
    phis = {}
    ok = True
    for x in P:
        if x in col_normals:
            continue
        line = [v for v in P if (x[0]*v[0] + x[1]*v[1] + x[2]*v[2]) % p == 0]
        phi = sum(1 for v in line if nroots[v] == 1)
        kappa = sum(1 for v in line if nroots[v] == 3)
        if phi != 2 + kappa:
            ok = False
        phis[phi] = phis.get(phi, 0) + 1
    print(f"(a) p={p}: freie Formen {len(free)} = 3+p(p-1)/2; phi = 2+kappa auf allen "
          f"Nicht-Spaltengeraden: {ok}; Verteilung phi: {dict(sorted(phis.items()))}")
    assert ok and min(phis) >= 2


def part_b(p):
    cnt = 0
    for u in proj_points(4, p):
        if not roots(u, p):
            cnt += 1
    formula = (p**3 - p)//3 + (p*p - p)//2 + 1
    budget = (p*p + 3*p) / 2
    print(f"(b) p={p}: wurzelfreie Formen {cnt} (Formel {formula}); "
          f"minus eine Ebene ({p*p+p+1}) = {cnt - (p*p+p+1)} > (p^2+3p)/2 = {budget}: "
          f"{cnt - (p*p+p+1) > budget}")
    assert cnt == formula


def part_c():
    bad4 = [p for p in primes(3, 1000)
            if not (p + 1)*(p**3 + p*p + 2) > (p*p + 2)*(p*p + p + 1)]
    bad3 = [p for p in primes(3, 1000)
            if not p**3 + 2*p*p + 2 > (p + 1)*(p*p + 2)]
    badrf = [p for p in primes(7, 1000)
             if not ((p**3 - p)//3 + (p*p - p)//2 + 1) - (p*p + p + 1) > (p*p + 3*p)/2]
    print(f"(c) 3<=p<1000: Zaehlung 4D Ausnahmen {bad4}, Zaehlung 3D Ausnahmen {bad3}, "
          f"wurzelfreies Budget (p>=7) Ausnahmen {badrf}")


def part_d(p, rng):
    pts = list(product(range(p), repeat=4))
    mu = {w: 0 for w in pts}
    for _ in range(4):
        v = rng.choice([w for w in pts if any(w)])
        # p parallele Geraden mit Richtung v, zufaellige Vertreter
        reps = set()
        while len(reps) < p:
            r = tuple(rng.randrange(p) for _ in range(4))
            line = frozenset(tuple((r[i] + s*v[i]) % p for i in range(4)) for s in range(p))
            reps.add(line)
        eps = rng.choice((1, -1))
        for line in reps:
            for w in line:
                mu[w] += eps
    supp = [(w, c) for w, c in mu.items() if c]
    # Voraussetzungen: Hyperebenenmassen = 0 mod p, Summe mu(w) w = 0
    for i in range(4):
        assert sum(c*w[i] for w, c in supp) % p == 0

    def prof(u):
        n = [0]*p
        for w, c in supp:
            n[(u[0]*w[0] + u[1]*w[1] + u[2]*w[2] + u[3]*w[3]) % p] += c
        assert all(x % p == 0 for x in n)
        return n
    Lam = []
    for i in range(4):
        e = [0]*4
        e[i] = 1
        n = prof(e)
        Lam.append(sum(t*(n[t]//p) for t in range(p)) % p)
    mism = 0
    nonzero = 0
    for u in pts:
        n = prof(u)
        Phi = sum(t*(n[t]//p) for t in range(p)) % p
        lam = sum(ui*li for ui, li in zip(u, Lam)) % p
        tot = 0
        for w, c in supp:
            s = sum(a*b for a, b in zip(u, w))
            pure = sum((w[i]**p) * (u[i]**p) for i in range(4))
            num = s**p - pure
            assert num % p == 0
            tot += c*(num//p)
        Fu = tot % p
        if Fu != (Phi - lam) % p:
            mism += 1
        if Fu:
            nonzero += 1
    print(f"(d) p={p}: F(u) = Phi(u) - lambda(u) an allen {len(pts)} Formen: "
          f"{'gilt' if mism == 0 else f'{mism} Abweichungen'} (F != 0 an {nonzero} Formen)")
    assert mism == 0


if __name__ == "__main__":
    for p in (13, 17, 19):
        part_a(p)
    for p in (7, 11, 13):
        part_b(p)
    part_c()
    rng = random.Random(SEED)
    for p in (5, 7):
        part_d(p, rng)
