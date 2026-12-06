"""Part A1: exact check of criterion L0 on rank arrays, q = 3 and q = 5.

usage: python3 scripts/fernziel/r2_loch/rang_exakt.py  -> docs/fernziel/r2_loch/rang_exakt.txt

(a) direct: f_c(v) by marking radius-1 balls of all punctured rows (numpy, integer counts)
(b) criterion: E and y_b membership via Gaussian elimination over GF(s) (C helper rang_core.c)
"""
import hashlib
import math
import os
import sys
from fractions import Fraction
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rang_common import core_binary, make_T, matrix_sha, run_core, EH, EN, params  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
OUT = os.path.join(ROOT, 'docs', 'fernziel', 'r2_loch', 'rang_exakt.txt')

HASH_SEEDS = (2026120501, 2026120502, 2026120503)
# section 8 of docs/fernziel/R2_LOCH_DATEN.md (RANK lines and 'original' lines)
REF = {
    (3, 2026120501): ('0bc6e4c21b7561bd78eb16d46284139b1f977c973c65ab37ee518003e03e2749',
                      'f84d2a0660106120aaf036ad678315c972df003814d6850994c617f81f008317', 29, [6, 4, 4, 4, 4]),
    (3, 2026120502): ('c5e4669be34195f72093f79efbcb31d75e56f9a8da2b35440be62dff82f70331',
                      '50747d1cc45f2401d91d0211ed71bb78a01427541a50a11c2ccfc7e2a1c48fb7', 53, [4, 0, 4, 4, 0]),
    (3, 2026120503): ('3982ec1e2678f8e03996e85519c2032ad9a7ce9bf1fafa30b6d0eaf2a208c4f0',
                      'a76bce8910c8b9dc0ebe104e09c56c71dffe001991ee89de1f1cfa06534c82e8', 37, [4, 4, 4, 4, 4]),
    (5, 2026120501): ('ff04c7bc558737920fc0a618bb366780c2c194371d735ea9a2b30e7da1fab3da',
                      '3770a4c12cbd0e47f251dc57b33c8e2ef7dbefc060ad15461fcc76fe114b10ae', 1585,
                      [2476, 2540, 2568, 2460, 2456, 2676, 2568]),
    (5, 2026120502): ('f5cd69b4f2f58b9c45675cdf2c8ade524f50a492319828ad56b31896119536a0',
                      '77298cce8ce84e7c4396e88df348d1eed402705b064c855851741e2aadfe4a4d', 1389,
                      [2664, 2700, 2684, 2696, 2644, 2704, 2628]),
    (5, 2026120503): ('90b5b370743f8f93d0219957e4c26a9ee0b19271cedffcbeabe0a99f9829e1a4',
                      '1b2b478bf19dc571b99277b6a8796dd4b9dbce1f440dd692388cd4a7f80f1494', 2009,
                      [2660, 2376, 2576, 2392, 2292, 2236, 2328]),
}
EXTRA = {3: range(1, 201), 5: range(1, 41)}
HBINS = ['0', '1', '2', '3', '4', '5', '>=6']


def direct_f(A, q):
    """f[v] = #rows u with d(u, v) <= 1 (A: rows x n integer array)."""
    n = A.shape[1]
    pw = q ** np.arange(n - 1, -1, -1, dtype=np.int64)
    a = A @ pw
    out = np.zeros(q ** n, dtype=np.int64)
    np.add.at(out, a, 1)
    for j in range(n):
        for val in range(q):
            ix = A[:, j] != val
            np.add.at(out, a[ix] + (val - A[ix, j]) * pw[j], 1)
    return out


