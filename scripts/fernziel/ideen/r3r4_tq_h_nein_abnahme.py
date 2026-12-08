"""Abnahme H-Nein, Claude 08.12.2026: nichtvakuoser Falsifikationstest fuer H2 und H3 (Schritt I).

Echte lochfreie Mengen in [5]^5 erfuellen M3P. Also darf keine davon H2a-d erfuellen (H2) und
keine darf zwei regulaere Werte in R haben (H3, Schritt I). Basis: OA(25; 2, 5, 5) aus
(x, y, x+y, x+2y, x+3y) mod 5 (alle Flaechen Singletons), dazu zufaellige Zusatzpunkte, auch
gezielt auf gemeinsamen Geraden, damit Ziel-, Pin- und Singletonflaechen tatsaechlich vorkommen.
"""
import random
from itertools import product, permutations, combinations

q, n = 5, 5
AX = range(n)


def build(extra, rng):
    S = {(x, y, (x + y) % q, (x + 2 * y) % q, (x + 3 * y) % q) for x in range(q) for y in range(q)}
    base = list(S)
    for _ in range(extra):
        if rng.random() < 0.6:   # Nachbar eines vorhandenen Punkts: 1-2 Koordinaten geaendert
            p = list(rng.choice(base + list(S)))
            for c in rng.sample(range(n), rng.choice((1, 2))):
                p[c] = rng.randrange(q)
            S.add(tuple(p))
        else:
            S.add(tuple(rng.randrange(q) for _ in AX))
    return S


def face_index(S):
    F = {}
    for u, v in combinations(AX, 2):
        D = {}
        for p in S:
            key = tuple(p[k] for k in AX if k not in (u, v))
            D.setdefault(key, set()).add((p[u], p[v]))
        F[u, v] = D
    return F


def fstat(F, u, v, p):
    """(m, |pi_u|, |pi_v|) der Flaeche mit freien u, v durch p."""
    if u > v:
        m, a, b = fstat(F, v, u, p); return m, b, a
    pts = F[u, v].get(tuple(p[k] for k in AX if k not in (u, v)), set())
    return len(pts), len({x for x, _ in pts}), len({y for _, y in pts})


def proj(F, u, v, p, axis):
    a, b = (u, v) if u < v else (v, u)
    pts = F[a, b].get(tuple(p[k] for k in AX if k not in (a, b)), set())
    return {pt[0] if axis == a else pt[1] for pt in pts}


def test(S):
    F = face_index(S)
    stats = dict(targets=0, h2b=0, step1_regular_in_R=0, viol_step1=0, viol_h2=0)
    for i, z, w, js in permutations(AX, 4):
        rest = [k for k in AX if k not in (i, z, w)]
        for p0 in product(range(q), repeat=n):
            if p0[i] != 0:
                continue  # i ist frei; Vertreter mit p_i = 0
            p = list(p0)
            m, ai, az = fstat(F, i, z, p)
            if not (m == 2 and ai == 2 and az == 2):
                continue
            stats['targets'] += 1
            a = p[z]
            R = proj(F, i, z, p, i)

            def reg(x):
                px = list(p); px[i] = x
                if fstat(F, z, w, px)[0] != 1:
                    return False
                for j in rest:
                    mj, _, pz = fstat(F, j, z, px)
                    if mj == 2 and pz == 1 and all(
                            fstat(F, j, w, px[:z] + [b] + px[z + 1:])[0] == 1 for b in range(q) if b != a):
                        return True
                return False

            regs = [x for x in range(q) if reg(x)]
            nR = len([x for x in R if x in regs])
            stats['step1_regular_in_R'] += nR > 0
            stats['viol_step1'] += nR >= 2
            if all(fstat(F, i, js, p[:z] + [b] + p[z + 1:])[0] == 1 for b in range(q) if b != a):
                stats['h2b'] += 1
                if len(regs) == q or (len(regs) == q - 1 and (lambda x0: (
                        lambda px: fstat(F, js, z, px)[0] == 2 and fstat(F, js, z, px)[2] == 1)(
                        p[:i] + [x0] + p[i + 1:]))(next(x for x in range(q) if x not in regs))):
                    stats['viol_h2'] += 1
    return stats


if __name__ == "__main__":
    rng = random.Random(20261208)
    tot = {}
    for t in range(60):
        S = build(rng.choice((1, 2, 3, 4, 6)), rng)
        st = test(S)
        for k, v in st.items():
            tot[k] = tot.get(k, 0) + v
    print("q=5, n=5, 60 Mengen (OA + Zusatzpunkte):", tot)
    assert tot['viol_step1'] == 0 and tot['viol_h2'] == 0
    print("keine Verletzung von H2 oder H3-Schritt I")
