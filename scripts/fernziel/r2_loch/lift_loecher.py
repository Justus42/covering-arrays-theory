#!/usr/bin/env python3
"""Holes of the punctured lifts L_t(R), t = q-1, k = q+2: quotient method, validation, LIN-2D data.

For a word w in GF(q)^(q+2) let P_w be the interpolation polynomial (degree <= q-1) of the evaluation
columns; sigma(w) = (co_{q-3}, co_{q-2}, co_{q-1}, w_q, w_{q+1}). w is a row of L_t(R) iff sigma(w) lies in
Sigma = {(c, d, 0, a, b)}. Claim: H_c0 = q^(t-2) * h_c0, h_c0 = number of cosets of GF(q) g_c0 in GF(q)^5
missing Sigma + U_{b != c0} GF(q) g_b, g_i = sigma(e_i).

V1: brute-force validation for q = 5, 7 (full lift, CA check, direct hole count).
Main: LIN-2D lists q = 9, 25, 49, 81, 121; context table (phase7, Baer-v2 with v = q).
V2: brute force for LIN-2D q = 9, one evaluation and one extra puncture (C helper v2_brute.c).

Exact integer arithmetic only (numpy integer arrays, Python int, Fraction). Output is deterministic;
timings go to stderr only.

Usage:
  python3 scripts/fernziel/r2_loch/lift_loecher.py --out docs/fernziel/r2_loch/lift_loecher.txt \
      --lin2d-dir SCRATCH/lin2d [--build-dir SCRATCH/build] [--skip-121] [--v2]
"""
import argparse
import ctypes
import hashlib
import importlib.util
import itertools
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from math import comb

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from gen_general_tqv import GeneralGF  # noqa: E402
from phase7_lift import read_reps, m_rows, lift  # noqa: E402

OUT = []


def out(s=""):
    OUT.append(s)
    print(s, flush=True)


def log(s):
    print(f"[{time.strftime('%H:%M:%S')}] {s}", file=sys.stderr, flush=True)


# ---------------------------------------------------------------- field helpers
class F:
    def __init__(self, q):
        self.q = q
        self.gf = GeneralGF(q)
        self.ADD = np.array(self.gf.add, dtype=np.int64)
        self.MUL = np.array(self.gf.mul, dtype=np.int64)
        self.NEG = np.array([self.gf.add[a].index(0) for a in range(q)], dtype=np.int64)
        self.INV = np.array([0] + [self.gf.mul[a].index(1) for a in range(1, q)], dtype=np.int64)

    def add(self, a, b):
        return int(self.ADD[a, b])

    def mul(self, a, b):
        return int(self.MUL[a, b])

    def neg(self, a):
        return int(self.NEG[a])

    def inv(self, a):
        return int(self.INV[a])


