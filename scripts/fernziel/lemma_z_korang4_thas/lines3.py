"""Alle Geraden von PG(3,p) als Tupel von Punktindizes (Punkte wie geom.points(4,p))."""
import itertools
from geom import points, norm


def lines_pg3(p):
    pts = points(4, p)
    idx = {v: i for i, v in enumerate(pts)}
    out = []
    # reduzierte Zeilenstufenform 2x4: Pivotspalten i < j
    for i, j in itertools.combinations(range(4), 2):
        free1 = [c for c in range(i + 1, 4) if c != j]
        free2 = [c for c in range(j + 1, 4)]
        for v1 in itertools.product(range(p), repeat=len(free1)):
            for v2 in itertools.product(range(p), repeat=len(free2)):
                r1 = [0] * 4
                r1[i] = 1
                for c, x in zip(free1, v1):
                    r1[c] = x
                r2 = [0] * 4
                r2[j] = 1
                for c, x in zip(free2, v2):
                    r2[c] = x
                L = [idx[norm(r2, p)]]
                for s in range(p):
                    L.append(idx[norm([(s * a + b) % p for a, b in zip(r2, r1)], p)])
                out.append(tuple(L))
    return pts, idx, out
