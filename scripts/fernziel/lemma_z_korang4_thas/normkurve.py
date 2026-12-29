"""Test: liegt ein Bogen (>= 7 Punkte) in PG(3,p) auf einer Normkurve (verdrehten Kubik)?

Eine Normkurve ist der Grundort ihres dreidimensionalen Netzes von Quadriken.
Test: Raum der Quadriken durch K hat Dimension 3, und deren gemeinsame Nullstellenmenge
besteht aus genau p+1 Punkten, die einen Bogen bilden und K enthalten.
"""
import itertools
from geom import nullspace, veronese3, points, det


def quadrics_through(K, p):
    return nullspace([veronese3(v, p) for v in K], p, 10)


def zero_set(Q, p, pts=None):
    pts = pts or points(4, p)
    return [v for v in pts if all(sum(a * b for a, b in zip(q, veronese3(v, p))) % p == 0 for q in Q)]


_PTS = {}


def on_twisted_cubic(K, p):
    Q = quadrics_through(K, p)
    if len(Q) != 3:
        return False
    if p not in _PTS:
        _PTS[p] = points(4, p)
    Z = zero_set(Q, p, _PTS[p])
    if len(Z) != p + 1:
        return False
    for quad in itertools.combinations(Z, 4):
        if det(quad, p) == 0:
            return False
    return True
