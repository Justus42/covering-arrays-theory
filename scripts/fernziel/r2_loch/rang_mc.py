"""Part A3: Monte Carlo for one fixed T each, q = 9 and q = 17 (T seed 2026120601).

usage: python3 scripts/fernziel/r2_loch/rang_mc.py  -> docs/fernziel/r2_loch/rang_mc.txt
T generated in Python (rank_array convention); sample points from ONE
random.Random(2026120602) per q: first the n_v hole samples (c = randrange(k),
then v = n x randrange(q)), then the n_cells cell samples (S = sorted(sample(range(k), 3)),
then tau = t x randrange(q)). All rank tests are exact GF(s) eliminations in rang_core.c.
"""
import math
import os
import random
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rang_common import (core_binary, make_T, matrix_sha, run_core, params, classify, CLASSES,  # noqa: E402
                         EH, EN, dec)

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
OUT = os.path.join(ROOT, 'docs', 'fernziel', 'r2_loch', 'rang_mc.txt')
TSEED, SSEED = 2026120601, 2026120602
NV = {9: 20000, 17: 4000}
NC = {9: 20000, 17: 4000}
WORKERS = 4


def parallel(mode, q, T, lines):
    chunks = [lines[i::WORKERS] for i in range(WORKERS)]
    with ThreadPoolExecutor(WORKERS) as ex:
        outs = list(ex.map(lambda ch: run_core(mode, q, T, [str(len(ch))] + ch).splitlines(), chunks))
    res = [None] * len(lines)
    for w, out in enumerate(outs):
        assert len(out) == len(chunks[w])
        for j, o in enumerate(out):
            res[w + j * WORKERS] = o
    return res


