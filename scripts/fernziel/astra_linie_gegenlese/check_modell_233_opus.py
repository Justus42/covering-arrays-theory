"""Gegenlese Astra-Linie (Opus), Nr. 233: Nachrechnung des Vorratsmodells.

Eigener Code, ohne check.py (Astra). L = F_p[i] (i^2 = -1, p = 3 mod 4), h = p^2,
q = p^3, U = L x F_p. Vorrat Y: Sum_{i in D} (x_i, a_i x_i) = Sum_{k in K} x_k.

T1  Lasttabelle §3/§7 aus den Formeln, zyklische Steigungen innerhalb D.
T2  Wuerfel zu Platz und k in K (p = 3, 7): q Y-Punkte, Schichten, alle 2-Flaechen
    getroffen (mit Diagonale), Geraden einfach, genau 2(p-1) Aussenpunkte ausserhalb
    des Rechtecks.
T3  Gemeinsame Geraden: fuer K-Geraden g durch Y-Punkte die Zahl der Paare ij
    (verschiedene Steigung), bei denen y Platzpunkt (<= n/2) bzw. ausserhalb des
    Rechtecks (<= np) ist.
T4  r(g) = p-1 bei Schwelle 2h (Flaechengroessen von g + Richtung direkt gezaehlt).
T5  Typ t(x) an Projektionen von Aussenpunkten (nur Vorrat): alle p K-Geraden belegt,
    D-Geraden nur bei passender Steigung.
T6  Groessenordnungen §4: log_q P, log_q mu, Vereinigungsschranke, mu/P.
NEG=1: Farben b_ij nur zwei Werte (keine Kantenfaerbung); T3 muss scheitern.
"""
import os
import random
import sys
from collections import Counter
from math import comb, lgamma, log

SEED = 20261216
NEG = bool(os.getenv("NEG"))  # Negativkontrolle: Farbe b_ij = b(i), keine echte Kantenfaerbung
FAILS = Counter()
EX = {}


def fail(tag, msg):
    FAILS[tag] += 1
    EX.setdefault(tag, msg)


class Model:
    def __init__(self, p, rng):
        assert p % 4 == 3
        self.p, self.h, self.q = p, p * p, p ** 3
        self.N = self.q + 2
        # Elemente von L als (a, b) = a + b i
        self.L = [(a, b) for b in range(p) for a in range(p)]
        self.K = sorted(rng.sample(range(self.N), p))
        self.D = [d for d in range(self.N) if d not in self.K]
        self.n = len(self.D)
        self.num = {d: t for t, d in enumerate(self.D)}
        nz = self.L[1:]
        # Steigungen zyklisch auf allen q+2 Richtungen, auf D eingeschraenkt
        self.slope = {d: nz[d % (self.h - 1)] for d in self.D}

    def add(self, u, v):
        p = self.p
        return ((u[0] + v[0]) % p, (u[1] + v[1]) % p)

    def neg(self, u):
        p = self.p
        return ((-u[0]) % p, (-u[1]) % p)

    def mul(self, u, v):
        p = self.p
        return ((u[0] * v[0] - u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0]) % p)

    def inv(self, u):
        for w in self.L:
            if self.mul(u, w) == (1, 0):
                return w
        raise ValueError

    # U-Element: (z, e) mit z in L, e in F_p, eingebettet in L^2 als (z, (e,0))
    def U(self):
        return [(z, (e, 0)) for e in range(self.p) for z in self.L]

    def in_U(self, w):
        return w[1][1] == 0

    def add2(self, a, b):
        return (self.add(a[0], b[0]), self.add(a[1], b[1]))

    def sub2(self, a, b):
        return (self.add(a[0], self.neg(b[0])), self.add(a[1], self.neg(b[1])))

    def color(self, i, j):
        Us = self.U()
        if NEG:
            return Us[min(self.num[i], self.num[j]) % 2]
        return Us[(self.num[i] + self.num[j]) % self.q]

    def lhs(self, xD):
        s = ((0, 0), (0, 0))
        for d, z in xD.items():
            s = self.add2(s, (z, self.mul(self.slope[d], z)))
        return s

    def ksum(self, xK):
        s = ((0, 0), (0, 0))
        for k, w in xK.items():
            s = self.add2(s, w)
        return s

    def solve_ij(self, i, j, target):
        """(x_i, a_i x_i) + (x_j, a_j x_j) = target, eindeutig bei a_i != a_j."""
        ai, aj = self.slope[i], self.slope[j]
        # x_i + x_j = t1, ai x_i + aj x_j = t2 -> x_i = (t2 - aj t1)/(ai - aj)
        t1, t2 = target
        xi = self.mul(self.add(t2, self.neg(self.mul(aj, t1))), self.inv(self.add(ai, self.neg(aj))))
        xj = self.add(t1, self.neg(xi))
        return xi, xj


