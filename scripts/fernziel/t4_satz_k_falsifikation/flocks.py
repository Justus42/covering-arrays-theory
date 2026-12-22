"""Flocks des quadratischen Kegels x0*x1 = x2^2 in PG(3,q), q ungerade.

Ebene pi_t: a_t x0 + b_t x1 + c_t x2 + x3 = 0. Kegelpunkte ohne Spitze:
(1, s^2, s, z) auf dem Erzeuger s und (0, 1, 0, z) auf dem Erzeuger oo.
Flock = die q Kegelschnitte pi_t ∩ K zerlegen K ohne Spitze, d.h. auf jedem
Erzeuger ist t -> (Hoehe von pi_t) eine Bijektion. In Sprache der miquelschen
Laguerre-Ebene L(q): q paarweise disjunkte Kreise.

Geprueft: Zerlegung (direkt, alle q(q+1) Punkte), Linearitaet (Rang der
Ebenenkoordinaten; linear <=> alle Ebenen durch eine Gerade <=> Rang 2).
"""
import sys
from gf import GF


def heights(F, a, b, c, t):
    q = F.q
    hs = []
    for s in range(q):
        v = F.add[F.add[a[t]][F.mul[b[t]][F.mul[s][s]]]][F.mul[c[t]][s]]
        hs.append(F.neg[v])
    hs.append(F.neg[b[t]])
    return hs


def is_flock(F, a, b, c):
    q = F.q
    cols = [set() for _ in range(q + 1)]
    for t in range(q):
        for g, h in enumerate(heights(F, a, b, c, t)):
            cols[g].add(h)
    return all(len(s) == q for s in cols)


def rank(F, rows):
    rows = [list(r) for r in rows]
    r = 0
    ncol = len(rows[0])
    for col in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][col]), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        iv = F.inv[rows[r][col]]
        rows[r] = [F.mul[iv][x] for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col]:
                f = rows[i][col]
                rows[i] = [F.sub[x][F.mul[f][y]] for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def nonsquare(F):
    return next(x for x in range(1, F.q) if not F.is_square[x])


def linear(F):
    m = nonsquare(F)
    a = list(range(F.q))
    b = [F.neg[F.mul[m][t]] for t in range(F.q)]
    c = [0] * F.q
    return a, b, c


def kantor_knuth(F, e=1):
    """a_t = t, b_t = -m t^(p^e), c_t = 0 (Halbkoerper-Flock, q nicht prim)."""
    m = nonsquare(F)
    a = list(range(F.q))
    b = [F.neg[F.mul[m][F.pow(t, F.p ** e)]] for t in range(F.q)]
    c = [0] * F.q
    return a, b, c


def ftw_search(F):
    """Alle (alpha, beta) mit a_t = t, c_t = alpha t^2, b_t = beta t^3, die einen Flock geben."""
    q = F.q
    found = []
    for al in range(q):
        for be in range(1, q):
            a = list(range(q))
            c = [F.mul[al][F.mul[t][t]] for t in range(q)]
            b = [F.mul[be][F.pow(t, 3)] for t in range(q)]
            if is_flock(F, a, b, c):
                found.append((al, be, rank(F, [[a[t], b[t], c[t], 1] for t in range(q)])))
    return found


def main():
    print("== Flocks des quadratischen Kegels (q ungerade) ==")
    for q in [5, 7, 9, 11, 13, 17, 25, 27]:
        F = GF(q)
        a, b, c = linear(F)
        lin_ok = is_flock(F, a, b, c)
        lin_rk = rank(F, [[a[t], b[t], c[t], 1] for t in range(q)])
        line = f"q={q:2d}: linear Flock={lin_ok} Rang={lin_rk}"
        if F.n > 1:
            a, b, c = kantor_knuth(F)
            line += f" | Kantor-Knuth Flock={is_flock(F, a, b, c)} Rang={rank(F, [[a[t], b[t], c[t], 1] for t in range(q)])}"
        if F.n == 1:
            fs = ftw_search(F)
            nonlin = [x for x in fs if x[2] > 2]
            line += f" | Form (t, beta t^3, alpha t^2): {len(fs)} Flocks, davon nichtlinear {len(nonlin)}"
            if nonlin:
                line += f", z.B. alpha={nonlin[0][0]} beta={nonlin[0][1]} Rang={nonlin[0][2]}"
        print(line)
    print("Lesart: Ein Flock ist eine Zerlegung der Punktmenge der miquelschen Ebene L(q) in q Kreise;")
    print("er liefert fuer q ungerade ein BLT-Menge/Viereck der Ordnung (q^2,q), keine Laguerre-Ebene der Ordnung q.")


if __name__ == "__main__":
    sys.exit(main())
