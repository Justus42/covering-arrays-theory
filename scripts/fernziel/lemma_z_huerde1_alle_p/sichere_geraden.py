"""Safe lines of the normal curve K = {(1,t,t^2,t^3) : t in F_p} in PG(3,p).

Python 3.9+, standard library only, deterministic.

A line l = P(V) is safe iff every form u in the pencil V^perp has at most one
distinct root of f_u(t) = u0 + u1 t + u2 t^2 + u3 t^3 in F_p (i.e. l meets no
secant k_a k_b and no curve point).  We enumerate ALL lines of PG(3,p) as
pencils of forms in reduced row echelon form and test every element.

Checks per prime p:
  (1) number of safe lines and their classes: T_inf, imaginary chords
      q*(alpha t + beta), real axes <(t-a)^3,(t-b)^3> (a,b in P^1(F_p)),
      imaginary axes <(t-theta)^3,(t-theta^p)^3> cap F_p[t], sporadic.
  (2) maximum number of safe lines through a point, histogram over all points.
  (3) the closed formula per point
        p = 2 mod 3:  [P in T_inf] + [P on imag. chord] + C(#rational roots of g_P, 2)
        p = 1 mod 3:  [P in T_inf] + [P on imag. chord] + [g_P has a conjugate pair]
      where g_P(s) = -s^3 x0 + 3 s^2 x1 - 3 s x2 + x3 (osculating planes through P),
      compared with the enumeration at EVERY point.
  (4) free planes (|K cap pi_u| <= 1): number r of safe lines in the plane;
      list of free planes with r >= 3 compared with the osculating planes.
  (5) the plane x0 = 0 (osculating plane at infinity): safe lines in it,
      maximum through a point of the plane, number through P_inf = (0,0,0,1).
"""
import itertools
import sys
from math import comb


def inv(a, p):
    return pow(a, p - 2, p)


def norm(v, p):
    for x in v:
        if x % p:
            s = inv(x, p)
            return tuple(y * s % p for y in v)
    raise ValueError("zero vector")


def code(v, p):
    return v[0] + p * (v[1] + p * (v[2] + p * v[3]))


def rref2(r1, r2, p):
    """RREF of a rank-2 2x4 matrix, as a tuple of two tuples."""
    m = [list(r1), list(r2)]
    row = 0
    for col in range(4):
        piv = None
        for i in range(row, 2):
            if m[i][col] % p:
                piv = i
                break
        if piv is None:
            continue
        m[row], m[piv] = m[piv], m[row]
        s = inv(m[row][col], p)
        m[row] = [x * s % p for x in m[row]]
        for i in range(2):
            if i != row and m[i][col]:
                f = m[i][col]
                m[i] = [(x - f * y) % p for x, y in zip(m[i], m[row])]
        row += 1
        if row == 2:
            break
    assert row == 2
    return (tuple(m[0]), tuple(m[1]))


def all_rref_lines(p):
    """All 2-dim subspaces of F_p^4 in RREF."""
    rng = range(p)
    for c1 in range(4):
        for c2 in range(c1 + 1, 4):
            free1 = [j for j in range(c1 + 1, 4) if j != c2]
            free2 = [j for j in range(c2 + 1, 4)]
            for a in itertools.product(rng, repeat=len(free1)):
                r1 = [0, 0, 0, 0]
                r1[c1] = 1
                for j, x in zip(free1, a):
                    r1[j] = x
                for b in itertools.product(rng, repeat=len(free2)):
                    r2 = [0, 0, 0, 0]
                    r2[c2] = 1
                    for j, x in zip(free2, b):
                        r2[j] = x
                    yield (tuple(r1), tuple(r2)), (c1, c2)


def kernel_points(rows, pivots, p):
    """Projective points of the kernel of the RREF 2x4 matrix."""
    free = [j for j in range(4) if j not in pivots]
    basis = []
    for j in free:
        v = [0, 0, 0, 0]
        v[j] = 1
        for r, c in zip(rows, pivots):
            v[c] = (-r[j]) % p
        basis.append(v)
    b1, b2 = basis
    pts = [norm(b2, p)]
    for lam in range(p):
        pts.append(norm([(x + lam * y) % p for x, y in zip(b1, b2)], p))
    return pts


def poly_from_roots_cubed(a, p):
    """Coefficients (u0..u3) of (t-a)^3; a = None means infinity (form 1)."""
    if a is None:
        return (1, 0, 0, 0)
    return ((-a ** 3) % p, (3 * a * a) % p, (-3 * a) % p, 1)


def fp2(p):
    """Irreducible monic quadratics t^2 - s t + n, as (s, n)."""
    res = []
    for s in range(p):
        for n in range(p):
            if all((x * x - s * x + n) % p for x in range(p)):
                res.append((s, n))
    return res


