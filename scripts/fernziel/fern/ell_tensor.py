#!/usr/bin/env python3
"""Zeugenfilter TENSOR-AG (Auftrag IDEEN-FERN, 08.12.2026): Rang-Arrays aus Tensor-Codes C_0 (x) K^2.

T_i(x, y) = (x h_i, y h_i), h_i in K^(k0+1), n = 2 k0 + 1, t = n - 2, q = s + 1.
  Geschlecht 0 (RS-RATIONAL, Kontrolle): h_i = (1, a_i, ..., a_i^k0), n <= s (affine Punkte) .
  Geschlecht 1 (elliptisch):             h_i = (f_1(P_i), ..., f_{k0+1}(P_i)), f = 1, x, y, x^2, xy, x^3, ... (Basis von L((k0+1) O)),
                                         P_i affine rationale Punkte einer glatten Weierstrass-Kubik ueber F_s.
Gemessen: |A_T| (Rechenkern rangbau.c, exakte Aufzaehlung aller q^n Woerter), Exzess in Einheiten q^(t-1);
Vergleich: S_min, K4-Klassenschranke q^t + 2(q-1)q^(t-2), Formel RS-RATIONAL, beste Rang-Arrays aus r3r4/b2.
Aufruf (Repo-Wurzel): python3 scripts/fernziel/fern/ell_tensor.py [--out DIR] > docs/fernziel/fern/ell_tensor.txt
"""
import argparse
import itertools
import os
import random
import subprocess
import sys
import tempfile
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))