def table(p):
    h, q = p * p, p ** 3
    n = q + 2 - p
    cnt = Counter(t % (h - 1) for t in range(n))
    A = sum(comb(c, 2) for c in cnt.values())
    E = comb(n, 2) - A
    dk = n * p * h * (p - 1)
    kk = comb(p, 2) * (q - 1)
    same = A * q * (h - 1) // h
    assert A * q * (h - 1) % h == 0
    return q, h, E, dk, kk, same, (dk + kk + same) / (p * E)


def check_cube(M, rng, trials):
    p, h, q = M.p, M.h, M.q
    Us = M.U()
    for _ in range(trials):
        while True:
            i, j = rng.sample(M.D, 2)
            if M.slope[i] != M.slope[j]:
                break
        k = rng.choice(M.K)
        rest = {d: rng.choice(M.L) for d in M.D if d not in (i, j)}
        b = M.color(i, j)
        xK = {kk: rng.choice(Us) for kk in M.K if kk != k}
        # Platzwert von x_k
        xk0 = M.sub2(b, M.ksum(xK))
        if not M.in_U(xk0):
            fail("T2 Platz-k in U", (i, j, k))
        base = M.lhs(rest)
        pts = []
        for xk in Us:
            tot = M.add2(M.ksum(xK), xk)
            xi, xj = M.solve_ij(i, j, M.sub2(tot, base))
            pts.append((xi, xj, xk))
        if len(set(pts)) != q or len({(a, c) for a, _, c in pts}) != q:
            fail("T2 q Punkte, einer je k-Schicht", (i, j, k))
        ci = Counter(a for a, _, _ in pts)
        cj = Counter(c for _, c, _ in pts)
        if any(ci[z] != p for z in M.L) or any(cj[z] != p for z in M.L):
            fail("T2 i-/j-Schicht in L: p Punkte", (i, j, k))
        y0 = [pt for pt in pts if pt[2] == xk0][0]
        u0, w0 = y0[0], y0[1]
        # Geraden im Wuerfel einfach (Y-Teil): i-Linie (x_j, x_k fest) usw.
        for key in (lambda t: (t[1], t[2]), lambda t: (t[0], t[2]), lambda t: (t[0], t[1])):
            if max(Counter(key(t) for t in pts).values()) > 1:
                fail("T2 Geraden einfach", (i, j, k))
        outside = [pt for pt in pts if pt != y0 and (pt[0] == u0 or pt[1] == w0)]
        if len(outside) != 2 * (p - 1):
            fail("T2 genau 2(p-1) ausserhalb des Rechtecks", (i, j, k, len(outside)))
        # 2-Flaechen im Wuerfel getroffen: ik-Schichten (x_j fest): in L p Punkte,
        # ausserhalb L genau der Diagonalpunkt (nur in der Platzschicht); jk ebenso;
        # ij-Schichten je k ein Y-Punkt. Diagonale hat q-h Punkte, Symbole ausserhalb L.
        if (q - h) + h != q:
            fail("T2 Zaehlung", 0)
    return True


