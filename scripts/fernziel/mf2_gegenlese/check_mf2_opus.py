"""Gegenlese MF2 (Opus): unabhaengige Kontrolle von (1), (2), Satz-(3)-Kette.

Eigener Code, ohne check_mf.py / check.py. Mengen S = Lambda^{-1}(W) im
vollen Raum F_q^{q+2} (keine Quotientenbildung).
Teil A (q = 5): alle vollen Flaechen, globale Summen mit numpy
  (Jd, v, U, Sigma P, Gruppe 1 fuer mehrere A, (3), K3').
Teil B (q = 7, 11): Stichprobe voller Flaechen (Seed), lokale Pruefung
  von D_g = 1+k+e_g, h <= m_G-1, (1), (2), MF-Schranke fuer P(F).
Negativkontrolle NEG=1: Zuordnung zur Geraden mit groesserem e.
"""
import os
import random
import sys
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product

NEG = bool(os.getenv("NEG"))
FAIL = []


def fail(msg):
    FAIL.append(msg)


class Setup:
    def __init__(self, q, cols, W, L, label, S_np=None):
        self.q, self.cols, self.W, self.L, self.label = q, cols, W, L, label
        self.n = len(cols)
        self.S_np = S_np

    def inS(self, x):
        if self.S_np is not None:
            return bool(self.S_np[x])
        q = self.q
        y = tuple(sum(c[r] * v for c, v in zip(self.cols, x)) % q for r in range(3))
        return y in self.W


def build(setup):
    q, n = setup.q, setup.n

    @lru_cache(None)
    def flat_pts(i, j, a):
        out = []
        for u, w in product(range(q), repeat=2):
            x = list(a); x[i] = u; x[j] = w; x = tuple(x)
            if setup.inS(x):
                out.append(x)
        return tuple(out)

    @lru_cache(None)
    def full(i, j, a):
        p = flat_pts(i, j, a)
        m = len(p)
        if m == q:
            if len({x[i] for x in p}) != q or len({x[j] for x in p}) != q:
                fail(f"{setup.label}: Flaeche mit q Punkten keine Permutation")
            return True
        if m > setup.L or m == 0:
            fail(f"{setup.label}: Klasse (a) verletzt, m={m}")
        return False

    def fkey(i, j, x):
        a = list(x); a[i] = 0; a[j] = 0
        if i > j:
            i, j = j, i
        return (i, j, tuple(a))

    @lru_cache(None)
    def line_occ(d, a):
        cnt = 0
        for u in range(q):
            x = list(a); x[d] = u
            cnt += setup.inS(tuple(x))
        return cnt

    def lkey(d, x):
        a = list(x); a[d] = 0
        return (d, tuple(a))

    @lru_cache(None)
    def D(d, a):
        return sum(full(*fkey(d, c, a)) for c in range(n) if c != d)

    @lru_cache(None)
    def lam(d, a):
        s = 0
        for c in range(n):
            if c == d:
                continue
            F = fkey(d, c, a)
            if not full(*F):
                s += len(flat_pts(*F)) - 1
        return s

    @lru_cache(None)
    def r_of(F, d):
        # groesste Besetzung einer Geraden in F quer zu Richtung d
        i, j, a = F
        c = j if d == i else i
        best = 0
        for u in range(q):
            x = list(a); x[d] = u
            best = max(best, line_occ(*lkey(c, tuple(x))))
        return best

    return dict(flat_pts=flat_pts, full=full, fkey=fkey, line_occ=line_occ,
                lkey=lkey, D=D, lam=lam, r_of=r_of)