class Fs:
    """Kodierung wie rangbau.c."""
    def __init__(self, s):
        self.s = s
        p, e = {2: (2, 1), 3: (3, 1), 4: (2, 2), 5: (5, 1), 7: (7, 1), 8: (2, 3), 9: (3, 2)}[s]
        self.add = [[0] * s for _ in range(s)]
        self.mul = [[0] * s for _ in range(s)]
        for a in range(s):
            for b in range(s):
                da = [(a // p**i) % p for i in range(e)]
                db = [(b // p**i) % p for i in range(e)]
                self.add[a][b] = sum(((da[i] + db[i]) % p) * p**i for i in range(e))
                pr = [0] * 5
                for i in range(e):
                    for j in range(e):
                        pr[i + j] = (pr[i + j] + da[i] * db[j]) % p
                if s == 4:
                    pr[1] ^= pr[2]; pr[0] ^= pr[2]
                elif s == 8:
                    pr[2] ^= pr[4]; pr[1] ^= pr[4]; pr[1] ^= pr[3]; pr[0] ^= pr[3]
                elif s == 9:
                    pr[0] = (pr[0] + 2 * pr[2]) % 3
                self.mul[a][b] = sum(pr[i] * p**i for i in range(e))
        self.neg = [next(b for b in range(s) if self.add[a][b] == 0) for a in range(s)]

    def sum(self, xs):
        r = 0
        for x in xs:
            r = self.add[r][x]
        return r

    def prod(self, xs):
        r = 1
        for x in xs:
            r = self.mul[r][x]
        return r

    def pw(self, a, e):
        return self.prod([a] * e)


def s_min(s, n):
    e = n - 1
    return sum(comb(n, j) * s**j * (s ** (e - 2 * j) - 1) // (s - 1) for j in range(n + 1) if e - 2 * j >= 1)


def rs_formula(s, k):
    n, t = 2 * k + 1, 2 * k - 1
    return sum(comb(n, e) * s**e * (s ** (t - 2 * e) + 1) for e in range(k))


def curves(F):
    """Alle glatten Weierstrass-Kubiken y^2 + a1 xy + a3 y = x^3 + a2 x^2 + a4 x + a6 mit ihren affinen Punkten."""
    s = F.s
    res = []
    for a1, a3, a2, a4, a6 in itertools.product(range(s), repeat=5):
        pts, sing = [], False
        for x in range(s):
            x2 = F.mul[x][x]
            rhs = F.sum([F.mul[x2][x], F.mul[a2][x2], F.mul[a4][x], a6])
            for y in range(s):
                lhs = F.sum([F.mul[y][y], F.prod([a1, x, y]), F.mul[a3][y]])
                if lhs != rhs:
                    continue
                pts.append((x, y))
                # Partielle Ableitungen von f = y^2 + a1 xy + a3 y - x^3 - a2 x^2 - a4 x - a6
                fx = F.sum([F.mul[a1][y], F.neg[F.sum([x2, x2, x2])], F.neg[F.sum([F.mul[a2][x], F.mul[a2][x]])], F.neg[a4]])
                fy = F.sum([y, y, F.mul[a1][x], a3])
                if fx == 0 and fy == 0:
                    sing = True
        if not sing:
            res.append(((a1, a3, a2, a4, a6), pts))
    return res


def h_ell(F, P, m):
    x, y = P
    mon = [1, x, y, F.mul[x][x], F.mul[x][y], F.pw(x, 3), F.mul[F.mul[x][x]][y]]
    return mon[:m]


def h_rs(F, a, m):
    return [F.pw(a, j) for j in range(m)]


def run(exe, s, n, hs, out=None):
    D = n + 1
    m = D // 2
    lines = ["%d %d" % (s, n)]
    for h in hs:
        lines.append(" ".join(map(str, list(h) + [0] * m + [0] * m + list(h))))
    r = subprocess.run([exe], input="\n".join(lines) + "\n", capture_output=True, text=True)
    info = r.stderr.strip()
    size = int(info.split("|A_T|=")[1].split()[0])
    if out:
        with open(out, "w") as f:
            f.write(r.stdout)
    return size, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None, help="Verzeichnis fuer die besten elliptischen Arrays")
    ap.add_argument("--cells", default="3:5,4:5,4:7,5:5,5:7,5:9,7:5,7:7,8:7")
    ap.add_argument("--samples", type=int, default=12)
    args = ap.parse_args()
    exe = os.path.join(tempfile.gettempdir(), "rangbau_bin")
    subprocess.check_call(["gcc", "-O2", "-std=c99", "-o", exe, os.path.join(HERE, "rangbau.c")])
    b2 = {(2, 5): 45, (3, 5): 100, (4, 5): 165, (4, 7): 5285, (3, 7): 1900, (2, 7): 543}
    print("# TENSOR-AG: |A_T| fuer Tensor-Codes vom Geschlecht 0 (RS) und 1 (elliptisch); Einheit u = q^(t-1)")
    print("# Spalten: s n t q | q^t | S_min | K4 | RS (g=0; Formel) | elliptisch min/max ueber Proben | bestes Rang-Array b2")
    for cell in args.cells.split(","):
        s, n = map(int, cell.split(":"))
        q, t, k0 = s + 1, n - 2, (n - 1) // 2
        F = Fs(s)
        u = q ** (t - 1)
        ex = lambda N: "%d (%.3f u)" % (N, (N - q**t) / u)
        rs = "-"
        if n <= s:
            N, _ = run(exe, s, n, [h_rs(F, a, k0 + 1) for a in range(n)])
            f = rs_formula(s, k0)
            rs = ex(N) + (" = Formel" if N == f else " != Formel %d" % f)
        cs = [c for c in curves(F) if len(c[1]) >= n]
        rng = random.Random(1000 * s + n)
        rng.shuffle(cs)
        cs.sort(key=lambda c: -len(c[1]))  # stabil: Kurven mit vielen Punkten zuerst, sonst Zufall (fester Seed)
        best, worst, cnt = None, None, 0
        for coef, pts in cs[: args.samples]:
            P = rng.sample(pts, n)
            N, info = run(exe, s, n, [h_ell(F, p, k0 + 1) for p in P])
            cnt += 1
            if best is None or N < best[0]:
                best = (N, coef, P, info)
            if worst is None or N > worst[0]:
                worst = (N, coef, P, info)
        ell = "-"
        if best:
            ell = "%s / %s (%d Proben, %d Kurven mit >= n affinen Punkten)" % (ex(best[0]), ex(worst[0]), cnt, len(cs))
        print("s=%d n=%d t=%d q=%d | q^t=%d | S_min=%s | K4=%s | RS=%s | ell=%s | b2=%s" % (
            s, n, t, q, q**t, ex(s_min(s, n)), ex(q**t + 2 * (q - 1) * q ** (t - 2)), rs, ell,
            ex(b2[(s, n)]) if (s, n) in b2 else "-"), flush=True)
        if best:
            print("   beste Kurve (a1,a3,a2,a4,a6)=%s Punkte=%s | %s" % (best[1], best[2], best[3]), flush=True)
            if args.out:
                path = os.path.join(args.out, "ell_s%d_n%d.txt" % (s, n))
                run(exe, s, n, [h_ell(F, p, k0 + 1) for p in best[2]], out=path)


if __name__ == "__main__":
    main()