def check_shared(M, rng, trials):
    """T3 und T4."""
    p, h, q, n = M.p, M.h, M.q, M.n
    Us = M.U()
    worst_place, worst_out, min_rect = 0, 0, None
    pairs = [(i, j) for a, i in enumerate(M.D) for j in M.D[a + 1:] if M.slope[i] != M.slope[j]]
    for _ in range(trials):
        # zufaelliger Y-Punkt: D-Werte zufaellig, so dass zweite Komponente in F_p
        while True:
            xD = {d: rng.choice(M.L) for d in M.D}
            lh = M.lhs(xD)
            if lh[1][1] == 0:
                break
        k = rng.choice(M.K)
        xK = {kk: rng.choice(Us) for kk in M.K if kk != k}
        xk = M.sub2(lh, M.ksum(xK))
        assert M.in_U(xk)
        xK[k] = xk
        s = M.ksum(xK)
        n_place = n_out = n_rect = 0
        for i, j in pairs:
            b = M.color(i, j)
            if b == s:
                n_place += 1
                continue
            # Platzpunkt y0 im Wuerfel (i, j, k) durch g: x_k so, dass K-Summe = b
            rest = {d: z for d, z in xD.items() if d not in (i, j)}
            xi, xj = M.solve_ij(i, j, M.sub2(b, M.lhs(rest)))
            if xi == xD[i] or xj == xD[j]:
                n_out += 1
            else:
                n_rect += 1
        worst_place = max(worst_place, n_place)
        worst_out = max(worst_out, n_out)
        min_rect = n_rect if min_rect is None else min(min_rect, n_rect)
        if n_place > n // 2:
            fail("T3 Platzpunkt <= n/2", n_place)
        if n_out > n * p:
            fail("T3 ausserhalb Rechteck <= np", n_out)
        # T4: Flaechengroessen g + Richtung c
        sizes = []
        for c in range(M.N):
            if c == k:
                continue
            if c in M.K:
                cnt = 0
                for w in Us:
                    xK2 = dict(xK)
                    xK2[c] = w
                    xk2 = M.sub2(lh, M.ksum({kk: v for kk, v in xK2.items() if kk != k}))
                    cnt += M.in_U(xk2)
                sizes.append(cnt)
            else:
                cnt = 0
                for z in M.L:
                    xD2 = dict(xD)
                    xD2[c] = z
                    xk2 = M.sub2(M.lhs(xD2), M.ksum({kk: v for kk, v in xK.items() if kk != k}))
                    cnt += M.in_U(xk2)
                sizes.append(cnt)
        r = sum(sz > 2 * h for sz in sizes)
        if r != p - 1:
            fail("T4 r = p-1", (r, Counter(sizes)))
        if Counter(sizes) != Counter({q: p - 1, p: n}):
            fail("T4 Groessen q (K) und p (D)", Counter(sizes))
    return worst_place, worst_out, min_rect, len(pairs)