def local(setup, B, F, rng):
    """Lokale Pruefung fuer eine volle Flaeche F=(i,j,a). Gibt Daten zurueck."""
    q, n = setup.q, setup.n
    i, j, a = F
    fkey, full, flat_pts, D = B["fkey"], B["full"], B["flat_pts"], B["D"]
    # Geraden von F: i-Geraden (x_j = beta), j-Geraden (x_i = alpha)
    lines = []
    for v in range(q):
        x = list(a); x[j] = v; lines.append(B["lkey"](i, tuple(x)))
        x = list(a); x[i] = v; lines.append(B["lkey"](j, tuple(x)))
    others = [c for c in range(n) if c not in (i, j)]
    latin, trans_full = {}, {}
    for c in others:
        slices = [fkey(i, j, tuple(a[:c]) + (g,) + tuple(a[c + 1:])) for g in range(q)]
        tr = []
        for v in range(q):
            x = list(a); x[j] = v; tr.append(fkey(i, c, tuple(x)))
            x = list(a); x[i] = v; tr.append(fkey(j, c, tuple(x)))
        nfull_tr = sum(full(*G) for G in tr)
        latin[c] = nfull_tr == 2 * q and all(full(*G) for G in slices)
        trans_full[c] = nfull_tr
    k = sum(latin.values())
    e = {}
    for g in lines:
        d, ga = g
        e[g] = sum(full(*fkey(d, c, ga)) for c in others if not latin[c])
        if D(*g) != 1 + k + e[g]:
            fail(f"{setup.label}: (3) D_g != 1+k+e_g")
    E = sum(e.values())
    E_pairs = sum(trans_full[c] for c in others if not latin[c])
    if E != E_pairs:
        fail(f"{setup.label}: E != #Paare")
    P = sum(Fraction(B["lam"](*g), D(*g)) for g in lines)
    L = setup.L
    if P < Fraction(E * (q - 1 - L) ** 2, q * (k + 1) + E):
        fail(f"{setup.label}: MF-Schranke P(F) verletzt")
    free_dirs = [c for c in others if trans_full[c] == 0]
    sum_h = 0
    term1 = Fraction(0)
    term2 = Fraction(0)
    npos = 0
    tight = Fraction(0)
    for c in free_dirs:
        h = {}
        pts = 0
        for gam in range(q):
            if gam == a[c]:
                continue
            S_sl = flat_pts(*fkey(i, j, tuple(a[:c]) + (gam,) + tuple(a[c + 1:])))
            pts += len(S_sl)
            for y in S_sl:
                gi = B["lkey"](i, y)   # i-Gerade durch Projektion (x_j = y_j)
                gj = B["lkey"](j, y)
                gi = (gi[0], tuple(gi[1][:c]) + (a[c],) + tuple(gi[1][c + 1:]))
                gj = (gj[0], tuple(gj[1][:c]) + (a[c],) + tuple(gj[1][c + 1:]))
                if e[gi] == e[gj]:
                    g = gi if rng.random() < 0.5 else gj   # Gleichstand beliebig
                elif NEG:
                    g = gi if e[gi] > e[gj] else gj
                else:
                    g = gi if e[gi] < e[gj] else gj
                h[g] = h.get(g, 0) + 1
        if pts < q - 1:
            fail(f"{setup.label}: weniger als q-1 Punkte in freier Richtung")
        for g, hh in h.items():
            sum_h += hh
            d, ga = g
            G = fkey(d, c, ga)
            mG = len(flat_pts(*G))
            if full(*G):
                fail(f"{setup.label}: G voll in freier Richtung")
            if hh > mG - 1:
                fail(f"{setup.label}: h > m_G-1")
            r = B["r_of"](G, d)
            if hh * e[g] > r * (E - e[g]):
                fail(f"{setup.label}: (1) verletzt h={hh} e={e[g]} r={r} E={E}")
            if e[g] > 0:
                npos += hh
                if E > e[g]:
                    tight = max(tight, Fraction(hh * e[g], r * (E - e[g])))
                else:
                    tight = Fraction(10 ** 9)   # nur unter NEG moeglich
            Dg = D(*g)
            lhs = Fraction(hh, k + 1)
            t1 = Fraction(mG - 1, Dg)
            t2 = Fraction(r * E, (k + 1) * Dg)
            if lhs > t1 + t2:
                fail(f"{setup.label}: (2) verletzt")
            term1 += t1
            term2 += t2
    return dict(k=k, E=E, P=P, free=len(free_dirs), sum_h=sum_h, t1=term1,
                t2=term2, npos=npos, tight=tight, lines=lines)


def make_cols(q, n, rng, z0=None):
    while True:
        pts = rng.sample([(x, y) for x in range(q) for y in range(q)], n if z0 is None else n - 1)
        cols = [(x, y, 1) for x, y in pts]
        if z0 is not None:
            cols.append(z0)
        # Rang 3: (x,y) nicht alle kollinear
        (x0, y0), (x1, y1) = pts[0], pts[1]
        if any(((x1 - x0) * (y - y0) - (y1 - y0) * (x - x0)) % q for x, y in pts[2:]):
            return cols


def W_lines(q, eqs):
    W = set()
    for x, y in product(range(q), repeat=2):
        for (p, s, t) in eqs:   # p*x + s*y == t
            if (p * x + s * y - t) % q == 0:
                W.add((x, y, 0))
    return W


