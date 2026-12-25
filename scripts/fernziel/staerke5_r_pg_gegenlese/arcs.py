"""Segre-freie Kontrolle von Neon §1 (Typ a / Typ b) fuer ein q.

Zaehlt per Tiefensuche alle Boegen der Form (ein Punkt je sichtbarer Gerade x = c, c != 0,
keine drei kollinear) durch (1,0) und (2,0) und prueft, dass jeder davon Typ a
(c x^2 + m x + t) oder Typ b (d/x + n x + s) ist; erwartet 2(q-1).
Das genuegt fuer alle Boegen: (x,y) -> (x, y + lam x + mu) erhaelt die Lage und beide Typen und
bildet jedes Punktpaar auf [x=1] x [x=2] auf ((1,0),(2,0)) ab."""
import sys
from gf import GF

q = int(sys.argv[1])
F = GF(q)
xs = [x for x in range(1, q) if x not in (1, 2)]
full = 1 << q
found = []


def block(pts, x):
    """Bitmaske der y auf [x = x], die mit zwei Punkten aus pts kollinear sind"""
    m = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        for j in range(i + 1, len(pts)):
            x2, y2 = pts[j]
            s = F.mul[F.sub(y2, y1)][F.inv[F.sub(x2, x1)]]
            m |= 1 << F.add[y1][F.mul[s][F.sub(x, x1)]]
    return m


def dfs(pts, k, blocked):
    if k == len(xs):
        found.append(tuple(pts))
        return
    x = xs[k]
    free = (full - 1) & ~blocked[k]
    while free:
        y = free.bit_length() - 1
        free &= ~(1 << y)
        new = blocked[:]
        for j in range(k + 1, len(xs)):
            xj = xs[j]
            for (x1, y1) in pts:  # Gerade durch (x1,y1) und (x,y)
                s = F.mul[F.sub(y, y1)][F.inv[F.sub(x, x1)]]
                new[j] |= 1 << F.add[y1][F.mul[s][F.sub(xj, x1)]]
        dfs(pts + [(x, y)], k + 1, new)


start = [(1, 0), (2, 0)]
dfs(start, 0, [block(start, x) for x in xs])

typ_a = {tuple(F.add[F.add[F.mul[c][F.mul[x][x]]][F.mul[m][x]]][t] for x in range(1, q))
         for c in range(1, q) for m in range(q) for t in range(q)}
typ_b = {tuple(F.add[F.add[F.mul[d][F.inv[x]]][F.mul[n][x]]][s] for x in range(1, q))
         for d in range(1, q) for n in range(q) for s in range(q)}
assert not typ_a & typ_b
na = nb = other = 0
for arc in found:
    f = dict(arc)
    v = tuple(f[x] for x in range(1, q))
    na += v in typ_a
    nb += v in typ_b
    other += v not in typ_a and v not in typ_b
print(f"q={q}: Boegen der Form durch (1,0),(2,0): {len(found)} (erwartet {2 * (q - 1)}); "
      f"Typ a {na}, Typ b {nb}, sonstige {other}")