def one(job):
    q, seed = job
    s, k, t, D = params(q)
    n = k - 1
    T = make_T(q, seed)
    raw = run_core('exact', q, T, text=False)
    tot = q ** k
    mask = np.frombuffer(raw[:tot], dtype=np.uint8)
    crit = np.frombuffer(raw[tot:], dtype='<i2').reshape(k, q ** n).astype(np.int64)
    idx = np.flatnonzero(mask).astype(np.int64)
    digs = np.array([(idx // q ** (k - 1 - i)) % q for i in range(k)], dtype=np.int64).T
    N = len(idx)
    text = ''.join(' '.join(map(str, r)) + '\n' for r in digs.tolist()).encode('ascii')
    ash = hashlib.sha256(text).hexdigest()
    res = dict(q=q, seed=seed, N=N, x=N - q ** t, ash=ash, msh=matrix_sha(T), H=[],
               hole_mis=0, f_mis=0, efail=0, efail_f0=0, holes_crit=0, cover_ok=True,
               hist=[0] * 7, first_cex=None)
    for c in range(k):
        f = direct_f(np.delete(digs, c, axis=1), q)
        pr = crit[c]
        E = pr >= 0
        hole_dir = f == 0
        hole_crit = E & (pr == 0)
        res['H'].append(int(hole_dir.sum()))
        res['holes_crit'] += int(hole_crit.sum())
        bad = np.flatnonzero(hole_dir != hole_crit)
        res['hole_mis'] += len(bad)
        fbad = np.flatnonzero(E & (pr != f))
        res['f_mis'] += len(fbad)
        res['efail'] += int((~E).sum())
        res['efail_f0'] += int(((~E) & (f == 0)).sum())
        for b in list(bad[:1]) + list(fbad[:1]):
            if res['first_cex'] is None:
                v = [int((b // q ** (n - 1 - i)) % q) for i in range(n)]
                res['first_cex'] = (c, v, int(f[b]), int(pr[b]))
        h = np.bincount(np.minimum(f, 6), minlength=7)
        res['hist'] = [a + int(b) for a, b in zip(res['hist'], h)]
    # covering check CA(N; t, k, q): every t-subset of columns sees all q^t tuples
    import itertools as it
    for J in it.combinations(range(k), t):
        codes = digs[:, list(J)] @ (q ** np.arange(t - 1, -1, -1, dtype=np.int64))
        if len(np.unique(codes)) != q ** t:
            res['cover_ok'] = False
    return res


def se(vals):
    m = len(vals)
    mu = sum(vals) / m
    var = sum((float(v) - float(mu)) ** 2 for v in vals) / (m - 1)
    return math.sqrt(var / m)


def main():
    jobs = [(q, sd) for q in (3, 5) for sd in list(HASH_SEEDS) + list(EXTRA[q])]
    core_binary()
    with Pool(4) as pool:
        results = pool.map(one, jobs, chunksize=1)
    R = {(r['q'], r['seed']): r for r in results}
    L = []
    L.append('# Part A1: criterion L0 on rank arrays A_T, exact (q = 3, 5)')
    L.append('# generated by scripts/fernziel/r2_loch/rang_exakt.py (+ rang_core.c, rang_common.py)')
    L.append('# k=q+2, t=q-1, D=q+4, s=q-1; puncture c, n=k-1; f_c(v)=#rows within distance <=1; hole: f_c(v)=0')
    L.append('# (a) direct = radius-1 ball marking (numpy); (b) criterion = GF(s) elimination (C)')
    L.append('')
    L.append('## A1.1 reproduction of R2_LOCH_DATEN section 8')
    allok = True
    for q in (3, 5):
        for sd in HASH_SEEDS:
            r = R[(q, sd)]
            msh, ash, Nref, Href = REF[(q, sd)]
            ok_a, ok_m, ok_n, ok_h = r['ash'] == ash, r['msh'] == msh, r['N'] == Nref, r['H'] == Href
            allok &= ok_a and ok_m and ok_n and ok_h
            L.append(f'RANK {q} {sd} N {r["N"]} x {r["x"]} array_sha256 {r["ash"]} '
                     f'array_match={ok_a} matrix_sha256_match={ok_m} N_match={ok_n} H_match={ok_h}')
    L.append(f'A1.1 all reproduced: {allok}')
    L.append('')
    for q in (3, 5):
        s, k, t, D = params(q)
        L.append(f'## q = {q}  (s={s}, k={k}, t={t}, D={D}, n={k - 1}, q^t={q ** t}, q^n={q ** (k - 1)})')
        L.append('seed|N|x|H_c|hole_mismatch|f_mismatch_underE|E_fails|E_fails_with_f0|covering_ok')
        tot = dict(hole_mis=0, f_mis=0, efail=0, efail_f0=0, cover_bad=0, pts=0, holes=0, holes_crit=0)
        for sd in list(HASH_SEEDS) + list(EXTRA[q]):
            r = R[(q, sd)]
            L.append(f'{sd}|{r["N"]}|{r["x"]}|{",".join(map(str, r["H"]))}|{r["hole_mis"]}|{r["f_mis"]}|'
                     f'{r["efail"]}|{r["efail_f0"]}|{r["cover_ok"]}')
            for key in ('hole_mis', 'f_mis', 'efail', 'efail_f0'):
                tot[key] += r[key]
            tot['cover_bad'] += 0 if r['cover_ok'] else 1
            tot['pts'] += k * q ** (k - 1)
            tot['holes'] += sum(r['H'])
            tot['holes_crit'] += r['holes_crit']
            if r['first_cex'] is not None:
                L.append(f'  COUNTEREXAMPLE seed {sd}: c, v, f_direct, crit = {r["first_cex"]}')
        L.append(f'TOTAL q={q}: seeds={len(HASH_SEEDS) + len(EXTRA[q])} points(c,v)={tot["pts"]} '
                 f'holes_direct={tot["holes"]} holes_criterion={tot["holes_crit"]} '
                 f'hole_mismatches={tot["hole_mis"]} f_mismatches_under_E={tot["f_mis"]} '
                 f'E_fail_points={tot["efail"]} E_fail_with_f=0: {tot["efail_f0"]} '
                 f'non_covering_arrays={tot["cover_bad"]}')
        ex = [R[(q, sd)] for sd in EXTRA[q]]
        m = len(ex)
        Ns = [Fraction(r['N']) for r in ex]
        Hs = [Fraction(sum(r['H']), k) for r in ex]
        mN, mH = sum(Ns) / m, sum(Hs) / m
        seN, seH = se(Ns), se(Hs)
        en, eh = EN(q), EH(q)
        L.append(f'additional seeds {EXTRA[q].start}..{EXTRA[q].stop - 1} (m={m}):')
        L.append(f'  mean N = {mN} = {float(mN):.4f}  SE = {seN:.4g}  EN = {en} = {float(en):.4f}  '
                 f'z = {float((mN - en)) / seN:.4g}')
        L.append(f'  mean H_c (avg over c, then seeds; SE over per-seed means) = {mH} = {float(mH):.4f}  '
                 f'SE = {seH:.4g}  EH = {eh} = {float(eh):.4f}  z = {float((mH - eh)) / seH:.4g}')
        hist = [0] * 7
        for r in ex:
            hist = [a + b for a, b in zip(hist, r['hist'])]
        L.append('  histogram f_c(v) over (seed, c, v), additional seeds: ' +
                 ' '.join(f'{b}:{h}' for b, h in zip(HBINS, hist)) + f'  (total {sum(hist)})')
        L.append('')
    text = '\n'.join(L) + '\n'
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w').write(text)
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