def part_A(q, cols, W, L, label, rng):
    import numpy as np
    n = len(cols)
    shape = (q,) * n
    y = [np.zeros(shape, dtype=np.int64) for _ in range(3)]
    for d, col in enumerate(cols):
        ar = np.arange(q).reshape([q if t == d else 1 for t in range(n)])
        for r in range(3):
            y[r] = y[r] + col[r] * ar
    code = (y[0] % q) * q * q + (y[1] % q) * q + (y[2] % q)
    mask = np.zeros(q ** 3, dtype=bool)
    for (u, v, w) in W:
        mask[u * q * q + v * q + w] = True
    S = mask[code]
    setup = Setup(q, cols, W, L, label, S_np=S)
    B = build(setup)
    Bq = q ** q
    d = int(S.sum()) - Bq
    J = n * (n - 1) // 2
    occ = [S.sum(axis=t, keepdims=True) for t in range(n)]
    T = sum((o > 0).astype(np.int64) for o in occ)
    tot_v = Fraction(0)
    vF = {}
    R = 0
    full_list = []
    R_l = 0
    Msz = max(int(o.max()) for o in occ)
    for i, j in combinations(range(n), 2):
        grid = (occ[i] > 0) & (occ[j] > 0) & (~S)
        # v in exakten Bruechen: Nenner t <= n; mit kgV rechnen
        lcm = 1
        for t in range(1, n + 1):
            lcm = lcm * t // __import__("math").gcd(lcm, t)
        w = np.where(grid, (2 * lcm) // np.maximum(T, 1), 0)
        vsum = w.sum(axis=(i, j))
        m = S.sum(axis=(i, j))
        R += int((m - 1).sum())
        it = np.nditer(m, flags=["multi_index"])
        for mm in it:
            idx = it.multi_index
            a = list(idx[:i]) + [0] + list(idx[i:])
            a = a[:j] + [0] + a[j:]
            a = tuple(a)
            vv = Fraction(int(vsum[idx]), lcm)
            tot_v += vv
            if int(mm) == q:
                if not B["full"](i, j, a):
                    fail(f"{label}: m=q aber nicht voll")
                vF[(i, j, a)] = vv
                full_list.append((i, j, a))
            else:
                B["full"](i, j, a)   # Klassenpruefung
                R_l += int(mm) - 1
                if vv > L * (int(mm) - 1):
                    fail(f"{label}: v(G) > L(m-1)")
    if R != J * d:
        fail(f"{label}: Sigma(m-1) != Jd")
    if tot_v < (q - 1) * Bq - (q + 1) * d:
        fail(f"{label}: K3' verletzt")
    # U: Summe r(G,g) ueber leichte G (m>=2), g in G mit D_g>0
    sum_r = 0
    for i, j in combinations(range(n), 2):
        m = S.sum(axis=(i, j))
        it = np.nditer(m, flags=["multi_index"])
        for mm in it:
            if int(mm) < 2 or int(mm) == q:
                continue
            idx = it.multi_index
            a = list(idx[:i]) + [0] + list(idx[i:])
            a = tuple(a[:j] + [0] + a[j:])
            G = (i, j, a)
            for dd in (i, j):
                oth = j if dd == i else i
                for u in range(q):
                    x = list(a); x[oth] = u
                    g = B["lkey"](dd, tuple(x))
                    if B["D"](*g) > 0:
                        if B["line_occ"](*g) != 1:
                            fail(f"{label}: Gerade mit D>0 traegt nicht genau 1 Punkt")
                        sum_r += B["r_of"](G, dd)
    U = max(Fraction(1), Fraction(sum_r, 4 * J * d))
    if U > Msz:
        fail(f"{label}: U > M")
    # lokale Daten aller vollen Flaechen
    loc = {F: local(setup, B, F, rng) for F in full_list}
    sumP = sum(x["P"] for x in loc.values())
    lam_tot = 0
    seen = set()
    for F in full_list:
        for g in loc[F]["lines"]:
            if g not in seen:
                seen.add(g)
                lam_tot += B["lam"](*g)
    if sumP != lam_tot:
        fail(f"{label}: Sigma P != Sigma lambda")
    if sumP > 2 * L * R_l:
        fail(f"{label}: (2) aus MF verletzt")
    worst = Fraction(0)
    for A in (Fraction(1, 2), Fraction(1), Fraction(q, 4)):
        g1 = [F for F in full_list if 4 * loc[F]["k"] < q and loc[F]["E"] < A]
        g2 = [F for F in full_list if 4 * loc[F]["k"] < q and loc[F]["E"] >= A]
        g3 = [F for F in full_list if 4 * loc[F]["k"] >= q]
        for F in g1:
            x = loc[F]
            if 4 * x["sum_h"] < q * q or 2 * x["free"] < q:
                fail(f"{label}: Gruppe 1 Zaehlung")
            if vF[F] > Fraction(8 * x["sum_h"], x["k"] + 1):
                fail(f"{label}: v(F) > 8 Sigma h/(k+1)")
        T1 = sum(loc[F]["t1"] for F in g1)
        T2 = sum(loc[F]["t2"] for F in g1)
        if T1 > sumP or T2 > A * sum_r:
            fail(f"{label}: Summation Gruppe 1")
        for F in g2:
            x = loc[F]
            if x["P"] < A * q / (32 * (x["k"] + 1)) or vF[F] > 64 * q / A * x["P"]:
                fail(f"{label}: Gruppe 2")
        for F in g3:
            if vF[F] > 8 * (q - 1):
                fail(f"{label}: Gruppe 3")
        rhs = (17 * L + 8 + 32 * A * U + 128 * q * L / A) * J * d
        if tot_v > rhs:
            fail(f"{label}: (3) verletzt bei A={A}")
        worst = max(worst, tot_v / (J * d))
    npos = sum(x["npos"] for x in loc.values())
    Epos = sum(1 for x in loc.values() if x["E"] > 0)
    print(f"A {label}: q={q} M={Msz} L={L} d={d} volle={len(full_list)} "
          f"E>0:{Epos} pos-e-Punkte={npos} U={float(U):.3f} "
          f"vbar={float(tot_v/(J*d)):.3f} SigmaP/(2L R_l)={float(sumP/(2*L*R_l)):.3f}")


def part_B(q, cols, W, L, label, rng, want):
    setup = Setup(q, cols, W, L, label)
    B = build(setup)
    n = len(cols)
    # Punkte von S: Loesung von Lambda x = w ueber 3 unabhaengige Spalten
    import itertools
    def solve(w):
        while True:
            x = [rng.randrange(q) for _ in range(n)]
            for tri in itertools.combinations(range(n), 3):
                M = [[cols[t][r] for t in tri] for r in range(3)]
                det = (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
                       + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % q
                if det:
                    break
            for t in tri:
                x[t] = 0
            y = [sum(cols[t][r] * x[t] for t in range(n)) % q for r in range(3)]
            rhs = [(w[r] - y[r]) % q for r in range(3)]
            for vals in product(range(q), repeat=3):
                if all(sum(M[r][s] * vals[s] for s in range(3)) % q == rhs[r] for r in range(3)):
                    for s, t in enumerate(tri):
                        x[t] = vals[s]
                    return tuple(x)
    Wl = sorted(W)
    got = 0
    seenF = set()
    stats = dict(F=0, Epos=0, npos=0, tight=Fraction(0), t2=0)
    tries = 0
    while got < want and tries < 10 * want:
        tries += 1
        x = solve(rng.choice(Wl))
        for i, j in combinations(range(n), 2):
            F = B["fkey"](i, j, x)
            if F in seenF or not B["full"](*F):
                continue
            seenF.add(F)
            res = local(setup, B, F, rng)
            stats["F"] += 1
            if res["E"] > 0:
                stats["Epos"] += 1
            if res["npos"] > 0:
                got += 1
            stats["npos"] += res["npos"]
            stats["tight"] = max(stats["tight"], res["tight"])
    print(f"B {label}: q={q} L={L} volle F geprueft={stats['F']} E>0:{stats['Epos']} "
          f"F mit pos-e-Zuordnung={got} pos-e-Punkte={stats['npos']} "
          f"max h e/(r(E-e))={stats['tight']}")


def main():
    rng = random.Random(20261215)
    # Teil A: q = 5, L = 2, W = zwei Geraden in z = 0
    q = 5
    W2 = W_lines(q, [(1, 0, 0), (0, 1, 0)])
    W2b = W_lines(q, [(1, 0, 1), (1, 1, 0)])
    confs = [("A1", make_cols(q, 7, rng), W2), ("A2", make_cols(q, 7, rng), W2b),
             ("A3-M2", make_cols(q, 7, rng, z0=(1, 2, 0)), W2),
             ("A4-M2", make_cols(q, 7, rng, z0=(1, 3, 0)), W2b)]
    for label, cols, W in confs:
        part_A(q, cols, W, 2, label, rng)
    # Teil B: q = 7 (drei Geraden, L = 3), q = 11 (vier Geraden, L = 4)
    W7 = W_lines(7, [(1, 0, 0), (0, 1, 0), (1, 1, 1)])
    W11 = W_lines(11, [(1, 0, 0), (0, 1, 0), (1, 1, 1), (1, 10, 3)])
    for r in range(2):
        part_B(7, make_cols(7, 9, rng), W7, 3, f"B7-{r}", rng, 15)
        part_B(7, make_cols(7, 9, rng, z0=(1, 2, 0)), W7, 3, f"B7-M-{r}", rng, 15)
    for r in range(2):
        part_B(11, make_cols(11, 13, rng), W11, 4, f"B11-{r}", rng, 10)
        part_B(11, make_cols(11, 13, rng, z0=(1, 2, 0)), W11, 4, f"B11-M-{r}", rng, 10)
    if FAIL:
        print(f"FEHLER: {len(FAIL)}")
        for f in sorted(set(FAIL))[:20]:
            print("  ", f)
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
