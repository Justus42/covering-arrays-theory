"""Gegenrechnung zu Satz E (Ebenenabschaelung) bei p = 11, 13, 17.

Fuer konstruierte W-Schichten mit wenigen Aussenpunkten zu einer Ebene Pi
wird geprueft (t_M = tatsaechliches Momentenfenster, exakt ueber alle Formen):
  E1   r > d  =>  t_M < r            (schaerfer als Dots r+d <= t)
  E2   r+d <= t_M  =>  G(T,u) = prod_R (T-u(w)) * G0(T,u|Pi) fuer alle u
  E3   r+d <= t_M  =>  W0 trifft jede Klasse jeder Sekante; tau_W = d
  Zusatz  r+d <= t_M  =>  W liegt in einer Ebene
Familien: (a) Dot §3 (p-1 kollinear + 1), alle h; (b) Opus Nr. 422 Satz 3
(p-2 kollinear + 2), j = d; (c) Suche (simuliertes Abkuehlen) nach W-Schichten
W = (g \\ Y) + R mit sicherer Gerade g, j = |Y| Loechern und d+j frei im Raum
liegenden Deckpunkten, fuer Kubik-, Kegelschnitt-, Zufalls- und §3-K; dann
Pruefung gegen ALLE affinen Ebenen.
"""
import random
import sys
from gf import (Config, check_layer, alpha, matching, moment_window, esym,
                polymul_e, dot, norm, sub, proj_points)

CAP = 9   # hoechster gepruefter Momentgrad (< p-1 fuer alle p hier)


def plane_pts(nvec, p):
    return [(a, b, c) for a in range(p) for b in range(p) for c in range(p)
            if dot(nvec, (a, b, c), p) == 0]


def off_pts(nvec, p):
    return [(a, b, c) for a in range(p) for b in range(p) for c in range(p)
            if dot(nvec, (a, b, c), p) != 0]


def is_planar(W, p):
    base = W[0]
    D = [sub(w, base, p) for w in W[1:]]
    for n in proj_points(p):
        if all(dot(n, x, p) == 0 for x in D):
            return True
    return False


def analyse(C, W, nvec, d, tag, stats):
    """Satz-E-Pruefung fuer W bzgl. der linearen Ebene n.w = 0."""
    p = C.p
    adj = check_layer(C, W)
    assert adj is not None, "keine W-Schicht"
    W0 = [w for w in W if dot(nvec, w, p) == 0]
    R = [w for w in W if dot(nvec, w, p) != 0]
    r = len(R)
    tM = moment_window(W, d, p, min(CAP, p - 2))
    tau = len(W) - alpha(adj)
    M = matching(adj)
    key = (tag, "r=%d" % r, "t_M>=r+d" if tM >= r + d else "t_M<r+d", "tau=%d" % tau)
    stats[key] = stats.get(key, 0) + 1
    # E1 (Kontraposition): r > d erzwingt Fenster < r
    if r > d:
        assert tM < r, ("E1 verletzt", tag, r, tM)
    if r + d <= tM:
        assert r <= d
        # E2: Faktorisierung an allen Formen
        for u in proj_points(p):
            G = esym([dot(u, w, p) for w in W], d, p)
            pred = polymul_e(esym([dot(u, w, p) for w in R], r, p),
                             esym([dot(u, w, p) for w in W0], d - r, p), p)[:d + 1]
            assert G == pred, ("E2 verletzt", tag)
        # E3: W0 deckt jede Sekantenklasse
        for u in C.sec:
            assert len({dot(u, w, p) for w in W0}) == p, ("E3 verletzt", tag)
        assert tau == d, ("tau != d trotz Satz E", tag, tau)
        assert is_planar(W, p), ("Zusatz: W nicht eben", tag)
    return r, tM, tau, M


# ---------- Familien --------------------------------------------------------

def fam_dot3(p, d, h):
    """Dot §3: K = {(1,t,0): t<=p-2} + (0,0,1); Pi = (x1 = 0)."""
    K = [(1, t, 0) for t in range(p - 1)] + [(0, 0, 1)]
    f = [t + h if t < h else t for t in range(p)]
    W0 = [(0, t, f[t]) for t in range(p)]
    R = [(1, t, t % h) for t in range(d)] if h else [(1, (t - 1) % p, t) for t in range(d)]
    return K, W0 + R, (1, 0, 0)


