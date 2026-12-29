"""Gegenlese §3 (elementare Richtungsgrenze) und §4 (Schlussschritt).

(j) Jede nichtkollineare p-Menge in AG(2,p) bestimmt >= (p+3)/2 Richtungen:
    erschöpfend über alle Graphen bei p = 5, 7.
(k) Astras Schranke im Einzelnen: fehlende Richtungen <= s = k + l mit
    k = (p-1)//d, l = p-1-kd (d = reduzierter Grad), Zufallsgraphen p = 11, 13.
(l) Planare Faktorisierung (§4): Zerlegt A ⊕ B = F_p^2 mit |A| = |B| = p,
    so ist A oder B eine Gerade; erschöpfend bei p = 5 für A mit 0 in A.
"""
import random
from itertools import combinations, product


def directions(pts, p):
    dirs = set()
    for (x1, y1), (x2, y2) in combinations(pts, 2):
        dx, dy = (x2 - x1) % p, (y2 - y1) % p
        dirs.add("v" if dx == 0 else dy * pow(dx, -1, p) % p)
    return dirs


def reduced_degree(h, p):
    # Lagrange: Koeffizienten von h als Polynom vom Grad <= p-1
    # c_j = -Σ_x h(x) x^{p-1-j} für 1 <= j <= p-1 (Standardformel)
    deg = 0
    for j in range(1, p):
        c = -sum(h[x] * pow(x, p - 1 - j, p) for x in range(p)) % p
        if c:
            deg = j
    return deg


def exhaustive(p):
    worst = p + 1
    for h in product(range(p), repeat=p):
        if h[0] != 0:
            continue                       # Translation in y
        pts = [(x, h[x]) for x in range(p)]
        D = directions(pts, p)
        if len(D) == 1:
            continue                       # kollinear
        worst = min(worst, len(D))
    assert worst >= (p + 3) // 2
    print(f"(j) p={p} erschoepfend: min Richtungen nichtkollinear = {worst} >= (p+3)/2 = {(p+3)//2}")


def sbound(p, rng, trials):
    for _ in range(trials):
        h = [rng.randrange(p) for _ in range(p)]
        d = reduced_degree(h, p)
        if d < 2:
            continue
        k = (p - 1) // d
        l = p - 1 - k * d
        s = k + l
        assert s <= (p - 1) // 2
        missing = (p + 1) - len(directions([(x, h[x]) for x in range(p)], p))
        assert missing <= s, (h, d, s, missing)
    print(f"(k) p={p} fehlende Richtungen <= s(d) <= (p-1)/2 in {trials} Zufallsgraphen")


def factorization(p):
    plane = list(product(range(p), repeat=2))
    others = [x for x in plane if x != (0, 0)]
    ncheck = 0
    for rest in combinations(others, p - 1):
        A = [(0, 0)] + list(rest)
        # B muss jede Klasse genau einmal liefern: B ist Transversale
        # der Verschiebungen von A; teste nur, ob A Gerade oder ob
        # irgendein B existiert (dann muss B Gerade sein)
        if len(directions(A, p)) == 1:
            continue
        # A nichtkollinear: suche B mit A ⊕ B = F_p^2 durch Backtracking
        def search(covered, B):
            if len(covered) == p * p:
                return B
            z = next(x for x in plane if x not in covered)
            for a in A:
                b = ((z[0] - a[0]) % p, (z[1] - a[1]) % p)
                new = {((b[0] + a2[0]) % p, (b[1] + a2[1]) % p) for a2 in A}
                if new.isdisjoint(covered):
                    r = search(covered | new, B + [b])
                    if r:
                        return r
            return None
        B = search(set(), [])
        if B is not None:
            assert len(directions(B, p)) == 1
        ncheck += 1
    print(f"(l) p={p} planare Faktorisierung: {ncheck} nichtkollineare A geprueft, Partner stets Gerade")


def main():
    rng = random.Random(4)
    exhaustive(5)
    exhaustive(7)
    sbound(11, rng, 3000)
    sbound(13, rng, 3000)
    factorization(5)


if __name__ == "__main__":
    main()