def mul2(x, y, s, n, p):
    """(x0 + x1 w)(y0 + y1 w) with w^2 = s w - n."""
    a = x[0] * y[0]
    b = x[0] * y[1] + x[1] * y[0]
    c = x[1] * y[1]
    return ((a - c * n) % p, (b + c * s) % p)


def run(p):
    print(f"== p = {p}  (p mod 3 = {p % 3})")
    P1 = list(range(p)) + [None]
    # free flag for all p^4 coefficient vectors
    nroots = {}
    free = bytearray(p ** 4)
    reps = [v for v in itertools.product(range(p), repeat=4)
            if any(v) and v[next(i for i in range(4) if v[i])] == 1]
    assert len(reps) == p ** 3 + p ** 2 + p + 1
    for u in reps:
        k = sum(1 for t in range(p)
                if (u[0] + t * (u[1] + t * (u[2] + t * u[3]))) % p == 0)
        nroots[u] = k
        if k <= 1:
            for c in range(1, p):
                free[code(tuple(c * x % p for x in u), p)] = 1

    # (1) enumerate all lines (pencils of forms)
    safe = []
    total = 0
    for rows, piv in all_rref_lines(p):
        total += 1
        r1, r2 = rows
        if not free[code(r2, p)]:
            continue
        v = list(r1)
        ok = True
        for _ in range(p):
            if not free[code(v, p)]:
                ok = False
                break
            v = [(x + y) % p for x, y in zip(v, r2)]
        if ok:
            safe.append((rows, piv))
    assert total == (p * p + 1) * (p * p + p + 1)
    print(f"Geraden insgesamt: {total}")
    print(f"sichere Geraden: {len(safe)}")

    # reference classes
    T_inf = rref2((1, 0, 0, 0), (0, 1, 0, 0), p)
    quads = fp2(p)
    assert len(quads) == (p * p - p) // 2
    chords = set()
    imag_axes = set()
    for s, n in quads:
        q = (n % p, (-s) % p, 1, 0)
        tq = (0, n % p, (-s) % p, 1)
        chords.add(rref2(q, tq, p))
        # (t - w)^3 with w^2 = s w - n; coefficients in F_p[w]
        w = (0, 1)
        mw = (0, p - 1)
        one = (1, 0)
        c0 = mul2(mul2(mw, mw, s, n, p), mw, s, n, p)          # -w^3
        c1 = mul2((3, 0), mul2(w, w, s, n, p), s, n, p)        # 3 w^2
        c2 = mul2((p - 3, 0), w, s, n, p)                      # -3 w
        c3 = one
        alpha = tuple(c[0] for c in (c0, c1, c2, c3))
        beta = tuple(c[1] for c in (c0, c1, c2, c3))
        imag_axes.add(rref2(alpha, beta, p))
    real_axes = set()
    for i in range(len(P1)):
        for j in range(i + 1, len(P1)):
            real_axes.add(rref2(poly_from_roots_cubed(P1[i], p),
                                poly_from_roots_cubed(P1[j], p), p))
    assert len(chords) == (p * p - p) // 2
    assert len(imag_axes) == (p * p - p) // 2
    assert len(real_axes) == (p + 1) * p // 2
    cls = {"T_inf": 0, "imag_sehne": 0, "reelle_achse": 0,
           "imag_achse": 0, "sporadisch": 0}
    safe_rows = set()
    for rows, piv in safe:
        safe_rows.add(rows)
        if rows == T_inf:
            cls["T_inf"] += 1
        elif rows in chords:
            cls["imag_sehne"] += 1
        elif rows in real_axes:
            cls["reelle_achse"] += 1
        elif rows in imag_axes:
            cls["imag_achse"] += 1
        else:
            cls["sporadisch"] += 1
    print("Klassen: " + ", ".join(f"{k} {v}" for k, v in cls.items()))
    if p % 3 == 2:
        pred = {T_inf} | chords | real_axes
        print(f"Vorhersage Satz A' (T_inf + imag. Sehnen + reelle Achsen, "
              f"p^2+1 = {p * p + 1}): {'gleich' if pred == safe_rows else 'VERSCHIEDEN'}")
    else:
        pred = {T_inf} | chords | imag_axes
        print(f"Vorhersage Satz A (T_inf + imag. Sehnen + imag. Achsen, "
              f"p^2-p+1 = {p * p - p + 1}): {'gleich' if pred == safe_rows else 'VERSCHIEDEN'}")

    # (2) safe lines through each point; (4) safe lines in each plane
    through = {}
    inplane = {}
    lines_pts = []
    for rows, piv in safe:
        pts = kernel_points(rows, piv, p)
        lines_pts.append((rows, set(pts)))
        for P in pts:
            through[P] = through.get(P, 0) + 1
        r1, r2 = rows
        forms = [norm(r2, p)] + [norm([(x + l * y) % p for x, y in zip(r1, r2)], p)
                                 for l in range(p)]
        for u in forms:
            inplane[u] = inplane.get(u, 0) + 1
    allpts = reps  # same normalisation for points
    hist = {}
    for P in allpts:
        c = through.get(P, 0)
        hist[c] = hist.get(c, 0) + 1
    mx = max(hist)
    print(f"max. sichere Geraden durch einen Punkt: {mx}")
    print("Verteilung (Anzahl -> Punkte): "
          + ", ".join(f"{k}->{hist[k]}" for k in sorted(hist)))
    print(f"(p+3)/2 = {(p + 3) / 2}; Maximum darunter: {'ja' if mx < (p + 3) / 2 else 'nein'}")

    # (3) closed formula at every point
    chord_pts = set()
    for rows, s in lines_pts:
        if rows in chords:
            assert not (chord_pts & s), "two imaginary chords meet"
            chord_pts |= s
    tinf_pts = set(norm((0, 0, a, b), p) for a in range(p) for b in range(p)
                   if (a, b) != (0, 0))
    bad = 0
    for P in allpts:
        x0, x1, x2, x3 = P
        # binary cubic g(s, 1) with coefficient of s^3 = -x0
        g = [x3 % p, (-3 * x2) % p, (3 * x1) % p, (-x0) % p]
        rat = sum(1 for s in range(p)
                  if (g[0] + s * (g[1] + s * (g[2] + s * g[3]))) % p == 0)
        if g[3] == 0:
            rat += 1  # root at infinity
        # degree over the algebraic closure is 3 (as binary form); count
        # distinct rational roots including infinity
        if p % 3 == 2:
            ax = comb(rat, 2)
        else:
            ax = 1 if (rat == 1 and has_conj_pair(g, p)) else 0
        pred = (P in tinf_pts) + (P in chord_pts) + ax
        if pred != through.get(P, 0):
            bad += 1
    print(f"Punktformel an allen {len(allpts)} Punkten: "
          f"{'gilt' if bad == 0 else f'{bad} Abweichungen'}")
    if p % 3 == 2:
        n4 = hist.get(4, 0)
        print(f"Punkte mit 4 Geraden: {n4}; Vorhersage (p^2-p)(p+1)/6 = C(p+1,3) = "
              f"{comb(p + 1, 3)}: {'gleich' if n4 == comb(p + 1, 3) else 'VERSCHIEDEN'}")

    # (4) free planes
    osc = {norm(poly_from_roots_cubed(a, p), p): a for a in P1}
    rhist = {}
    big = {}
    for u in reps:
        if nroots[u] > 1:
            continue
        r = inplane.get(u, 0)
        rhist[r] = rhist.get(r, 0) + 1
        if r >= 3:
            big[u] = r
    print("freie Ebenen, r -> Anzahl: "
          + ", ".join(f"{k}->{rhist[k]}" for k in sorted(rhist)))
    okosc = set(big) == set(osc) and all(
        big[u] == (p + 1 if osc[u] is None else p) for u in osc)
    if p % 3 == 2:
        print(f"freie Ebenen mit r >= 3 = die p+1 Schmiegebenen "
              f"(r = p bzw. p+1 bei x0 = 0): {'ja' if okosc else 'nein'}")
    else:
        print(f"freie Ebenen mit r >= 3: {len(big)}; Schmiegebenen tragen r in "
              f"{sorted(set(inplane.get(u, 0) for u in osc))}")

    # (5) plane x0 = 0
    plane = (1, 0, 0, 0)
    inpl = [s for rows, s in lines_pts if all(P[0] == 0 for P in s)]
    assert len(inpl) == inplane.get(plane, 0)
    cnt = {}
    for s in inpl:
        for P in s:
            cnt[P] = cnt.get(P, 0) + 1
    pinf = (0, 0, 0, 1)
    print(f"Ebene x0 = 0: {len(inpl)} sichere Geraden, max. durch einen Punkt "
          f"der Ebene {max(cnt.values()) if cnt else 0}, durch P_inf {cnt.get(pinf, 0)}")


def has_conj_pair(g, p):
    """For a binary cubic with exactly one distinct rational root (counted on
    P^1), decide whether the remaining part is an irreducible quadratic."""
    # find the rational root and divide
    if g[3] == 0:
        # root at infinity; remaining polynomial g0 + g1 s + g2 s^2 (degree <= 2)
        q = g[:3]
    else:
        r = next(s for s in range(p)
                 if (g[0] + s * (g[1] + s * (g[2] + s * g[3]))) % p == 0)
        # synthetic division by (s - r)
        c3 = g[3]
        c2 = (g[2] + r * c3) % p
        c1 = (g[1] + r * c2) % p
        q = [c1, c2, c3]
    if q[2] % p == 0:
        return False  # remaining roots involve infinity / rational
    disc = (q[1] * q[1] - 4 * q[0] * q[2]) % p
    return disc != 0 and pow(disc, (p - 1) // 2, p) == p - 1


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        run(int(arg))
