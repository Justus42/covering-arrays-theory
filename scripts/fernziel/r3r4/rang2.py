#!/usr/bin/env python3
"""R3R4-RECHNUNG Teil B: Rang-Klasse r = 2 (n = t + 2, D = n + 1, q = s + 1), s in {2, 3, 4}.

B1  Block-MDS: K^2 = F_{s^2}, Phi = Pruefmatrix eines (doppelt erweiterten) RS-Codes der Laenge n und
    Kodimension d = (n+1)/2 ueber F_{s^2}, als K-lineare Abbildung (ungerades n). Gerades n: d = n/2 und eine
    zusaetzliche K-Koordinate (Zufall, fester Seed, NPHI Proben).
B2  Lokale Suche nach kleinem |A_T| (feste Seeds, 20 Neustarts je Zelle, festes Zugbudget). Starts: Zufall,
    Block-MDS (B1), RS-RATIONAL (T_i(x,y) = (x h_i, y h_i), ungerades n; h_i Spalten der Pruefmatrix eines
    [n, n-k-1]-Codes ueber F_s: doppelt erweiterter RS fuer n <= s+1, sonst bester gefundener Code).
Ausgabe je Zelle: |A_T|, S, N_d, Unbedeckt, S_min, g = (S_min - |A_T|)/q^(t-1).
Aufruf (Repo-Wurzel): python3 scripts/fernziel/r3r4/rang2.py b1|b2 [--cells s:n,...] [--moves M] [--scratch DIR]
"""
import argparse
import itertools
import os
import random
import subprocess
import sys
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))


# ---------- Koerper F_s (Kodierung wie rang2_core.c) ----------
class Fs:
    def __init__(self, s):
        self.s = s
        if s == 4:
            def mul(a, b):
                a0, a1, b0, b1 = a & 1, a >> 1, b & 1, b >> 1
                return ((a0 & b0) ^ (a1 & b1)) | (((a0 & b1) ^ (a1 & b0) ^ (a1 & b1)) << 1)
            self.add = lambda a, b: a ^ b
            self.mul = mul
        else:
            self.add = lambda a, b: (a + b) % s
            self.mul = lambda a, b: (a * b) % s
        self.neg = {a: next(b for b in range(s) if self.add(a, b) == 0) for a in range(s)}
        self.inv = {a: next(b for b in range(s) if self.mul(a, b) == 1) for a in range(1, s)}


class Fs2:
    """F_{s^2} = F_s[th]/(th^2 - al th - be), Elemente (x, y) = x + y th."""

    def __init__(self, K):
        self.K = K
        s = K.s
        for al in range(s):
            for be in range(s):
                # th^2 = al th + be irreduzibel <=> x^2 - al x - be ohne Nullstelle
                if all(K.add(K.mul(x, x), K.neg[K.add(K.mul(al, x), be)]) != 0 for x in range(s)):
                    self.al, self.be = al, be
                    break
            else:
                continue
            break
        self.els = [(x, y) for x in range(s) for y in range(s)]

    def add(self, u, v):
        return (self.K.add(u[0], v[0]), self.K.add(u[1], v[1]))

    def mul(self, u, v):
        K = self.K
        x = K.add(K.mul(u[0], v[0]), K.mul(K.mul(u[1], v[1]), self.be))
        y = K.add(K.add(K.mul(u[0], v[1]), K.mul(u[1], v[0])), K.mul(K.mul(u[1], v[1]), self.al))
        return (x, y)

    def pw(self, u, e):
        r = (1, 0)
        for _ in range(e):
            r = self.mul(r, u)
        return r