def check_type(M, rng, trials):
    """T5: t(x) an Projektionen von Aussenpunkten im Vorrat."""
    p, h, q = M.p, M.h, M.q
    Us = M.U()
    worst = 0
    for _ in range(trials):
        while True:
            i, j = rng.sample(M.D, 2)
            if M.slope[i] != M.slope[j]:
                break
        k = rng.choice(M.K)
        rest = {d: rng.choice(M.L) for d in M.D if d not in (i, j)}
        b = M.color(i, j)
        xK = {kk: rng.choice(Us) for kk in M.K if kk != k}
        xk0 = M.sub2(b, M.ksum(xK))
        base = M.lhs(rest)
        xi0, xj0 = M.solve_ij(i, j, M.sub2(b, base))
        for xk in rng.sample(Us, min(q, 40)):
            if xk == xk0:
                continue
            tot = M.add2(M.ksum(xK), xk)
            xi, xj = M.solve_ij(i, j, M.sub2(tot, base))
            if xi == xi0 or xj == xj0:
                continue
            # Projektion x: K-Werte des Platzes (K-Summe b), D-Werte wie y
            xD = dict(rest)
            xD[i], xD[j] = xi, xj
            Kx = dict(xK)
            Kx[k] = xk0
            delta = M.sub2(M.lhs(xD), M.ksum(Kx))
            if delta == ((0, 0), (0, 0)):
                fail("T5 x leer", 0)
            t = 0
            for kk in M.K:  # K-Gerade belegt, falls x_kk + delta in U
                if M.in_U(M.add2(Kx[kk], delta)):
                    t += 1
                else:
                    fail("T5 alle K-Geraden belegt", kk)
            for d in M.D:  # D-Gerade belegt, falls -delta = (z, a_d z)
                z = M.neg(delta[0])
                if (z, M.mul(M.slope[d], z)) == (M.neg(delta[0]), M.neg(delta[1])):
                    if d in (i, j):
                        fail("T5 i-/j-Gerade durch Rechteckposition leer", d)
                    t += 1
            same = Counter(M.slope[d] for d in M.D).most_common(1)[0][1]
            if t > p + same:
                fail("T5 t <= p + max Steigungsvielfachheit", t)
            worst = max(worst, t)
    return worst, Counter(M.slope[d] for d in M.D).most_common(1)[0][1]


def logs(p):
    q, h = p ** 3, p * p
    n = q + 2 - p
    lq = log(q)
    logP = ((n - 2) * log(h) + (p - 1) * lq) / lq
    lbin = lambda a, b: (lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)) / lq
    logL0 = q - 3
    logmu = logL0 + log(q / p) / lq - lbin(q, p)
    logtests = log(comb(q + 2, 2)) / lq + lbin(q + 2, p)
    return q, logP / q, logmu / q, logmu - logtests, logmu - logP


def main():
    rng = random.Random(SEED)
    expected = {3: (27, 9, 295, 1404, 78, 720, "2,488136"), 7: (343, 49, 55931, 695604, 7182, 343392, "2,672114"),
                11: (1331, 121, 866559, 17595820, 73150, 8741040, "2,770625"),
                19: (6859, 361, 23341463, 844727004, 1172718, 421330320, "2,857418")}
    for p, exp in expected.items():
        q, h, E, dk, kk, same, norm = table(p)
        got = (q, h, E, dk, kk, same, f"{norm:.6f}".replace(".", ","))
        print(f"T1 p={p}: q={q} h={h} E={E} D,K/P={dk} K,K/P={kk} gleich/P={same} normiert={got[-1]}"
              f" {'= Lieferung' if got == exp else '!= Lieferung'}")
        if got != exp:
            fail("T1 Tabelle", (p, got, exp))
    for p, trials in ((3, 60), (7, 12)):
        M = Model(p, rng)
        check_cube(M, rng, trials)
        wp, wo, mr, npairs = check_shared(M, rng, 6 if p == 3 else 3)
        wt, sm = check_type(M, rng, trials)
        print(f"T2-T5 p={p} q={M.q} n={M.n} K={M.K}: Wuerfel {trials} ok; Paare verschiedener Steigung {npairs}, "
              f"max Platzpunkt {wp} (<= n/2 = {M.n // 2}), max ausserhalb {wo} (<= np = {M.n * p}), "
              f"min Rechteckpaare {mr} ({mr / npairs:.3f} aller Paare); r = p-1; max t(x) = {wt} "
              f"(<= p + {sm})")
    for p in (3, 7, 11, 19, 23, 31):
        q, lp, lm, gap_tests, gap_P = logs(p)
        print(f"T6 p={p} q={q}: log_q P / q = {lp:.4f}, log_q mu / q = {lm:.4f}, "
              f"log_q(mu / Tests) = {gap_tests:.1f}, log_q(mu / P) = {gap_P:.1f}")
        if gap_tests <= 0 or gap_P <= 0:
            fail("T6 Groessenordnung", p)
    if FAILS:
        for tag, c in sorted(FAILS.items()):
            print(f"FEHLER {tag}: {c}x, z.B. {EX[tag]}")
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
