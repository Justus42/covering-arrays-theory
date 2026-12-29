#!/usr/bin/env python3
"""Gegenlese Nachtrag 332, §6.2 (Drei-Strahl-Satz), Redei-Schritt mit Ergaenzungspunkt.

Fuer Graphen K ueber F_p mit Z != {} und jede Gerade Lambda durch zwei Kernpunkte:
 (1) |K ∩ Lambda| <= 1;
 (2) die Zahl der Sekantenpunkte auf Lambda (Schnitt mit einer Sekante) ist >= (p+3)/2,
     sofern K nicht vom Typ 'p-1 kollinear plus eine' ist;
 (3) bei |K ∩ Lambda| = 1: im Chart mit Lambda als Ferngerade ergaenzt
     p0 = -sum(K_aff) die p-1 Punkte so, dass jede von K_aff unbestimmte Richtung
     unbestimmt bleibt und p0 nicht in K_aff liegt.
Familien: alle Binome x^k + c x^j (p = 11, 13, 17) mit Z != {} und 400 Zufallsgraphen je p
(Seed fest), dazu Typ 'p-1 kollinear plus eine' als Gegenprobe zu (2).
"""
import random
from itertools import combinations


def nrm(v, p):
    v = [x % p for x in v]
    for a in v:
        if a:
            ia = pow(a, -1, p)
            return tuple(x * ia % p for x in v)


def join(a, b, p):
    return nrm((a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]), p)


def on(l, x, p):
    return sum(a * b for a, b in zip(l, x)) % p == 0


def det3(m, p):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])) % p


def chart(l, p):
    """Matrix A mit erster Zeile l (Lambda wird X0 = 0)."""
    for e1 in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        for e2 in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            A = [list(l), list(e1), list(e2)]
            if det3(A, p):
                return A


def app(A, x, p):
    return tuple(sum(A[i][k] * x[k] for k in range(3)) % p for i in range(3))


def Zset(K, p):
    pts = [(1, x, y) for x in range(p) for y in range(p)] + [(0, 1, x) for x in range(p)] + [(0, 0, 1)]
    sec = {join(a, b, p) for a, b in combinations(K, 2)}
    Ks = set(K)
    return [z for z in pts if z not in Ks and not any(on(l, z, p) for l in sec)], sec


def check(K, p, stats, near=False):
    Z, sec = Zset(K, p)
    for v, w in combinations(Z, 2):
        lam = join(v, w, p)
        onK = [k for k in K if on(lam, k, p)]
        assert len(onK) <= 1
        lampts = [x for x in ([(1, x, y) for x in range(p) for y in range(p)] + [(0, 1, x) for x in range(p)]
                              + [(0, 0, 1)]) if on(lam, x, p)]
        secpts = {x for x in lampts if any(on(l, x, p) for l in sec)}
        if near:
            stats["near_min"] = min(stats.get("near_min", 99), len(secpts))
        else:
            assert len(secpts) >= (p + 3) // 2
            stats["min_sec"] = min(stats.get("min_sec", 99), len(secpts))
        stats["pairs"] = stats.get("pairs", 0) + 1
        if len(onK) == 1 and not near:
            A = chart(lam, p)
            aff = []
            for k in K:
                if k in onK:
                    continue
                y = app(A, k, p)
                iy = pow(y[0], -1, p)
                aff.append((y[1] * iy % p, y[2] * iy % p))
            p0 = (-sum(a for a, _ in aff) % p, -sum(b for _, b in aff) % p)
            assert p0 not in aff
            undet = 0
            for d in [(1, m) for m in range(p)] + [(0, 1)]:
                # Projektion laengs d: lineare Form, die d annulliert
                f = (lambda q, d=d: (d[1] * q[0] - d[0] * q[1]) % p)
                vals = [f(q) for q in aff]
                if len(set(vals)) == p - 1:
                    undet += 1
                    assert f(p0) not in vals
            stats["tangent_pairs"] = stats.get("tangent_pairs", 0) + 1
            stats["undet"] = stats.get("undet", 0) + undet


def main():
    for p in (11, 13, 17):
        stats = {}
        fams = []
        for k in range(2, p):
            for j in range(2, k):
                for c in range(p):
                    fams.append([(pow(x, k, p) + c * pow(x, j, p)) % p for x in range(p)])
        rnd = random.Random(424242 + p)
        for _ in range(400):
            fams.append([0, 0] + [rnd.randrange(p) for _ in range(p - 2)])
        for f in fams:
            K = [(1, x, f[x]) for x in range(p)]
            Ks = set(K)
            # Typ p-1 kollinear plus eine ausschliessen
            if any(sum(on(l, k, p) for k in K) >= p - 1 for l in {join(a, b, p) for a, b in combinations(K[:3], 2)}):
                continue
            check(K, p, stats)
        Kn = [(1, x, 0) for x in range(p - 1)] + [(0, 0, 1)]
        check(Kn, p, stats, near=True)
        print(f"p={p}: Kernpaare {stats['pairs']}, min Sekantenpunkte auf Lambda {stats['min_sec']} "
              f"(Schranke {(p + 3) // 2}); Tangenten-Lambda {stats.get('tangent_pairs', 0)} mit "
              f"{stats.get('undet', 0)} unbestimmten Richtungen, p0 jeweils Ergaenzung; "
              f"Gegenprobe p-1 kollinear plus eine: min {stats['near_min']}")


if __name__ == "__main__":
    main()