def vandermonde_inverse(f):
    """Vinv with co = Vinv * w, V[x][j] = x^j (0^0 = 1); Gauss-Jordan over GF(q)."""
    q = f.q
    V = []
    for x in range(q):
        row, p = [], 1
        for _ in range(q):
            row.append(p)
            p = f.mul(p, x)
        V.append(row)
    A = [V[i][:] + [1 if i == j else 0 for j in range(q)] for i in range(q)]
    for col in range(q):
        piv = next(r for r in range(col, q) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        iv = f.inv(A[col][col])
        A[col] = [f.mul(iv, z) for z in A[col]]
        for r in range(q):
            if r != col and A[r][col] != 0:
                fac = f.neg(A[r][col])
                A[r] = [f.add(z, f.mul(fac, y)) for z, y in zip(A[r], A[col])]
    Vinv = [row[q:] for row in A]
    # check V * Vinv = I
    for i in range(q):
        for j in range(q):
            s = 0
            for l in range(q):
                s = f.add(s, f.mul(V[i][l], Vinv[l][j]))
            assert s == (1 if i == j else 0)
    return Vinv


def syndrome_generators(f, Vinv):
    q = f.q
    g = [(Vinv[q - 3][x], Vinv[q - 2][x], Vinv[q - 1][x], 0, 0) for x in range(q)]
    g.append((0, 0, 0, 1, 0))
    g.append((0, 0, 0, 0, 1))
    expect = [tuple(f.neg(z) for z in (f.mul(x, x), x, 1)) + (0, 0) for x in range(q)] + \
             [(0, 0, 0, 1, 0), (0, 0, 0, 0, 1)]
    return g, g == expect


# ---------------------------------------------------------------- quotient method
_LIB = None


def load_lib(build_dir):
    global _LIB
    os.makedirs(build_dir, exist_ok=True)
    so = os.path.join(build_dir, "quot_mark.so")
    subprocess.run(["gcc", "-O2", "-shared", "-fPIC", os.path.join(HERE, "quot_mark.c"), "-o", so],
                   check=True)
    lib = ctypes.CDLL(so)
    lib.count_marked.restype = ctypes.c_longlong
    lib.count_marked.argtypes = [ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p,
                                 ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p]
    _LIB = lib


def projector(f, gc):
    """Linear pr: GF(q)^5 -> GF(q)^4 with kernel GF(q) gc; returns function on (n,5) arrays."""
    j = next(i for i in range(5) if gc[i] != 0)
    ij = f.inv(gc[j])
    coef = [f.mul(gc[i], ij) for i in range(5)]
    others = [i for i in range(5) if i != j]

    def pr(Z):
        Z = np.asarray(Z, dtype=np.int64).reshape(-1, 5)
        cols = [f.ADD[Z[:, i], f.NEG[f.MUL[Z[:, j], coef[i]]]] for i in others]
        return np.stack(cols, axis=1)
    return pr


def h_one(f, sigma, g, c0):
    q = f.q
    pr = projector(f, g[c0])
    # sanity: kernel contains g_c0, pr is onto (images of g's span GF(q)^4 checked via rank below)
    assert not pr(np.array(g[c0])).any()
    P = np.ascontiguousarray(pr(sigma).astype(np.uint8))
    sh = []
    for b in range(q + 2):
        if b == c0:
            continue
        gb = np.array(g[b], dtype=np.int64)
        for mu in range(q):
            sh.append(f.MUL[mu, gb])
    S = pr(np.array(sh))
    code = ((S[:, 0] * q + S[:, 1]) * q + S[:, 2]) * q + S[:, 3]
    _, idx = np.unique(code, return_index=True)
    S = np.ascontiguousarray(S[np.sort(idx)].astype(np.uint8))
    addt = np.ascontiguousarray(f.ADD.astype(np.uint8))
    bm = np.empty(q ** 4, dtype=np.uint8)
    marked = _LIB.count_marked(q, addt.ctypes.data, len(P), P.ctypes.data, len(S), S.ctypes.data,
                               bm.ctypes.data)
    return q ** 4 - int(marked)


def quotient_h(f, reps, g):
    q = f.q
    sigma = np.array([(c, d, 0, a, b) for (c, d, a, b) in reps], dtype=np.int64)
    workers = 4 if q ** 4 * 4 < 3 * 10 ** 9 else 2
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda c0: h_one(f, sigma, g, c0), range(q + 2)))


# ---------------------------------------------------------------- checks on lists
def check_m(f, reps):
    q = f.q
    rows = np.array(m_rows(reps, q, f.gf), dtype=np.int64)
    k = q + 2
    unc = 0
    for i in range(k):
        for j in range(i + 1, k):
            cnt = np.bincount(rows[:, i] * q + rows[:, j], minlength=q * q)
            unc += int((cnt == 0).sum())
    return unc