def fam_opus3(p, d, rng):
    """Opus Nr. 422 Satz 3, j = d, Ebene <z0, x1>; lambda_{c,2} per Suche."""
    K = [(1, t, 0) for t in range(p - 2)] + [(0, 0, 1), (1, p - 1, 1)]
    C = Config(K, p)
    x1, x2 = (0, 0, 1), (1, p - 1, 1)
    # Z(K) = {P1, P2}; nimm einen davon als z0
    for z0 in C.Z:
        fA = lambda w: w[2] % p
        if fA(z0) == 0:
            continue
        Cset = list(range(1, d + 1))
        sigma = {c: Cset[(i + 1) % d] for i, c in enumerate(Cset)}
        inv = pow(fA(x1), p - 2, p)
        g = [tuple(c * a % p for a in z0) for c in range(p) if c not in Cset]
        w1 = []
        for c in Cset:
            lam = (sigma[c] - c) * fA(z0) * inv % p
            w1.append(tuple((c * a + lam * b) % p for a, b in zip(z0, x1)))
        for _ in range(4000):
            w2 = [tuple((c * a + lam * b) % p for a, b in zip(z0, x2))
                  for c, lam in zip(Cset, [rng.randrange(1, p) for _ in Cset])]
            W = g + w1 + w2
            if check_layer(C, W) is not None:
                nvec = cross_n(z0, x1, p)
                return C, W, nvec
    return None


def cross_n(a, b, p):
    from gf import cross
    return cross(a, b, p)


def K_cubic(p):
    return [(1, t, t ** 3 % p) for t in range(p)]


def K_conic_minus(p):
    # Kegelschnitt y^2 = xz ohne (0,0,1): Punkte (1,t,t^2)
    return [(1, t, t * t % p) for t in range(p)]


