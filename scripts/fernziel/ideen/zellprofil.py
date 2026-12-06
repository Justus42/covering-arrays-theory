#!/usr/bin/env python3
"""Cell profile of R2 witness arrays: E2, X_c, H_c, r_c and the inequalities Z1, Z2, ZP, ZP', R2K.

Setting (cell R2): q odd, k = q+2, t = q-1 = k-3, N = q^t + x, n = k-1, J = C(q+1,2), V = q^2+q-1,
pi_q(x) = (x mod (q-1)) (q-1 - (x mod (q-1))).
  cell(S, tau): S 3-subset of columns, tau in Q^([k]\\S); 1+z rows; n_a, n_b, n_c = distinct symbols
  in the columns of S; e2 = (n_a-1)(n_b-1) + (n_a-1)(n_c-1) + (n_b-1)(n_c-1); E2 = sum e2.
  Puncture c: H_c = #words of Q^n at distance >= 2 from all punctured rows; M'_c = #distinct punctured
  rows, r_c = N - M'_c; X_c = sum over 2-flats F of Q^n of (a_F-1)(b_F-1) (computed from the
  deduplicated punctured rows, independent of the cell computation). Identity: sum_c X_c = E2.
  (Z1) H_c <= -(q^2-J)(x-r_c) + X_c      (Z2) H_c <= X_c
  (ZP) q^t(q^3-V) <= (V+kq^3)x + 2qE2    (ZP') q^t(q^3-V) <= (V+kq^2)x + q^2(q-1)R + 2qE2, R = sum r_c
  (R2K) q^t(q^3-V) <= (V+kq^4)x - kq^2(q+1)pi_q(x)

Witnesses:
  (a) rank arrays A_T (rang_common.py convention), q = 3 and q = 5, seeds 2026120501..03, exact;
      N, x, array sha256 compared with REF of rang_exakt.py (R2_LOCH_DATEN section 8).
  (b) rank arrays q = 9, 17 (T seed 2026120601), cell sample exactly as rang_mc.py (sample seed
      2026120602; the n_v hole draws are consumed first, so the cells are those of rang_mc.txt).
  (c) lifts L_t(R) of data/phase7/R_q5_m34.txt and R_q7_m68.txt (phase7_lift.lift).
  (d) first q = 3 rank array + 5 copies of its first row + 3 copies of its last row.
Exact integer arithmetic; decimals are rounded (half-even) renderings of exact rationals.

usage: python3 scripts/fernziel/ideen/zellprofil.py --out docs/fernziel/ideen/zellprofil.txt \\
           --build-dir SCRATCH [--threads 2]
The C helper rang_core.c is compiled (by rang_common.core_binary) into --build-dir.
"""
import argparse
import hashlib
import itertools as it
import os
import random
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from math import comb

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
R2 = os.path.join(ROOT, 'scripts', 'fernziel', 'r2_loch')
sys.path.insert(0, R2)
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import rang_common as rc  # noqa: E402
from rang_exakt import REF  # noqa: E402
from gen_general_tqv import GeneralGF  # noqa: E402
from phase7_lift import read_reps, lift  # noqa: E402

RANK_SEEDS = (2026120501, 2026120502, 2026120503)
MC_TSEED, MC_SSEED = 2026120601, 2026120602
MC_NV = {9: 20000, 17: 4000}          # hole draws of rang_mc.py (consumed, not evaluated)
MC_NC = {9: 20000, 17: 4000}
LIFT_SHA_Q7 = '3b6030f0ce6afe9c80a2fd86fa8f55e4de923610daafb579e904e65715f1c12e'  # lift_loecher.py
LIFT_H = {5: [1275, 1200, 1325, 1250, 1200, 0, 350],                      # lift_loecher.txt (V1)
          7: [405769, 400967, 396165, 408170, 412972, 398566, 403368, 67228, 86436]}
CL4 = ['single', 'line', 'perm3', 'other']
L = []
FAIL = []


def out(s=''):
    L.append(s)


