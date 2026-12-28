"""§7: Nukleuskriterium im Graphchart.

Fuer f: F_p -> F_p (als Polynom vom Grad e <= p-1) und P = (a,b) nicht auf dem
Graphen: direkt (alle p-1 Steigungen verschieden) gegen Permutationsform
H_{a,c}(s) = c s + sum_{j>=2} f_j(a) s^{p-j}, c = f(a) - b. Ferner: fehlende
Steigung = f'(a); je Vertikale hoechstens r(a)-1 Nuklei (r(a) <= p-2);
bei r(a)(e-1) < p-1 keine. Vollstaendig fuer alle x^e + c x^2 (+ c' x^3),
dazu Zufallspolynome jeden Grades.
"""
import random
from math import comb


def interp(vals, p):
    """Koeffizienten c_0..c_{p-1} des Polynoms mit f(x) = vals[x] (Lagrange ueber F_p)."""
    # c_k = -sum_x f(x) x^{p-1-k} (1 <= k <= p-2), c_0 = f(0), c_{p-1} = -sum_x f(x)
    c = [0] * p
    c[0] = vals[0]
    for k in range(1, p):
        c[k] = -sum(vals[x] * pow(x, p - 1 - k, p) for x in range(p)) % p
    c[p - 1] = -sum(vals) % p          # 0^0 = 1; durch Auswertung kontrolliert
    return c


def evalc(c, x, p):
    r = 0
    for a in reversed(c):
        r = (r * x + a) % p
    return r


def hasse(c, a, j, p):
    return sum(comb(i, j) * c[i] * pow(a, i - j, p) for i in range(j, len(c))) % p


def check_f(vals, p, stats):
    c = interp(vals, p)
    assert all(evalc(c, x, p) == vals[x] for x in range(p))
    e = max(i for i in range(p) if c[i]) if any(c) else 0
    nuc = 0
    for a in range(p):
        fj = [hasse(c, a, j, p) for j in range(p)]
        nonlin = [j for j in range(2, p) if fj[j]]
        r = nonlin[0] if nonlin else None
        per_a = 0
        for b in range(p):
            if b == vals[a]:
                continue
            sl = [(vals[x] - b) * pow(x - a, p - 2, p) % p for x in range(p) if x != a]
            direct = len(set(sl)) == p - 1
            if direct:
                miss = (set(range(p)) - set(sl)).pop()
                assert miss == fj[1], "fehlende Steigung != f'(a)"
            cc = (vals[a] - b) % p
            Hv = {(cc * s + sum(fj[j] * pow(s, p - j, p) for j in nonlin)) % p for s in range(p)}
            assert direct == (len(Hv) == p), "Permutationsform weicht ab"
            per_a += direct
        if r is not None and r <= p - 2:
            assert per_a <= r - 1, ("r-1-Schranke", a, r, per_a)
            if r * (e - 1) < p - 1:
                assert per_a == 0
        nuc += per_a
    stats.setdefault(e, [0, 0])
    stats[e][0] += 1
    stats[e][1] += (nuc > 0)
    return e, nuc


def main():
    rng = random.Random(1609)
    for p in (11, 13, 17):
        stats = {}
        lowdeg = 0
        for e in range(2, p):
            if e * (e - 1) >= p - 1:
                break
            for c2 in range(p):
                for c3 in (range(p) if e > 3 else [0]):
                    vals = [(pow(x, e, p) + c3 * pow(x, 3, p) * (e > 3) + c2 * x * x * (e > 2)) % p
                            for x in range(p)]
                    ee, nuc = check_f(vals, p, stats)
                    assert nuc == 0, ("Nukleus bei e(e-1)<p-1", p, e)
                    lowdeg += 1
        for _ in range(60):
            vals = [rng.randrange(p) for _ in range(p)]
            check_f(vals, p, stats)
        for e in (p - 1, (p + 1) // 2):
            check_f([pow(x, e, p) for x in range(p)], p, stats)
        line = ", ".join(f"e={e}:{v[0]}/{v[1]}" for e, v in sorted(stats.items()))
        print(f"p={p}: niedriggradig (e(e-1)<p-1) {lowdeg} Polynome ohne affine Nuklei; "
              f"Grad: geprueft/mit Nuklei -> {line}")
    print("Permutationsform, fehlende Steigung f'(a) und r-1-Schranke in allen Faellen bestaetigt.")


if __name__ == "__main__":
    main()