def K_two_lines(p):
    # Graph von x^((p+1)/2): zwei Geraden y = x, y = -x; keine reiche Spalte
    return [(1, x, pow(x, (p + 1) // 2, p)) for x in range(p)]


def K_random_graph(p, rng):
    while True:
        f = [rng.randrange(p) for _ in range(p)]
        K = [(1, x, f[x]) for x in range(p)]
        try:
            C = Config(K, p)
        except AssertionError:
            continue
        if C.Z:
            return K


def anneal_cover(C, z0, holes, nR, rng, iters):
    """W = (g \\ Y) + R: g = F_p z0 sichere Gerade, Y = Loecher, R (nR Punkte) frei im Raum.

    Simuliertes Abkuehlen nur ueber R; Kosten = ungedeckte Sekantenklassen + (G)-Verstoesse.
    """
    p = C.p
    g = [tuple(c * a % p for a in z0) for c in range(p) if c not in holes]
    gset = set(tuple(c * a % p for a in z0) for c in range(p))
    space = [(a, b, c) for a in range(p) for b in range(p) for c in range(p)
             if (a, b, c) not in gset]
    sec, Kset = C.sec, C.Kset
    cnt = [[0] * p for _ in sec]
    for i, u in enumerate(sec):
        for w in g:
            cnt[i][dot(u, w, p)] += 1

    def gv(x, others):
        c = 0
        for y in others:
            P = norm(sub(x, y, p), p)
            if P is None or P in Kset:
                c += 1
        return c

    R = rng.sample(space, nR)
    for i, u in enumerate(sec):
        for w in R:
            cnt[i][dot(u, w, p)] += 1
    cost = sum(row.count(0) for row in cnt) + sum(gv(R[i], g + R[i + 1:]) for i in range(nR))
    T = 1.0
    for _ in range(iters):
        if cost == 0:
            return g + R
        i = rng.randrange(nR)
        new = rng.choice(space)
        if new in R:
            continue
        old = R[i]
        others = g + R[:i] + R[i + 1:]
        delta = gv(new, others) - gv(old, others)
        for k, u in enumerate(sec):
            a, b = dot(u, old, p), dot(u, new, p)
            if a != b:
                delta += (cnt[k][a] == 1) - (cnt[k][b] == 0)
        if delta <= 0 or rng.random() < pow(2.718281828, -delta / T):
            for k, u in enumerate(sec):
                cnt[k][dot(u, old, p)] -= 1
                cnt[k][dot(u, new, p)] += 1
            R[i] = new
            cost += delta
        T = max(0.05, T * 0.999)
    return g + R if cost == 0 else None


def all_planes(C, W, d, tag, stats):
    """Satz E fuer jede affine Ebene: E1-Kontraposition und, wo r+d <= t_M, E2/E3/Zusatz."""
    p = C.p
    tM = moment_window(W, d, p, min(CAP, p - 2))
    adj = check_layer(C, W)
    tau = len(W) - alpha(adj)
    rmin, applied, rs = len(W), 0, set()
    for n in proj_points(p):
        vals = [dot(n, w, p) for w in W]
        for c in set(vals):
            r = sum(1 for v in vals if v != c)
            rmin = min(rmin, r)
            if r > d:
                assert tM < r, ("E1 verletzt", tag, r, tM)
            if r + d <= tM:
                w0 = W[vals.index(c)]
                Wt = [sub(w, w0, p) for w in W]
                analyse(C, Wt, n, d, tag + "-ebene", stats)
                applied += 1
                rs.add(r)
    planar = is_planar(W, p)
    key = (tag, "rmin=%d" % rmin, "t_M>=rmin+d" if tM >= rmin + d else "t_M<rmin+d",
           "tau=%d" % tau, "eben" if planar else "nicht eben")
    stats[key] = stats.get(key, 0) + 1
    return rmin, tM, tau, planar, applied, tuple(sorted(rs))


def main():
    rng = random.Random(20261227)
    stats = {}
    out = []
    # (a) Dot §3
    for p in (11, 13, 17):
        for d in (2, 3):
            for h in range(d + 1):
                K, W, n = fam_dot3(p, d, h)
                C = Config(K, p)
                r, tM, tau, M = analyse(C, W, n, d, "dot3", stats)
                all_planes(C, W, d, "dot3-alle", stats)
                out.append(f"dot3 p={p} d={d} h={h}: r={r} t_M={tM} tau={tau} M={M}")
    # (b) Opus Satz 3
    for p in (11, 13, 17):
        for d in (2, 3):
            if p < 3 * d + 1:
                continue
            res = fam_opus3(p, d, rng)
            assert res is not None
            C, W, n = res
            r, tM, tau, M = analyse(C, W, n, d, "opus3", stats)
            all_planes(C, W, d, "opus3-alle", stats)
            out.append(f"opus3 p={p} d={d}: r={r} t_M={tM} tau={tau} M={M}")
    # (c) sichere Gerade mit j Loechern, d+j Deckpunkte frei im Raum
    budget = {11: (5, 6000), 13: (4, 6000), 17: (3, 6000)}
    for p in (11, 13, 17):
        reps, iters = budget[p]
        Ks = [("kubik", K_cubic(p)), ("kegel-1", K_conic_minus(p)),
              ("zufall", K_random_graph(p, rng)), ("2geraden", K_two_lines(p)),
              ("dot3", fam_dot3(p, 2, 0)[0])]
        for name, K in Ks:
            C = Config(K, p)
            for d in (2, 3):
                for j in range(0, d + 1):
                    found, res = 0, []
                    for rep in range(reps):
                        z0 = C.Z[rep % len(C.Z)]
                        holes = rng.sample(range(p), j)
                        W = anneal_cover(C, z0, holes, d + j, rng, iters)
                        if W is None:
                            continue
                        found += 1
                        res.append(all_planes(C, W, d, "gerade", stats))
                    summ = sorted({(x[0], x[1], x[2], x[3]) for x in res})
                    rset = sorted(set().union(*[set(x[5]) for x in res])) if res else []
                    out.append(f"gerade p={p} K={name} |Z|={len(C.Z)} n(2d)={C.n_of(2*d)} d={d} j={j}: "
                               f"gefunden {found}/{reps}; (r_min, t_M, tau, eben) = {summ}; "
                               f"Ebenen mit r+d<=t_M: {sum(x[4] for x in res)}, dort r in {rset}")
    print("\n".join(out), flush=True)
    print("Zusammenfassung (Schluessel): Anzahl")
    for k in sorted(stats):
        print(" ", k, stats[k])
    print("Satz E: keine Verletzung von E1/E2/E3/Zusatz in allen Faellen.")


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
