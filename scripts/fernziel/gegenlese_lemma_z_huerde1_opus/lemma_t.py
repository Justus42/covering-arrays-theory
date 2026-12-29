"""Gegenlese Lemma T (Astra §2). Python 3.9+, nur Standardbibliothek.

(a) Varianzidentität (3) für beliebige ganzzahlige (auch negative) Gewichte.
(b) Restklassenschranke Σ(n_t-p)^2 >= p r(p-r) ohne Positivität.
(c) Bilanz (5) gegen (4) durch Aufzählung ALLER Formen u mit u(k_0)=0
    (kein Rückgriff auf Astras Fallunterscheidung t, t^2, t^3, t*q).
(d) Analytische Schranke aus §2.3 für alle Primzahlen 37 <= p < 5000.
"""
import random
from itertools import product


def primes(lo, hi):
    return [n for n in range(max(lo, 2), hi)
            if all(n % d for d in range(2, int(n**0.5) + 1))]


def variance_identity(p, trials, rng):
    pts = list(product(range(p), repeat=3))
    # projektive Formen auf F_p^3: normierte Vertreter
    forms = [u for u in pts if any(u) and u[next(i for i in range(3) if u[i])] == 1]
    assert len(forms) == p*p + p + 1
    for _ in range(trials):
        m = {x: 0 for x in pts}
        total = 0
        # zufällige Gewichte in {-1,0,1,2}, dann Masse auf p^2 auffüllen
        for x in rng.sample(pts, p*p + 3):
            m[x] = rng.choice((-1, 1, 1, 2))
            total += m[x]
        m[pts[0]] += p*p - total
        sq = sum(v*v for v in m.values())
        lhs = 0
        for u in forms:
            n = [0]*p
            for x, v in m.items():
                n[(u[0]*x[0] + u[1]*x[1] + u[2]*x[2]) % p] += v
            lhs += sum((t - p)**2 for t in n)
        assert lhs == p*p*(sq - p), (lhs, sq)
    print(f"(a) p={p} Varianzidentitaet (3) an {trials} signierten Gewichten: gilt")


def residue_bound(p, trials, rng):
    for _ in range(trials):
        r = rng.randrange(p)
        # p ganze Zahlen ≡ r mod p mit Summe p^2, auch negative
        ks = [rng.randint(-3, 4) for _ in range(p - 1)]
        n = [r + p*k for k in ks]
        last = p*p - sum(n)
        assert (last - r) % p == 0
        n.append(last)
        assert sum((t - p)**2 for t in n) >= p*r*(p - r)
    print(f"(b) p={p} Restklassenschranke an {trials} Zufallsvektoren: gilt")


def balance(p):
    """Summe F(C*prod) über P(H_0), Minimum über C != 0, gegen (4)."""
    dist = {}
    for u1, u2, u3 in product(range(p), repeat=3):
        if (u1, u2, u3) == (0, 0, 0):
            continue
        pr = 1
        for b in range(1, p):
            pr = pr * ((u1*b + u2*b*b + u3*b*b*b) % p) % p
        dist[pr] = dist.get(pr, 0) + 1
    # jede projektive Klasse kommt (p-1)-mal vor
    assert all(v % (p - 1) == 0 for k, v in dist.items() if k)
    nz = {k: v // (p - 1) for k, v in dist.items() if k}
    def F(x):
        x %= p
        return x * (p - x)
    best = min(sum(c * F(C*k) for k, c in nz.items()) for C in range(1, p))
    budget = p*p*(p - 1) + 2*p
    return sum(nz.values()), best, budget


def analytic(lo, hi):
    bad = [p for p in primes(lo, hi)
           if not (p - 1) * p * (p*p - 1) > 32 * (p*p*(p - 1) + 2*p)]
    assert not bad
    # Schwelle: kleinste Primzahl, ab der die grobe Schranke greift
    first = min(p for p in primes(3, 100)
                if all((q - 1)*q*(q*q - 1) > 32*(q*q*(q - 1) + 2*q)
                       for q in primes(p, hi)))
    print(f"(d) grobe Schranke p(p-1)(p^2-1)/32 > Budget fuer alle Primzahlen {first} <= p < {hi}")


def main():
    rng = random.Random(20261229)
    for p in (5, 7):
        variance_identity(p, 4, rng)
    for p in (13, 19, 31):
        residue_bound(p, 2000, rng)
    for p in primes(5, 44):
        forms, best, budget = balance(p)
        tag = "T folgt" if best > budget else "T offen"
        print(f"(c) p={p:2d} p%3={p % 3} Formen={forms:4d} min(5)={best:6d} Budget(4)={budget:6d} {tag}")
    analytic(37, 5000)


if __name__ == "__main__":
    main()