def fx(fr, d=4):
    """Fraction -> fixed-point string with d decimals, half-even rounding (exact)."""
    fr = Fraction(fr)
    neg = fr < 0
    a = abs(fr) * 10 ** d
    M, r = divmod(a.numerator, a.denominator)
    if 2 * r > a.denominator or (2 * r == a.denominator and M % 2):
        M += 1
    s = str(M).rjust(d + 1, '0')
    s = s[:-d] + '.' + s[-d:] if d else s
    return ('-' if neg and M else '') + s


def cdiv(a, b):
    return -((-a) // b)


def consts(q):
    k, t, n = q + 2, q - 1, q + 1
    return k, t, n, comb(q + 1, 2), q * q + q - 1


def pi_q(q, x):
    r = x % (q - 1)
    return r * (q - 1 - r)


def lhs(q):
    k, t, n, J, V = consts(q)
    return q ** t * (q ** 3 - V)


def r2k_rhs(q, x):
    k, t, n, J, V = consts(q)
    return (V + k * q ** 4) * x - k * q * q * (q + 1) * pi_q(q, x)


def x_r2k(q):
    """smallest x' >= 0 with R2K; f(x) <= (V+kq^4)x, so start at ceil(LHS/(V+kq^4))."""
    k, t, n, J, V = consts(q)
    A = V + k * q ** 4
    x = max(0, cdiv(lhs(q), A))
    while r2k_rhs(q, x) < lhs(q):
        x += 1
    return x


def text_sha(A):
    return hashlib.sha256(''.join(' '.join(map(str, r)) + '\n' for r in A.tolist()).encode('ascii')).hexdigest()


def enc(A, cols, q):
    e = np.zeros(A.shape[0], dtype=np.int64)
    for j in cols:
        e = e * q + A[:, j]
    return e


def distinct_per_key(key, col, q, nkeys):
    u = np.unique(key * q + col)
    return np.bincount(u // q, minlength=nkeys).astype(np.int64)


# ------------------------------------------------------------------ exact evaluation
def evaluate(name, q, A, refs=None, cross_classify=False):
    k, t, n, J, V = consts(q)
    N = A.shape[0]
    x = N - q ** t
    assert A.shape[1] == k
    out(f'### {name}')
    out(f'q {q} k {k} t {t} N {N} x {x} array_sha256 {text_sha(A)}')
    if refs:
        for s in refs:
            out('  ' + s)
    # coverage, strength t (direct)
    miss = 0
    for cols in it.combinations(range(k), t):
        miss += int((np.bincount(enc(A, cols, q), minlength=q ** t) == 0).sum())
    out(f'coverage strength {t}: {comb(k, t)} column sets x {q ** t} tuples, missing = {miss}')
    if miss:
        FAIL.append(f'{name}: coverage missing {miss}')
    # cells
    nk = q ** t
    tot_cells = dict.fromkeys(CL4, 0)
    tot_z = dict.fromkeys(CL4, 0)
    tot_e2 = dict.fromkeys(CL4, 0)
    planeperm = [0, 0, 0]
    zsum_ok = True
    E2 = 0
    xc_cells = [0] * k
    cls_mismatch = 0
    for S in it.combinations(range(k), 3):
        rest = [i for i in range(k) if i not in S]
        key = enc(A, rest, q)
        m = np.bincount(key, minlength=nk).astype(np.int64)
        if int((m - 1).sum()) != x or int(m.min()) < 1:
            zsum_ok = False
        nn = [distinct_per_key(key, A[:, a], q, nk) for a in S]
        na, nb, nc = nn
        e2 = (na - 1) * (nb - 1) + (na - 1) * (nc - 1) + (nb - 1) * (nc - 1)
        E2 += int(e2.sum())
        for j, c in enumerate(S):
            o = [nn[i] for i in range(3) if i != j]
            xc_cells[c] += int(((o[0] - 1) * (o[1] - 1)).sum())
        ones = (na == 1).astype(np.int64) + (nb == 1) + (nc == 1)
        single = m == 1
        perm3 = (m >= 2) & (na == m) & (nb == m) & (nc == m)
        line = (m >= 2) & (ones >= 2)
        other = (m >= 2) & ~perm3 & ~line
        pp = other & (ones == 1) & (((na == 1) & (nb == m) & (nc == m)) | ((nb == 1) & (na == m) & (nc == m))
                                    | ((nc == 1) & (na == m) & (nb == m)))
        for cl, msk in zip(CL4, (single, line, perm3, other)):
            tot_cells[cl] += int(msk.sum())
            tot_z[cl] += int((m - 1)[msk].sum())
            tot_e2[cl] += int(e2[msk].sum())
        planeperm[0] += int(pp.sum())
        planeperm[1] += int((m - 1)[pp].sum())
        planeperm[2] += int(e2[pp].sum())
        if cross_classify:
            order = np.argsort(key, kind='stable')
            ks = key[order]
            Ssub = A[order][:, list(S)]
            bounds = np.flatnonzero(np.diff(ks)) + 1
            starts = np.concatenate(([0], bounds))
            ends = np.concatenate((bounds, [len(ks)]))
            lab = np.empty(nk, dtype=object)
            lab[single] = 'single'
            lab[line] = 'line'
            lab[perm3] = 'perm3'
            lab[other] = 'other'
            for s0, s1 in zip(starts.tolist(), ends.tolist()):
                cl = rc.classify([tuple(r) for r in Ssub[s0:s1].tolist()])
                cl = 'other' if cl == 'plane-perm' else cl
                if cl != lab[int(ks[s0])]:
                    cls_mismatch += 1
    out(f'sum_tau z = x for every S (and every cell nonempty): {zsum_ok}')
    if not zsum_ok:
        FAIL.append(f'{name}: sum z != x for some S')
    if cross_classify:
        out(f'cell classes cross-checked with rang_common.classify (plane-perm -> other): mismatches = {cls_mismatch}')
        if cls_mismatch:
            FAIL.append(f'{name}: classify mismatch {cls_mismatch}')
    out(f'cells: total {sum(tot_cells.values())} (= C(k,3) q^t = {comb(k, 3) * q ** t}), '
        f'total z {sum(tot_z.values())} (= C(k,3) x = {comb(k, 3) * x}), E2 {E2}')
    out('class|cells|z|e2')
    for cl in CL4:
        out(f'{cl}|{tot_cells[cl]}|{tot_z[cl]}|{tot_e2[cl]}')
    out(f'  (of other: plane-perm|{planeperm[0]}|{planeperm[1]}|{planeperm[2]})')
    # punctures
    Hc, Xc, rcs = [], [], []
    for c in range(k):
        keep = [j for j in range(k) if j != c]
        code = enc(A, keep, q)
        ucode = np.unique(code)
        Mp = len(ucode)
        rcs.append(N - Mp)
        # H_c by radius-1 marking (bitmap over Q^n)
        mark = np.zeros(q ** n, dtype=bool)
        mark[ucode] = True
        P = np.stack([(ucode // q ** (n - 1 - p)) % q for p in range(n)], axis=1)
        for p in range(n):
            w = q ** (n - 1 - p)
            b0 = ucode - P[:, p] * w
            for s in range(1, q):
                mark[b0 + ((P[:, p] + s) % q) * w] = True
        Hc.append(int(q ** n - int(mark.sum())))
        del mark
        # X_c over 2-flats of the deduplicated punctured rows
        X = 0
        nkf = q ** (n - 2)
        for a, b in it.combinations(range(n), 2):
            oth = [p for p in range(n) if p not in (a, b)]
            fk = enc(P, oth, q)
            occ = np.bincount(fk, minlength=nkf) > 0
            aF = distinct_per_key(fk, P[:, a], q, nkf)
            bF = distinct_per_key(fk, P[:, b], q, nkf)
            X += int(((aF - 1) * (bF - 1))[occ].sum())
        Xc.append(X)
    R = sum(rcs)
    idok = sum(Xc) == E2
    out(f'identity sum_c X_c = E2: {sum(Xc)} = {E2}: {idok}')
    if not idok:
        FAIL.append(f'{name}: sum X_c != E2')
    cellok = Xc == xc_cells
    out(f'X_c (flats of punctured rows) equal to X_c from cells: {cellok}')
    if not cellok:
        FAIL.append(f'{name}: X_c flats != X_c cells')
    out('c|H_c|M\'_c|r_c|X_c|Z1 rhs|Z1|Z2|H_c/X_c')
    z1all = z2all = True
    ratios = []
    for c in range(k):
        z1r = -(q * q - J) * (x - rcs[c]) + Xc[c]
        z1 = Hc[c] <= z1r
        z2 = Hc[c] <= Xc[c]
        z1all &= z1
        z2all &= z2
        if Xc[c]:
            ratios.append(Fraction(Hc[c], Xc[c]))
            rs = fx(ratios[-1])
        else:
            rs = 'X_c=0' + (' (H_c=0)' if Hc[c] == 0 else ' (H_c>0)')
        out(f'{c}|{Hc[c]}|{N - rcs[c]}|{rcs[c]}|{Xc[c]}|{z1r}|{z1}|{z2}|{rs}')
    if not z1all:
        FAIL.append(f'{name}: Z1 violated')
    if not z2all:
        FAIL.append(f'{name}: Z2 violated')
    LHS = lhs(q)
    zp = (V + k * q ** 3) * x + 2 * q * E2
    zpp = (V + k * q * q) * x + q * q * (q - 1) * R + 2 * q * E2
    r2 = r2k_rhs(q, x)
    om = Fraction(E2, 3 * comb(k, 3) * x) if x else None
    xzp = cdiv(LHS - 2 * q * E2, V + k * q ** 3)
    xr = x_r2k(q)
    out(f'R = sum r_c = {R}; Z1 all c: {z1all}; Z2 all c: {z2all}')
    out(f'omega = E2/(3 C(k,3) x) = {om} = {fx(om, 6) if om is not None else "undef"}')
    out(f'LHS = q^t(q^3-V) = {LHS}')
    for nm, rhs in (('ZP', zp), ("ZP'", zpp), ('R2K', r2)):
        ok = LHS <= rhs
        if not ok:
            FAIL.append(f'{name}: {nm} violated')
        out(f'{nm}: RHS = {rhs}  holds: {ok}  RHS/LHS = {fx(Fraction(rhs, LHS))}')
    out(f'x_ZP = ceil((LHS - 2qE2)/(V+kq^3)) = {xzp}; x_R2K (smallest x>=0 with R2K) = {xr}; x = {x}; '
        f'x/q^(t-1) = {fx(Fraction(x, q ** (t - 1)))}')
    out(f'max_c H_c/X_c = {fx(max(ratios)) if ratios else "n/a"}')
    out()
    return dict(name=name, q=q, N=N, x=x, t=t, om=om, zp=Fraction(zp, LHS), zpp=Fraction(zpp, LHS),
                r2=Fraction(r2, LHS), xzp=xzp, xr=xr, mr=max(ratios) if ratios else None, H=Hc)


# ------------------------------------------------------------------ witnesses
def rank_rows(q, seed):
    s, k, t, D = rc.params(q)
    T = rc.make_T(q, seed)
    raw = rc.run_core('exact', q, T, text=False)
    mask = np.frombuffer(raw[:q ** k], dtype=np.uint8)
    idx = np.flatnonzero(mask).astype(np.int64)
    A = np.array([(idx // q ** (k - 1 - i)) % q for i in range(k)], dtype=np.int64).T
    return np.ascontiguousarray(A), T


def lift_rows(q, fn):
    reps = read_reps(os.path.join(ROOT, 'data', 'phase7', fn), q)
    A = np.array(list(lift(reps, q, q - 1, GeneralGF(q))), dtype=np.int64)
    return A, len(reps)


def sample_q(q, threads):
    s, k, t, D = rc.params(q)
    n = k - 1
    T = rc.make_T(q, MC_TSEED)
    rng = random.Random(MC_SSEED)
    for _ in range(MC_NV[q]):          # hole draws of rang_mc.py, consumed only
        rng.randrange(k)
        for _ in range(n):
            rng.randrange(q)
    cs = []
    for _ in range(MC_NC[q]):
        S = sorted(rng.sample(range(k), 3))
        tau = [rng.randrange(q) for _ in range(t)]
        cs.append((S, tau))
    lines = [' '.join(map(str, S)) + ' ' + ' '.join(map(str, tau)) for S, tau in cs]
    chunks = [lines[i::threads] for i in range(threads)]
    with ThreadPoolExecutor(threads) as ex:
        outs = list(ex.map(lambda ch: rc.run_core('cells', q, T, [str(len(ch))] + ch).splitlines(), chunks))
    res = [None] * len(lines)
    for w, o in enumerate(outs):
        assert len(o) == len(chunks[w])
        for j, line in enumerate(o):
            res[w + j * threads] = line
    cnt = dict.fromkeys(CL4, 0)
    zc = dict.fromkeys(CL4, 0)
    ec = dict.fromkeys(CL4, 0)
    pp = 0
    Z = E = 0
    mn = None
    for line in res:
        a = list(map(int, line.split()))
        m = a[0]
        tr = [tuple(a[1 + 3 * j: 4 + 3 * j]) for j in range(m)]
        assert len(set(tr)) == m
        mn = m if mn is None else min(mn, m)
        cl = rc.classify(tr)
        if cl == 'plane-perm':
            pp += 1
            cl = 'other'
        nn = [len({r[j] for r in tr}) for j in range(3)]
        e2 = (nn[0] - 1) * (nn[1] - 1) + (nn[0] - 1) * (nn[2] - 1) + (nn[1] - 1) * (nn[2] - 1)
        cnt[cl] += 1
        zc[cl] += m - 1
        ec[cl] += e2
        Z += m - 1
        E += e2
    M = len(res)
    out(f'### rank array q = {q} (SAMPLE ESTIMATES): k {k} t {t}; T seed {MC_TSEED} matrix_sha256 {rc.matrix_sha(T)}')
    out(f'sample: {M} cells, sample seed {MC_SSEED} (first {MC_NV[q]} hole draws of rang_mc.py consumed, '
        f'cells identical to rang_mc.txt); min rows per cell {mn}')
    out(f'sum z = {Z}, sum e2 = {E}')
    out(f'mean z per cell = {Fraction(Z, M)} = {fx(Fraction(Z, M), 6)}  (estimate of x/q^t)')
    out(f'x_hat/q^(t-1) = q * mean z = {fx(Fraction(q * Z, M))}')
    out(f'mean e2 per cell = {Fraction(E, M)} = {fx(Fraction(E, M), 6)}')
    om = Fraction(E, 3 * Z) if Z else None
    out(f'omega_hat = sum e2/(3 sum z) = {om} = {fx(om, 6) if om is not None else "undef"}')
    out('class|cells|cell share|z|z share|e2|e2 share')
    for cl in CL4:
        out(f'{cl}|{cnt[cl]}|{fx(Fraction(cnt[cl], M))}|{zc[cl]}|{fx(Fraction(zc[cl], Z)) if Z else "-"}|'
            f'{ec[cl]}|{fx(Fraction(ec[cl], E)) if E else "-"}')
    out(f'  (plane-perm cells, counted in other: {pp})')
    out(f'exact constants: LHS = {lhs(q)}; x_R2K = {x_r2k(q)} (x_R2K/q^(t-1) = {fx(Fraction(x_r2k(q), q ** (t - 1)))})')
    out()
    return dict(q=q, mz=Fraction(Z, M), me=Fraction(E, M), om=om)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--build-dir', required=True)
    ap.add_argument('--threads', type=int, default=2)
    args = ap.parse_args()
    os.makedirs(args.build_dir, exist_ok=True)
    tempfile.tempdir = args.build_dir          # rang_common.core_binary compiles here
    rc.core_binary()
    out('# Cell profile of R2 witness arrays: E2, X_c, H_c, r_c; inequalities Z1, Z2, ZP, ZP\', R2K')
    out('# generated by scripts/fernziel/ideen/zellprofil.py (+ r2_loch/rang_common.py, rang_core.c, phase7_lift.py)')
    out('# q odd, k=q+2, t=q-1, n=q+1, J=C(q+1,2), V=q^2+q-1, LHS=q^t(q^3-V); decimals = half-even roundings of exact rationals')
    out(f'# seeds: rank arrays q=3,5: {", ".join(map(str, RANK_SEEDS))}; q=9,17 sample: T seed {MC_TSEED}, '
        f'sample seed {MC_SSEED}')
    out('# classes: single (1 row); line (>=2 rows, all agree in two coords of S); perm3 (>=2 rows, pairwise')
    out('#   different in all three coords of S); other (rest, incl. plane-perm of rang_common.classify)')
    out()
    summ = []
    first3 = None
    out('## (a) rank arrays, exact')
    for q in (3, 5):
        for sd in RANK_SEEDS:
            A, T = rank_rows(q, sd)
            msh, ash, Nref, Href = REF[(q, sd)]
            refs = [f'reference R2_LOCH_DATEN s.8 (via rang_exakt.REF): N {Nref} array_sha256 {ash}; '
                    f'N_match={A.shape[0] == Nref} array_match={text_sha(A) == ash} '
                    f'matrix_match={rc.matrix_sha(T) == msh}; H_ref {Href}']
            r = evaluate(f'rank q={q} seed {sd}', q, A, refs, cross_classify=True)
            hm = r['H'] == Href
            out(f'  H_c equal to reference H: {hm}')
            out()
            if not (hm and A.shape[0] == Nref and text_sha(A) == ash):
                FAIL.append(f'rank q={q} seed {sd}: reference mismatch')
            summ.append(r)
            if q == 3 and first3 is None:
                first3 = A
    out('## (b) rank arrays q = 9, 17: SAMPLE ESTIMATES (not exact)')
    samp = [sample_q(q, args.threads) for q in (9, 17)]
    out('## (c) lifts L_t(R), exact')
    for q, fn in ((5, 'R_q5_m34.txt'), (7, 'R_q7_m68.txt')):
        A, m = lift_rows(q, fn)
        refs = [f'lift of data/phase7/{fn} (m = {m}), t = {q - 1}, rows in phase7_lift.lift order']
        if q == 7:
            refs.append(f'sha equal to lift_loecher.py CA_163268_6_9_7 sha {LIFT_SHA_Q7}: {text_sha(A) == LIFT_SHA_Q7}')
        r = evaluate(f'lift q={q} {fn}', q, A, refs)
        hm = r['H'] == LIFT_H[q]
        out(f'  H_c equal to lift_loecher.txt H direct {LIFT_H[q]}: {hm}')
        out()
        if not hm or (q == 7 and text_sha(A) != LIFT_SHA_Q7):
            FAIL.append(f'lift q={q}: reference mismatch')
        summ.append(r)
    out('## (d) control with repeated rows')
    A = np.concatenate([first3] + [first3[:1]] * 5 + [first3[-1:]] * 3, axis=0)
    summ.append(evaluate(f'rank q=3 seed {RANK_SEEDS[0]} + 5x first row + 3x last row', 3, A,
                         ['rows: rank array in lexicographic order, then 5 copies of row 0, 3 copies of the last row'],
                         cross_classify=True))
    out('## summary (exact arrays)')
    out('array|N|x|x/q^(t-1)|omega|ZP RHS/LHS|ZP\' RHS/LHS|R2K RHS/LHS|x_ZP|x_R2K|max_c H_c/X_c')
    for r in summ:
        out(f'{r["name"]}|{r["N"]}|{r["x"]}|{fx(Fraction(r["x"], r["q"] ** (r["t"] - 1)))}|'
            f'{fx(r["om"]) if r["om"] is not None else "undef"}|{fx(r["zp"])}|{fx(r["zpp"])}|{fx(r["r2"])}|'
            f'{r["xzp"]}|{r["xr"]}|{fx(r["mr"]) if r["mr"] is not None else "n/a"}')
    out('## summary (samples)')
    out('q|mean z|mean e2|omega_hat')
    for s in samp:
        out(f'{s["q"]}|{fx(s["mz"])}|{fx(s["me"])}|{fx(s["om"])}')
    out()
    out(f'FAILURES (inequalities, identities, coverage, references): {len(FAIL)}')
    for f in FAIL:
        out('  ' + f)
    text = '\n'.join(L) + '\n'
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, 'w') as fh:
        fh.write(text)
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