def run_q(q, L):
    s, k, t, D = params(q)
    n = k - 1
    T = make_T(q, TSEED)
    rng = random.Random(SSEED)
    hs = []
    for _ in range(NV[q]):
        c = rng.randrange(k)
        v = [rng.randrange(q) for _ in range(n)]
        hs.append((c, v))
    cs = []
    for _ in range(NC[q]):
        S = sorted(rng.sample(range(k), 3))
        tau = [rng.randrange(q) for _ in range(t)]
        cs.append((S, tau))
    L.append(f'## q = {q}  (s={s}, k={k}, t={t}, D={D}, n={n}); T seed {TSEED} matrix_sha256 {matrix_sha(T)}')
    # (i) holes
    hout = parallel('holes', q, T, [f'{c} ' + ' '.join(map(str, v)) for c, v in hs])
    H = 0
    hole_mis = f_mis = efail = efail_f0 = d0bad = 0
    fh = Counter()
    first = None
    for (c, v), line in zip(hs, hout):
        fd, pr, d0 = map(int, line.split())
        hd = fd == 0
        hc = pr == 0
        H += hd
        fh[fd] += 1
        if hd != hc:
            hole_mis += 1
            first = first or (c, v, fd, pr)
        if pr >= 0 and pr != fd:
            f_mis += 1
            first = first or (c, v, fd, pr)
        if pr < 0:
            efail += 1
            efail_f0 += fd == 0
        d0bad += d0 == 0
    m = NV[q]
    p = Fraction(H, m)
    sep = math.sqrt(float(p) * (1 - float(p)) / m)
    pred = EH(q) / Fraction(q) ** (q + 1)
    L.append(f'(i) holes: n_v={m} holes={H} fraction={p} = {float(p):.6f}  binomial SE={sep:.4g}  '
             f'predicted EH/q^(q+1)={dec(pred)}  z={(float(p) - float(pred)) / sep:.4g}')
    L.append(f'    mismatches definition vs criterion (hole indicator): {hole_mis}; '
             f'f mismatches under E: {f_mis}; E-fail samples: {efail} (of which f=0: {efail_f0}); '
             f'distance-0 consistency failures: {d0bad}')
    if first:
        L.append(f'    FIRST COUNTEREXAMPLE (c, v, f_def, crit) = {first}')
    bins = [fh[i] for i in range(6)] + [sum(c for f, c in fh.items() if f >= 6)]
    L.append('    histogram f_c(v): ' + ' '.join(f'{b}:{c}' for b, c in zip(['0', '1', '2', '3', '4', '5', '>=6'], bins)))
    L.append('    full distribution f:count  ' + ' '.join(f'{f}:{c}' for f, c in sorted(fh.items())))
    # (ii) cells
    cout = parallel('cells', q, T, [' '.join(map(str, S)) + ' ' + ' '.join(map(str, tau)) for S, tau in cs])
    ms = []
    ccount, cexc, cm = Counter(), Counter(), {c: Counter() for c in CLASSES}
    cm['EMPTY'] = Counter()
    for line in cout:
        a = list(map(int, line.split()))
        mm = a[0]
        tr = [tuple(a[1 + 3 * j: 4 + 3 * j]) for j in range(mm)]
        assert len(set(tr)) == mm
        ms.append(mm)
        cl = classify(tr)
        ccount[cl] += 1
        cexc[cl] += mm - 1
        cm[cl][mm] += 1
    M = len(ms)
    mean = Fraction(sum(ms), M)
    var = sum((x - float(mean)) ** 2 for x in ms) / (M - 1)
    sem = math.sqrt(var / M)
    en_t = EN(q) / Fraction(q) ** t
    L.append(f'(ii) cells: n_cells={M} min m={min(ms)} max m={max(ms)} covering (all m>=1): {min(ms) >= 1}')
    L.append(f'    mean m = {mean} = {float(mean):.6f}  SE={sem:.4g}  (estimate of N/q^t)  '
             f'EN/q^t={dec(en_t)}  z={(float(mean) - float(en_t)) / sem:.4g}')
    L.append(f'    mean excess mean(m)-1 = {float(mean - 1):.6f} (estimate of x/q^t); Ex/q^t={dec(en_t - 1)}')
    L.append('    class|cells|excess sum(m-1)|distribution of m')
    for cl in CLASSES + ['EMPTY']:
        if cl == 'EMPTY' and not ccount[cl]:
            continue
        L.append(f'    {cl}|{ccount[cl]}|{cexc[cl]}|' + ' '.join(f'{a}:{b}' for a, b in sorted(cm[cl].items())))
    # (iii)
    ex = float(mean - 1)
    hf = float(p)
    if H > 0 and ex > 0:
        R = hf / ex
        rel = math.sqrt((sep / hf) ** 2 + (sem / ex) ** 2)
        L.append(f'(iii) R = H/(q^2 x) = holefraction/(mean(m)-1) = {R:.6g}  SE ~ {R * rel:.3g} '
                 f'(delta method, independent samples)')
    else:
        L.append(f'(iii) R undefined (holes={H}, mean excess={ex})')
    Ex = EN(q) - Fraction(q) ** t
    L.append(f'    exact expectation ratio EH/(q^2 Ex) = {dec(EH(q) / (q * q * Ex))}')
    L.append('')


def main():
    core_binary()
    L = ['# Part A3: Monte Carlo, one fixed T per q (T seed 2026120601, sample seed 2026120602)',
         '# generated by scripts/fernziel/r2_loch/rang_mc.py (+ rang_core.c, rang_common.py)',
         '# f_def: honest rank tests of all words (v; coord b -> beta for all b != c, beta in Q; coord c -> gamma);',
         '# criterion: E and y_b in Pi (pred = -1 if E fails). SEs: binomial for holes, sample SD/sqrt(n) for m.',
         '']
    qs = [int(a) for a in sys.argv[1:]] or [9, 17]
    for q in qs:
        run_q(q, L)
    out = '\n'.join(L) + '\n'
    if not sys.argv[1:]:
        open(OUT, 'w').write(out)
    sys.stdout.write(out)


if __name__ == '__main__':
    main()