def s_min(s, n):
    e = n - 1  # dim C = t + 1 = n - 1
    return sum(comb(n, j) * s**j * (s ** (e - 2 * j) - 1) // (s - 1) for j in range(n + 1) if e - 2 * j >= 1)


def block_mds_T(s, n, phi_rng=None):
    """T als Liste T[i][r][c] (D x 2 je i)."""
    K = Fs(s)
    L = Fs2(K)
    d = (n + 1) // 2 if n % 2 else n // 2
    pts = L.els  # s^2 affine Punkte, dazu unendlich
    assert n <= len(pts) + 1
    cols = []
    for i in range(n):
        if i < len(pts):
            a = pts[i]
            cols.append([L.pw(a, j) for j in range(d)])
        else:
            cols.append([(0, 0)] * (d - 1) + [(1, 0)])
    th = (0, 1)
    T = []
    for i in range(n):
        h = cols[i]
        c0 = [z for e in h for z in e]                     # h_i * 1
        c1 = [z for e in h for z in L.mul(e, th)]          # h_i * th
        rows = [[c0[r], c1[r]] for r in range(2 * d)]
        T.append(rows)
    if n % 2 == 0:
        for i in range(n):
            T[i].append([phi_rng.randrange(s), phi_rng.randrange(s)])
    return T


def kernel_min_dist(K, H, n):
    """Minimaldistanz von ker H (H: m x n ueber F_s) durch Aufzaehlung; None falls ker = 0."""
    s = K.s
    m = len(H)
    best = None
    # Basis des Kerns per Gauss
    M = [row[:] for row in H]
    pivc, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, m) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        iv = K.inv[M[r][c]]
        M[r] = [K.mul(iv, x) for x in M[r]]
        for i in range(m):
            if i != r and M[i][c]:
                f = K.neg[M[i][c]]
                M[i] = [K.add(x, K.mul(f, y)) for x, y in zip(M[i], M[r])]
        pivc.append(c)
        r += 1
    free = [c for c in range(n) if c not in pivc]
    basis = []
    for fc in free:
        v = [0] * n
        v[fc] = 1
        for i, pc in enumerate(pivc):
            v[pc] = K.neg[M[i][fc]]
        basis.append(v)
    for coef in itertools.product(range(s), repeat=len(basis)):
        if not any(coef):
            continue
        v = [0] * n
        for c, b in zip(coef, basis):
            if c:
                v = [K.add(x, K.mul(c, y)) for x, y in zip(v, b)]
        w = sum(1 for x in v if x)
        if w and (best is None or w < best):
            best = w
    return best


def rs_rational_T(s, n, seed=7, tries=3000):
    K = Fs(s)
    k = (n - 1) // 2
    m = k + 1
    if n <= s + 1:
        cols = [[K_pow(K, a, j) for j in range(m)] for a in range(min(n, s))]
        if n == s + 1:
            cols.append([0] * (m - 1) + [1])
        H = [[cols[i][j] for i in range(n)] for j in range(m)]
        dist = kernel_min_dist(K, H, n)
        how = "doppelt erweiterter RS"
    else:
        rng = random.Random(seed * 1000 + 10 * s + n)
        bestH, dist = None, -1
        for _ in range(tries):
            H = [[rng.randrange(s) for _ in range(n)] for _ in range(m)]
            dd = kernel_min_dist(K, H, n) or 0
            if dd > dist:
                bestH, dist = H, dd
        H = bestH
        how = "bester Zufallscode (%d Proben)" % tries
    T = []
    for i in range(n):
        h = [H[j][i] for j in range(m)]
        rows = [[h[j], 0] for j in range(m)] + [[0, h[j]] for j in range(m)]
        T.append(rows)
    return T, "%s, [%d,%d,%d]" % (how, n, n - m, dist)


def K_pow(K, a, j):
    r = 1
    for _ in range(j):
        r = K.mul(r, a)
    return r


class Core:
    def __init__(self, exe, s, n):
        self.p = subprocess.Popen([exe, str(s), str(n)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def ask(self, cmd, T):
        flat = " ".join(str(x) for Ti in T for row in Ti for x in row)
        self.p.stdin.write("%s %s\n" % (cmd, flat))
        self.p.stdin.flush()
        return self.p.stdout.readline().split()

    def a(self, T):
        return int(self.ask("A", T)[0])

    def full(self, T):
        v = [int(x) for x in self.ask("F", T)]
        return v

    def write(self, path, T):
        return int(self.ask("W " + path, T)[0])


def compile_core(scratch):
    os.makedirs(scratch, exist_ok=True)
    exe = os.path.join(scratch, "rang2_core")
    subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(HERE, "rang2_core.c")], check=True)
    return exe


