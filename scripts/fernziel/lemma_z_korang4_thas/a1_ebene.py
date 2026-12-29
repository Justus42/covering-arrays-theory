"""A1: (p-1)-Boegen und p-Boegen in PG(2,p), die auf keinem Kegelschnitt liegen.

Vollstaendige Aufzaehlung aller k-Boegen, die den Standardrahmen e1,e2,e3,(1,1,1) enthalten
(jeder k-Bogen, k >= 4, ist projektiv aequivalent zu einem solchen). Danach Klassen unter PGL(3,p).
Aufruf: python3 a1_ebene.py p [k]   (Standard k = p-1)
Ausgabe: Zahl der Boegen durch den Rahmen (auf Kegelschnitt / nicht), Klassen, Vollstaendigkeit.
"""
import sys
import itertools
from geom import points, norm, on_conic, frame_map, apply

FRAME = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]


def cross(a, b, p):
    return ((a[1] * b[2] - a[2] * b[1]) % p, (a[2] * b[0] - a[0] * b[2]) % p, (a[0] * b[1] - a[1] * b[0]) % p)


def setup(p):
    pts = points(3, p)
    idx = {v: i for i, v in enumerate(pts)}
    lines = points(3, p)
    lm = {}
    for L in lines:
        m = 0
        for i, v in enumerate(pts):
            if (L[0] * v[0] + L[1] * v[1] + L[2] * v[2]) % p == 0:
                m |= 1 << i
        lm[L] = m
    return pts, idx, lm


def search(p, k):
    pts, idx, lm = setup(p)
    n = len(pts)
    fr = [idx[v] for v in FRAME]

    def lmask(i, j):
        return lm[norm(cross(pts[i], pts[j], p), p)]

    allowed = (1 << n) - 1
    for i in fr:
        allowed &= ~(1 << i)
    for i, j in itertools.combinations(fr, 2):
        allowed &= ~lmask(i, j)
    res = []

    def rec(chosen, allowed, start):
        if len(chosen) == k:
            res.append(list(chosen))
            return
        need = k - len(chosen)
        cand = [i for i in range(start, n) if allowed >> i & 1]
        if len(cand) < need:
            return
        for c in cand:
            a2 = allowed
            for j in chosen:
                a2 &= ~lmask(c, j)
            a2 &= ~((1 << (c + 1)) - 1)
            chosen.append(c)
            rec(chosen, a2, c + 1)
            chosen.pop()

    rec(list(fr), allowed, 0)
    return pts, idx, lm, res


def canon(arc, p):
    """Kanonische Form unter PGL(3,p): Minimum ueber alle geordneten Rahmen im Bogen."""
    best = None
    for q4 in itertools.permutations(arc, 4):
        g = frame_map(q4, p)
        if g is None:
            continue
        img = tuple(sorted(norm(apply(g, v, p), p) for v in arc))
        if best is None or img < best:
            best = img
    return best


def is_complete(arc, pts, lm, p):
    cov = 0
    for a, b in itertools.combinations(arc, 2):
        cov |= lm[norm(cross(a, b, p), p)]
    return all(cov >> i & 1 for i in range(len(pts)))


def main():
    p = int(sys.argv[1])
    k = int(sys.argv[2]) if len(sys.argv) > 2 else p - 1
    pts, idx, lm, res = search(p, k)
    con = [a for a in res if on_conic([pts[i] for i in a], p)]
    non = [a for a in res if not on_conic([pts[i] for i in a], p)]
    print(f"A1 p={p} k={k}: Boegen durch den Rahmen {len(res)}, auf Kegelschnitt {len(con)}, nicht {len(non)}")
    classes = {}
    for a in non:
        c = canon([pts[i] for i in a], p)
        classes.setdefault(c, 0)
        classes[c] += 1
    for c, cnt in sorted(classes.items()):
        comp = is_complete(list(c), pts, lm, p)
        print(f"  Klasse: {cnt} Boegen durch den Rahmen, vollstaendig={comp}, Vertreter {list(c)}")
    print(f"  Klassen ausserhalb von Kegelschnitten: {len(classes)}")


if __name__ == "__main__":
    main()