def sha_file(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


# ---------------------------------------------------------------- formatting
def dec(fr, d=6):
    fr = Fraction(fr)
    sgn = "-" if fr < 0 else ""
    fr = abs(fr)
    n = (fr.numerator * 10 ** d * 2 + fr.denominator) // (2 * fr.denominator)  # round half up
    s = str(n).rjust(d + 1, "0")
    return f"{sgn}{s[:-d]}.{s[-d:]}"


def colname(q, c):
    return "a" if c == q else ("b" if c == q + 1 else str(c))


def bound_B(q, x):
    r = x % (q - 1)
    pi = r * (q - 1 - r)
    return -q * q * x + comb(q + 1, 2) * (q * x - pi)


def analyse(q, m, h):
    t = q - 1
    y = m - q * q
    x = y * q ** (t - 2)
    B = bound_B(q, x)
    res = []
    for c, hc in enumerate(h):
        H = q ** (t - 2) * hc
        res.append(dict(c=c, h=hc, frac=Fraction(hc, q ** 4), rho=Fraction(hc, q * q * y),
                        HB=Fraction(H, B)))
    return y, x, B, res


def report_full(name, q, m, h):
    y, x, B, res = analyse(q, m, h)
    t = q - 1
    out(f"--- {name}: q={q} t={t} k={q + 2} m={m} y=m-q^2={y} x=y*q^(t-2)  (x has {len(str(x))} digits)")
    out(f"    B2-H bound B = -q^2 x + C(q+1,2)(q x - pi_q(x)) has {len(str(B))} digits; "
        f"B/(q^2 x) = {dec(Fraction(B, q * q * x))}")
    groups = {}
    for r in res:
        groups.setdefault(r["h"], []).append(r["c"])
    ev = [r["h"] for r in res[:q]]
    if len(set(ev)) == 1:
        out(f"    evaluation columns 0..{q - 1}: all equal")
    else:
        out(f"    evaluation columns 0..{q - 1}: {len(set(ev))} distinct values")
    for hv in sorted(groups):
        cols = groups[hv]
        r = res[cols[0]]
        if len(cols) == q and cols == list(range(q)):
            cl = f"all evaluation columns 0..{q - 1}"
        else:
            cl = "columns " + ",".join(colname(q, c) for c in cols)
        out(f"    h={hv}  [{cl}]  h/q^4={dec(r['frac'])}  rho=h/(q^2 y)={r['rho']}={dec(r['rho'])}"
            f"  H/B={dec(r['HB'])}")
    mh = Fraction(sum(h), q + 2)
    out(f"    mean h = {mh} = {dec(mh)};  mean h/q^4 = {dec(mh / q ** 4)};  "
        f"mean rho = {mh / (q * q * y)} = {dec(mh / (q * q * y))}")
    out(f"    max rho = {max(r['rho'] for r in res)} = {dec(max(r['rho'] for r in res))};  "
        f"H/B min = {dec(min(r['HB'] for r in res))}, max = {dec(max(r['HB'] for r in res))}")
    return res


def context_line(name, q, m, h):
    y, x, B, res = analyse(q, m, h)
    mh = Fraction(sum(h), q + 2)
    ev = sorted(set(h[:q]))
    evs = str(ev[0]) if len(ev) == 1 else f"{min(ev)}..{max(ev)} ({len(ev)} distinct)"
    rh = [r["rho"] for r in res]
    hb = [r["HB"] for r in res]
    return (f"{name:<26} q={q:<3} m={m:<5} y={y:<5} h_eval={evs} h_a={h[q]} h_b={h[q + 1]} | "
            f"mean h/q^4={dec(mh / q ** 4)} mean rho={dec(mh / (q * q * y))} max rho={dec(max(rh))} "
            f"| H/B min={dec(min(hb))} max={dec(max(hb))}")


# ---------------------------------------------------------------- V1
def v1(f, reps, name):
    q = f.q
    t = q - 1
    k = q + 2
    n = k - 1
    T0 = time.time()
    rows_list = list(lift(reps, q, t, f.gf))
    text = "".join(" ".join(map(str, r)) + "\n" for r in rows_list)
    sha = hashlib.sha256(text.encode()).hexdigest()
    A = np.array(rows_list, dtype=np.int64)
    N = len(A)
    out(f"=== V1 {name}: q={q} t={t} k={k} m={len(reps)} N={N} (= m q^(t-2): {N == len(reps) * q ** (t - 2)})")
    enc = np.zeros(N, dtype=np.int64)
    for j in range(k):
        enc = enc * q + A[:, j]
    out(f"    distinct rows: {len(np.unique(enc)) == N}")
    # CA strength t
    miss = 0
    for cols in itertools.combinations(range(k), t):
        e = np.zeros(N, dtype=np.int64)
        for j in cols:
            e = e * q + A[:, j]
        miss += int((np.bincount(e, minlength=q ** t) == 0).sum())
    out(f"    CA check strength t={t}: {comb(k, t)} column sets x {q ** t} tuples, missing = {miss}")
    # syndromes of the rows lie in Sigma
    Vinv = vandermonde_inverse(f)
    co = []
    for jj in (q - 3, q - 2, q - 1):
        s = np.zeros(N, dtype=np.int64)
        for x in range(q):
            s = f.ADD[s, f.MUL[Vinv[jj][x], A[:, x]]]
        co.append(s)
    sig = set(zip(co[0].tolist(), co[1].tolist(), co[2].tolist(), A[:, q].tolist(), A[:, q + 1].tolist()))
    Sigma = {(c, d, 0, a, b) for (c, d, a, b) in reps}
    out(f"    sigma(row) in Sigma for all rows: {sig <= Sigma}; sigma(rows) = Sigma: {sig == Sigma}")
    # direct holes
    Hd = []
    for c0 in range(k):
        keep = [j for j in range(k) if j != c0]
        wt = [q ** p for p in range(n)]
        base = np.zeros(N, dtype=np.int64)
        for p, j in enumerate(keep):
            base += A[:, j] * wt[p]
        mark = np.zeros(q ** n, dtype=bool)
        mark[base] = True
        for p, j in enumerate(keep):
            b0 = base - A[:, j] * wt[p]
            for s in range(1, q):
                mark[b0 + ((A[:, j] + s) % q) * wt[p]] = True
        Hd.append(int(q ** n - mark.sum()))
    g, _ = syndrome_generators(f, Vinv)
    h = quotient_h(f, reps, g)
    Hq = [q ** (t - 2) * z for z in h]
    out(f"    H direct            = {Hd}")
    out(f"    q^(t-2) h quotient  = {Hq}")
    out(f"    equal: {Hd == Hq}")
    log(f"V1 {name} done in {time.time() - T0:.1f}s")
    return Hd, Hq, sha, h


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--lin2d-dir", required=True)
    ap.add_argument("--build-dir", default=None)
    ap.add_argument("--skip-121", action="store_true")
    ap.add_argument("--v2", action="store_true")
    args = ap.parse_args()
    build_dir = args.build_dir or tempfile.mkdtemp(prefix="lift_loecher_")
    load_lib(build_dir)
    T00 = time.time()

    out("# lift_loecher.txt -- holes of punctured lifts L_t(R), t = q-1, k = q+2 (exact integer arithmetic)")
    out("# generated by scripts/fernziel/r2_loch/lift_loecher.py (+ quot_mark.c, v2_brute.c)")
    out("# H_c = #holes of puncture c (radius-1 balls in GF(q)^(q+1)); h_c = quotient count; "
        "claim H_c = q^(t-2) h_c")
    out("# columns: 0..q-1 evaluation points (GeneralGF labels), a = column q, b = column q+1")
    out()

    # ---- g_i check
    out("=== syndrome generators g_i = sigma(e_i) by interpolation")
    for q in (5, 7, 8, 9, 11, 25, 49, 81, 121):
        if q == 121 and args.skip_121:
            continue
        f = F(q)
        g, ok = syndrome_generators(f, vandermonde_inverse(f))
        out(f"    q={q}: g_x == -(x^2, x, 1, 0, 0) for all x, g_q=(0,0,0,1,0), g_(q+1)=(0,0,0,0,1): {ok}")
    f5 = F(5)
    g5, _ = syndrome_generators(f5, vandermonde_inverse(f5))
    out(f"    q=5 explicit: {g5}")
    out()

    # ---- V1
    tab7 = [405769, 400967, 396165, 408170, 412972, 398566, 403368, 67228, 86436]
    tab_sha = "3b6030f0ce6afe9c80a2fd86fa8f55e4de923610daafb579e904e65715f1c12e"
    for q, fn in ((5, "data/phase7/R_q5_m34.txt"), (7, "data/phase7/R_q7_m68.txt")):
        f = F(q)
        reps = read_reps(os.path.join(ROOT, fn), q)
        Hd, Hq, sha, h = v1(f, reps, os.path.basename(fn))
        if q == 7:
            out(f"    multiset equal to ca-tools CA(163268;6,9,7) values {tab7}: {sorted(Hd) == sorted(tab7)}")
            out(f"    sorted ours  = {sorted(Hd)}")
            out(f"    sorted table = {sorted(tab7)}")
            out(f"    SHA-256 canonical text of this lift: {sha}")
            out(f"    SHA-256 table array CA_163268_6_9_7:  {tab_sha}  equal: {sha == tab_sha}")
        out()

    # ---- LIN-2D lists
    out("=== LIN-2D lists")
    spec = importlib.util.spec_from_file_location("lineare_listen_2d",
                                                  os.path.join(ROOT, "scripts/pruefer/lineare_listen_2d.py"))
    lin = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lin)
    os.makedirs(args.lin2d_dir, exist_ok=True)
    sums = {}
    for line in open(os.path.join(ROOT, "data/phase8_linear2d/SHA256SUMS")):
        hsh, nm = line.split()
        sums[nm] = hsh
    lin_specs = [(9, 3), (25, 5), (49, 7), (81, 9)] + ([] if args.skip_121 else [(121, 11)])
    lin_res = {}
    for q, s in lin_specs:
        T0 = time.time()
        f = F(q)
        m_exp = q * q + q * s - s
        repo = os.path.join(ROOT, f"data/phase8_linear2d/R_q{q}_lin_m{m_exp}.txt")
        if os.path.exists(repo):
            sh = sha_file(repo)
            okhash = sums.get(os.path.basename(repo)) == sh
            reps = read_reps(repo, q)
            same = sorted(reps) == lin.build(q, s)
            out(f"list q={q}: repo file {os.path.relpath(repo, ROOT)} sha256={sh} matches SHA256SUMS: {okhash}; "
                f"equals lineare_listen_2d.build({q},{s}): {same}")
        else:
            R = lin.build(q, s)
            p = os.path.join(args.lin2d_dir, f"R_q{q}_lin_m{len(R)}.txt")
            with open(p, "w") as fh:
                fh.write("\n".join(" ".join(map(str, r)) for r in R) + "\n")
            reps = read_reps(p, q)
            out(f"list q={q}: generated by lineare_listen_2d.build({q},{s}) (imported, unmodified), "
                f"sha256 of list file = {sha_file(p)}")
        unc = check_m(f, reps)
        out(f"    |R| = {len(reps)} = q^2+qs-s = {m_exp}: {len(reps) == m_exp};  M(R) uncovered pairs = {unc}")
        g, ok = syndrome_generators(f, vandermonde_inverse(f))
        h = quotient_h(f, reps, g)
        lin_res[q] = (reps, h)
        report_full(f"LIN-2D q={q}", q, len(reps), h)
        out()
        log(f"LIN-2D q={q} done in {time.time() - T0:.1f}s")

    # ---- context table
    out("=== context table (quotient method; phase7 lists, Baer-v2 lists with v = q, LIN-2D)")
    ctx = [("data/phase7/R_q5_m34.txt", 5), ("data/phase7/R_q7_m68.txt", 7), ("data/phase7/R_q8_m91.txt", 8),
           ("data/phase7/R_q9_m116.txt", 9), ("data/phase7/R_q11_m175.txt", 11),
           ("data/phase8_baer_v2/R_q9_v9_r1_m111.txt", 9), ("data/phase8_baer_v2/R_q25_v25_r2_m795.txt", 25),
           ("data/phase8_baer_v2/R_q49_v49_r3_m2905.txt", 49)]
    bsums = {}
    for line in open(os.path.join(ROOT, "data/phase8_baer_v2/SHA256SUMS")):
        hsh, nm = line.split()
        bsums[nm] = hsh
    lines = []
    for fn, q in ctx:
        f = F(q)
        p = os.path.join(ROOT, fn)
        reps = read_reps(p, q)
        note = ""
        if "baer" in fn:
            note = f" (SHA256SUMS ok: {bsums.get(os.path.basename(fn)) == sha_file(p)})"
        unc = check_m(f, reps)
        g, _ = syndrome_generators(f, vandermonde_inverse(f))
        h = quotient_h(f, reps, g)
        out(f"    {fn}: M(R) uncovered pairs = {unc}{note}; h = {h}")
        lines.append(context_line(os.path.basename(fn).replace(".txt", ""), q, len(reps), h))
    for q, (reps, h) in lin_res.items():
        lines.append(context_line(f"LIN-2D q={q}", q, len(reps), h))
    for ln in lines:
        out("    " + ln)
    out()

    # ---- V2
    if args.v2:
        out("=== V2: LIN-2D q=9 brute force (full lift, N = 105 * 9^6) vs quotient")
        q = 9
        f = F(q)
        reps, h = lin_res[9]
        exe = os.path.join(build_dir, "v2_brute")
        subprocess.run(["gcc", "-O2", "-fopenmp", os.path.join(HERE, "v2_brute.c"), "-o", exe], check=True)
        inp = f"{q} {q - 1} {{c0}} {len(reps)}\n" + " ".join(map(str, f.ADD.flatten().tolist())) + "\n" + \
              " ".join(map(str, f.MUL.flatten().tolist())) + "\n" + \
              "\n".join(" ".join(map(str, r)) for r in reps) + "\n"
        for c0 in (0, q):
            T0 = time.time()
            r = subprocess.run([exe], input=inp.replace("{c0}", str(c0)), capture_output=True, text=True,
                               check=True)
            rows, holes = (int(z.split("=")[1]) for z in r.stdout.split())
            out(f"    puncture {colname(q, c0)}: rows={rows} H_direct={holes}  9^6*h={q ** 6 * h[c0]}  "
                f"equal: {holes == q ** 6 * h[c0]}")
            log(f"V2 c0={c0} done in {time.time() - T0:.1f}s")
    else:
        out("=== V2: not run")
    out()
    with open(args.out, "w") as fh:
        fh.write("\n".join(OUT) + "\n")
    log(f"total {time.time() - T00:.1f}s")


if __name__ == "__main__":
    main()