def selftest(core, s, n, rng):
    """|A_T| des Kerns gegen direkte Rangrechnung in Python (kleine Zelle)."""
    K = Fs(s)
    q, D = s + 1, n + 1
    P = [(1, a) for a in range(s)] + [(0, 1)]
    bad = 0
    for _ in range(3):
        T = [[[rng.randrange(s) for _ in range(2)] for _ in range(D)] for _ in range(n)]
        cnt = 0
        for w in itertools.product(range(q), repeat=n):
            vecs = [[K.add(K.mul(T[i][r][0], P[w[i]][0]), K.mul(T[i][r][1], P[w[i]][1])) for r in range(D)] for i in range(n)]
            cnt += rank(K, vecs) < n
        bad += cnt != core.a(T)
    return bad == 0


def rank(K, rows):
    M = [r[:] for r in rows]
    rk = 0
    for c in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        iv = K.inv[M[rk][c]]
        M[rk] = [K.mul(iv, x) for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = K.neg[M[i][c]]
                M[i] = [K.add(x, K.mul(f, y)) for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk


def fmt_full(v, s, n):
    q, t = s + 1, n - 2
    A, Nd, unc, S = v[0], v[1:1 + n], v[1 + n], v[2 + n]
    sm = s_min(s, n)
    g = Fraction(sm - A, q ** (t - 1))
    nd = " ".join("N%d=%d" % (d + 1, x) for d, x in enumerate(Nd) if x)
    return A, S, sm, g, "|A|=%d S=%d S_min=%d S-S_min=%d g=%.4f %s unbedeckt=%d" % (A, S, sm, S - sm, float(g), nd, unc)


def b1(args, exe):
    print("# B1 Block-MDS (RS ueber F_{s^2}), r = 2", flush=True)
    for s, n in [(2, 3), (2, 5), (3, 5), (3, 7), (3, 9), (4, 5), (4, 7), (2, 4), (3, 6), (4, 6), (3, 8), (4, 8)]:
        core = Core(exe, s, n)
        if n % 2:
            T = block_mds_T(s, n)
            A, S, sm, g, line = fmt_full(core.full(T), s, n)
            print("s=%d n=%d t=%d q^t=%d | %s | S=S_min: %s" % (s, n, n - 2, (s + 1) ** (n - 2), line, S == sm), flush=True)
        else:
            rng = random.Random(500 + 10 * s + n)
            res = []
            for _ in range(args.nphi):
                T = block_mds_T(s, n, rng)
                res.append(fmt_full(core.full(T), s, n) + (T,))
            hitmin = sum(1 for r in res if r[1] == r[2])
            bestS = min(res, key=lambda r: (r[1], r[0]))
            bestA = min(res, key=lambda r: (r[0], r[1]))
            print("s=%d n=%d t=%d (gerade, +1 K-Koordinate, %d Proben) | S=S_min in %d Proben | min S: %s | min |A|: %s"
                  % (s, n, n - 2, args.nphi, hitmin, bestS[4], bestA[4]), flush=True)
        core.p.stdin.close()


def local_search(core, T, s, n, D, rng, moves):
    cur = core.a(T)
    for _ in range(moves):
        i = rng.randrange(n)
        T2 = [[row[:] for row in Ti] for Ti in T]
        if rng.randrange(10) < 8:
            r, c = rng.randrange(D), rng.randrange(2)
            T2[i][r][c] = (T2[i][r][c] + 1 + rng.randrange(s - 1)) % s if s != 4 else T2[i][r][c] ^ (1 + rng.randrange(3))
        else:
            c = rng.randrange(2)
            for r in range(D):
                T2[i][r][c] = rng.randrange(s)
        a2 = core.a(T2)
        if a2 <= cur:
            T, cur = T2, a2
    return T, cur


def b2(args, exe):
    cells = [tuple(map(int, c.split(":"))) for c in args.cells.split(",")]
    print("# B2 lokale Suche, r = 2; 20 Neustarts je Zelle, %s Zuege je Neustart" % args.moves, flush=True)
    os.makedirs(args.arrays, exist_ok=True)
    for s, n in cells:
        q, t, D = s + 1, n - 2, n + 1
        core = Core(exe, s, n)
        rng0 = random.Random(9000 + 10 * s + n)
        if s == 2 and n == 5:
            print("  Selbsttest Kern gegen Python-Rang:", "ok" if selftest(core, s, n, rng0) else "FEHLER", flush=True)
        starts = []
        has_b1 = n <= s * s + 1
        T_b1 = block_mds_T(s, n, random.Random(500 + 10 * s + n)) if has_b1 else None
        rr = None
        if n % 2:
            T_rr, how = rs_rational_T(s, n)
            rr = fmt_full(core.full(T_rr), s, n)
            pred = ""
            if n <= s + 1:
                k = (n - 1) // 2
                pred = " Formel %d" % sum(comb(n, e) * s**e * (s ** (t - 2 * e) + 1) for e in range(k))
            print("  s=%d n=%d RS-RATIONAL-Start (%s): %s%s" % (s, n, how, rr[4], pred), flush=True)
        if has_b1:
            b1v = fmt_full(core.full(T_b1), s, n)
            print("  s=%d n=%d Block-MDS-Start: %s" % (s, n, b1v[4]), flush=True)
        else:
            print("  s=%d n=%d Block-MDS: n > s^2 + 1, kein RS ueber F_{s^2}; Starts statt dessen Zufall" % (s, n), flush=True)
        kinds = ["zufall"] * 8 + (["blockmds"] if has_b1 else ["zufall"]) * 6 + (["rsrational"] * 6 if n % 2 else ["zufall"] * 6)
        best = None
        moves = int(args.moves)
        for run, kind in enumerate(kinds):
            rng = random.Random(10000 * s + 100 * n + run)
            if kind == "zufall":
                T = [[[rng.randrange(s) for _ in range(2)] for _ in range(D)] for _ in range(n)]
            elif kind == "blockmds":
                T = [[row[:] for row in Ti] for Ti in T_b1]
            else:
                T = [[row[:] for row in Ti] for Ti in T_rr]
            T, cur = local_search(core, T, s, n, D, rng, moves)
            if best is None or cur < best[0]:
                best = (cur, T, run, kind)
        v = fmt_full(core.full(best[1]), s, n)
        path = os.path.join(args.arrays, "rang2_s%d_n%d.txt" % (s, n))
        nw = core.write(path, best[1])
        print("s=%d n=%d t=%d q=%d | bestes |A_T| (Lauf %d, Start %s): %s | Bereich %s" % (
            s, n, t, q, best[2], best[3], v[4], "n <= s+1" if n <= s + 1 else "n > s+1"), flush=True)
        with open(path + ".T", "w") as f:
            f.write(" ".join(str(x) for Ti in best[1] for row in Ti for x in row) + "\n")
        core.p.stdin.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("part")
    ap.add_argument("--cells", default="2:5,2:6,2:7,2:8,3:5,3:6,3:7,3:8,4:5,4:6,4:7,4:8")
    ap.add_argument("--moves", default="1000")
    ap.add_argument("--nphi", type=int, default=200)
    ap.add_argument("--scratch", default="/tmp/claude-0/s/028171780149/scratchpad/rang2")
    ap.add_argument("--arrays", default="/tmp/claude-0/s/028171780149/scratchpad/rang2/arrays")
    args = ap.parse_args()
    exe = compile_core(args.scratch)
    if args.part == "b1":
        b1(args, exe)
    else:
        b2(args, exe)


if __name__ == "__main__":
    main()
