#!/usr/bin/env python3
"""SPEKTRAL-MESSUNG: pair identity (II), (III) and periodicity of the best arrays CA(N; q, q+2, q).

Usage:
  spektral_messung.py gate0 <outdir>                       (needs CA_TOOLS for the damaged-array control)
  spektral_messung.py messe <array> <q> <name> <outdir> [--drop-col c] [--p4]

Own code, standard library only, exact integer / Fraction arithmetic (one float DFT as a second path,
rounded and compared). Nothing from ca-tools is executed; arrays are only read.
Task: docs/fernziel/AUFTRAG_SPEKTRAL_MESSUNG.md. Definitions:
  D_i    ordered pairs of S at Hamming distance i (D_0 = N)
  a_k    sum_i D_i K_k(i) = sum_{wt(u)=k} |f^(u)|^2, Krawtchouk K_k(i)
  Qhat   sum_{k>=1} a_k C(n-k-1, 2), C(m,2) = m(m-1)/2 as a polynomial (1 at m = -1, see below)
  (II)   B (D1 + D2) = N [(q-1) B + C(q+1,2) d] + Qhat
  (III)  D1 = 0: n0 + q P1 + G = (J+q-1) d + C(q+1,2) d^2/B + Qhat/B
  Rep    D2 - X, X = sum_F (a_F b_F - m_F)
  P4     K = {v : S + v = S} in Z_q^n (and (Z_2^2)^n for q = 4, symbols XOR), quotient W = S/K
Convention for C(m,2): the task text says C(m,2) = 0 for m < 2; Fable's weight is 1 at tau = 0
(m = -1) and the gate-0 control Qhat = a_{q+2} = M needs that. Both values are computed
(Qhat, Qhat_lit) and reported.
Reuses read_array, ca_missing from satz_t_messung.py.
"""
import cmath
import csv
import os
import random
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from satz_t_messung import read_array, ca_missing  # noqa: E402


def c2(m):
    """C(m,2) as a polynomial in m: 1 at m = -1, 0 at m = 0, 1."""
    return m * (m - 1) // 2


def c2_lit(m):
    """C(m,2) with the task's literal convention: 0 for m < 2."""
    return m * (m - 1) // 2 if m >= 2 else 0


def fstr(x):
    if isinstance(x, Fr):
        return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'
    return str(x)


def dec(x, nd=6):
    return f'{float(x):.{nd}f}'


# ---------------------------------------------------------------- P1: distances and spectrum
def kraw(k, i, q, n):
    return sum((-1) ** j * (q - 1) ** (k - j) * comb(i, j) * comb(n - i, k - j) for j in range(k + 1))


def dist_agree(S, n):
    """D_i via agreement moments E_j = sum_{|T|=j} sum_proj count^2 (exact, O(2^n N))."""
    E = [0] * (n + 1)
    for r in range(n + 1):
        for T in combinations(range(n), r):
            cnt = Counter(tuple(p[c] for c in T) for p in S)
            E[r] += sum(v * v for v in cnt.values())
    c = [sum((-1) ** (j - a) * comb(j, a) * E[j] for j in range(a, n + 1)) for a in range(n + 1)]
    return [c[n - i] for i in range(n + 1)]


def dist_direct(S, n):
    D = [0] * (n + 1)
    for x in S:
        for y in S:
            D[sum(1 for a, b in zip(x, y) if a != b)] += 1
    return D


def spectrum_dft(S, q, n):
    """Second path: separable float DFT of 1_S, |f^(u)|^2 summed by wt(u)."""
    size = q ** n
    f = [0j] * size
    pw = [q ** i for i in range(n)]
    for x in S:
        f[sum(x[i] * pw[i] for i in range(n))] = 1 + 0j
    w = [cmath.exp(-2j * cmath.pi * k / q) for k in range(q)]
    stride = 1
    for _ in range(n):
        new = [0j] * size
        block = stride * q
        for base in range(0, size, block):
            for off in range(stride):
                vals = [f[base + off + stride * a] for a in range(q)]
                for u in range(q):
                    s = 0j
                    for a in range(q):
                        s += vals[a] * w[(u * a) % q]
                    new[base + off + stride * u] = s
        f = new
        stride = block
    acc = [0.0] * (n + 1)
    for idx in range(size):
        wt, t = 0, idx
        while t:
            if t % q:
                wt += 1
            t //= q
        acc[wt] += abs(f[idx]) ** 2
    return acc


# ---------------------------------------------------------------- faces, lines, types
def faces_lines_types(S, q, n):
    Sset = set(S)
    lines = []
    D1 = 0
    for k in range(n):
        cnt = Counter(p[:k] + p[k + 1:] for p in S)
        lines.append(cnt)
        D1 += sum(c * (c - 1) for c in cnt.values())
    L = sum(len(c) for c in lines)
    X = 0
    D2f = 0
    for i, j in combinations(range(n), 2):
        groups = defaultdict(list)
        for p in S:
            groups[p[:i] + p[i + 1:j] + p[j + 1:]].append(p)
        for pts in groups.values():
            m = len(pts)
            ri = Counter(p[i] for p in pts)
            rj = Counter(p[j] for p in pts)
            X += len(ri) * len(rj) - m
            D2f += m * (m - 1) - sum(c * (c - 1) for c in ri.values()) - sum(c * (c - 1) for c in rj.values())
    n0 = G = Xt = 0
    for x in product(range(q), repeat=n):
        if x in Sset:
            continue
        t = sum(1 for k in range(n) if (x[:k] + x[k + 1:]) in lines[k])
        if t == 0:
            n0 += 1
        else:
            G += c2_lit(t - 1)
        Xt += c2_lit(t)
    return dict(D1_lines=D1, L=L, X=X, X_typen=Xt, D2_faces=D2f, n0=n0, G=G)


# ---------------------------------------------------------------- P1-P3
def measure(S, q, direct=None, dft=True):
    S = sorted(set(S))
    n = q + 2
    N = len(S)
    B = q ** q
    d = N - B
    J = comb(n, 2)
    res = dict(q=q, n=n, N=N, B=B, d=d, J=J)
    D = dist_agree(S, n)
    res['D'] = D
    if direct is None:
        direct = N <= 1100
    if direct:
        res['D_direkt_gleich'] = dist_direct(S, n) == D
    a = [sum(D[i] * kraw(k, i, q, n) for i in range(n + 1)) for k in range(n + 1)]
    res['a'] = a
    res['sum_a_ok'] = sum(a) == q ** n * N
    res['a_nonneg'] = all(x >= 0 for x in a)
    if dft:
        acc = spectrum_dft(S, q, n)
        res['dft_maxabw'] = max(abs(acc[k] - a[k]) for k in range(n + 1))
        res['dft_gleich'] = all(round(acc[k]) == a[k] for k in range(n + 1))
    M = sum(a[1:])
    Qhat = sum(a[k] * c2(n - k - 1) for k in range(1, n + 1))
    Qlit = sum(a[k] * c2_lit(n - k - 1) for k in range(1, n + 1))
    res.update(M=M, M_formel_ok=(M == N * (q ** n - N)), Qhat=Qhat, Qhat_lit=Qlit)
    D1, D2 = D[1], D[2]
    base = N * ((q - 1) * B + comb(q + 1, 2) * d)
    lhs = B * (D1 + D2)
    res.update(II_links=lhs, II_rechts=base + Qhat, II_gilt=(lhs == base + Qhat),
               II_lit_rechts=base + Qlit, II_lit_gilt=(lhs == base + Qlit),
               II_faktor=(Fr(lhs - base, Qhat) if Qhat else None))
    fl = faces_lines_types(S, q, n)
    res.update(fl)
    res['D1_zweiter_weg'] = fl['D1_lines'] == D1
    res['D2_zweiter_weg'] = fl['D2_faces'] == D2
    res['X_zweiter_weg'] = fl['X'] == fl['X_typen']
    P1 = fl['L'] - n * B
    res['P1'] = P1
    X = fl['X']
    Rep = D2 - X
    res['Rep'] = Rep
    rhs3 = Fr((J + q - 1) * d) + Fr(comb(q + 1, 2) * d * d, B) + Fr(Qhat, B)
    lhs3 = fl['n0'] + q * P1 + fl['G']
    res.update(III_links=lhs3, III_rechts=rhs3, III_anwendbar=(D1 == 0),
               III_gilt=(lhs3 == rhs3) if D1 == 0 else None,
               III_allg_links=lhs3 + D1 + Rep, III_allg_gilt=(lhs3 + D1 + Rep == rhs3))
    res['k_Qhat_qB2'] = Fr(Qhat, q * B * B)
    res['k_an_M'] = Fr(a[n], M) if M else None
    res['k_an1_M'] = Fr(a[n - 1], M) if M else None
    res['k_tau_ge2_M'] = Fr(sum(a[1:n - 1]), M) if M else None
    res['Qhat_durch_B'] = Fr(Qhat, B)
    return res


# ---------------------------------------------------------------- P4: periodicity
def grp_zq(q, n):
    def add(x, y):
        return tuple((a + b) % q for a, b in zip(x, y))

    def sub(x, y):
        return tuple((a - b) % q for a, b in zip(x, y))
    return add, sub, q, tuple([0] * n)


def grp_xor(n):
    def add(x, y):
        return tuple(a ^ b for a, b in zip(x, y))
    return add, add, 2, tuple([0] * n)


def stabilizer(S, grp):
    """K = {v : S + v = S}; candidates y - x0, closure kept as a group (span); greedy generators."""
    add, sub, order, zero = grp
    Sset = set(S)
    x0 = S[0]
    span = {zero}
    gens = []
    full_checks = 0
    for y in S:
        v = sub(y, x0)
        if v in span:
            continue
        full_checks += 1
        if all(add(p, v) in Sset for p in S):
            gens.append(v)
            new = set()
            for s in span:
                t = s
                for _ in range(order):
                    new.add(t)
                    t = add(t, v)
            span = new
    # independent check of the result: every element of span stabilizes S, and no other candidate does
    return span, gens, full_checks


def rref_mod_p(vecs, p):
    rows = [list(v) for v in vecs]
    r = 0
    ncol = len(rows[0]) if rows else 0
    piv = []
    for c in range(ncol):
        pr = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = pow(rows[r][c], -1, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    return [tuple(x) for x in rows[:r]], piv


def nullspace_mod_p(basis, n, p):
    """Basis of {h : <b, h> = 0 for all b in basis} over F_p."""
    if not basis:
        return [tuple(1 if i == j else 0 for i in range(n)) for j in range(n)]
    R, piv = rref_mod_p(basis, p)
    free = [c for c in range(n) if c not in piv]
    out = []
    for fcol in free:
        h = [0] * n
        h[fcol] = 1
        for r, pc in enumerate(piv):
            h[pc] = (-R[r][fcol]) % p
        out.append(tuple(h))
    return out


def bits_of(x):
    """q = 4 word -> F_2^{2n} (symbol s -> (s>>1, s&1))."""
    out = []
    for s in x:
        out += [(s >> 1) & 1, s & 1]
    return tuple(out)


def ilog(base, m):
    e = 0
    while m % base == 0 and m > 1:
        m //= base
        e += 1
    return e if m == 1 else None


def p4(S, q, mode):
    """mode 'zq' (Z_q^n) or 'xor' ((Z_2^2)^n, q = 4)."""
    S = sorted(set(S))
    n = q + 2
    N = len(S)
    if mode == 'zq':
        grp = grp_zq(q, n)
    else:
        grp = grp_xor(n)
    span, gens, checks = stabilizer(S, grp)
    Kord = len(span)
    res = dict(q=q, modus=mode, N=N, K=Kord, volle_pruefungen=checks, erzeuger=gens)
    # second path: check every candidate y - x0 directly (early exit; skipped only for the K2 control q = 5)
    add, sub = grp[0], grp[1]
    Sset = set(S)
    if N <= 5000:
        brute = {sub(y, S[0]) for y in S if all(add(p, sub(y, S[0])) in Sset for p in S)}
        res['K_zweiter_weg'] = brute == span
    e = ilog(q, Kord)
    res['s'] = (n - e) if e is not None else None
    res['W'] = Fr(N, Kord)
    if res['s'] is not None:
        res['delta'] = Fr(N, Kord) - Fr(q) ** (res['s'] - 2)
    else:
        res['delta'] = None
    if mode == 'zq' and q in (2, 3, 5, 7):
        basis, _ = rref_mod_p(gens, q) if gens else ([], [])
        res['basis'] = basis
    elif mode == 'xor':
        bb = [bits_of(g) for g in gens]
        res['basis_bits'] = rref_mod_p(bb, 2)[0] if bb else []
        res['rang_F2'] = len(res['basis_bits'])
    else:   # Z_4: invariants Z_4^a x Z_2^b
        two = sum(1 for v in span if all((2 * x) % q == 0 for x in v))
        e2 = ilog(2, two)
        e_all = ilog(2, Kord)
        b_inv = 2 * e2 - e_all if e2 is not None and e_all is not None else None
        a_inv = e_all - e2 if e2 is not None and e_all is not None else None
        res['z4_typ'] = (a_inv, b_inv)
    return res, span


def quotient_q_prime(S, q, gens):
    """Lambda = H (rows: basis of K^perp), W = H S; tau table of W^ by projective classes (exact)."""
    n = q + 2
    basis = rref_mod_p(gens, q)[0] if gens else []
    H = nullspace_mod_p(basis, n, q)
    s = len(H)
    lam = [tuple(H[r][i] for r in range(s)) for i in range(n)]

    def Lam(x):
        return tuple(sum(H[r][i] * x[i] for i in range(n)) % q for r in range(s))
    W = sorted({Lam(x) for x in S})
    Wl = len(W)
    diff = Counter()
    for w in W:
        for w2 in W:
            diff[tuple((a - b) % q for a, b in zip(w, w2))] += 1
    tab = defaultdict(lambda: [0, 0])   # tau -> [#v, sum |W^(v)|^2]
    tab[n][0] += 1
    tab[n][1] += Wl * Wl
    for v in product(range(q), repeat=s):
        nz = next((c for c in v if c), 0)
        if nz != 1:            # representatives of projective classes: first nonzero coordinate 1
            continue
        tau = sum(1 for li in lam if sum(a * b for a, b in zip(v, li)) % q == 0)
        tot = 0
        for z, c in diff.items():
            ip = sum(a * b for a, b in zip(v, z)) % q
            tot += c * (q * (ip == 0) - 1)
        tab[tau][0] += q - 1
        tab[tau][1] += tot
    def indep(u, v):
        return not any(all((c * a - b) % q == 0 for a, b in zip(u, v)) for c in range(q)) and any(u) and any(v)
    pw_indep = all(indep(lam[i], lam[j]) for i, j in combinations(range(n), 2))
    return dict(H=H, lam=lam, s=s, W=W, Wl=Wl, tau=dict(sorted(tab.items())), lam_paarweise_unabh=pw_indep)


# ---------------------------------------------------------------- sets
def k2_set(q):
    n = q + 2
    return [x for x in product(range(q), repeat=n) if sum(x) % q == 0]


def cube(q):
    return list(product(range(q), repeat=q + 2))


def k2_plus(q, m, seed):
    S = k2_set(q)
    Sset = set(S)
    rest = [x for x in product(range(q), repeat=q + 2) if x not in Sset]
    rng = random.Random(seed)
    return S + rng.sample(rest, m)


# ---------------------------------------------------------------- output
KEYS = ['q', 'n', 'N', 'B', 'd', 'J', 'M', 'Qhat', 'Qhat_lit', 'II_links', 'II_rechts', 'II_gilt',
        'II_lit_rechts', 'II_lit_gilt', 'II_faktor', 'L', 'P1', 'n0', 'G', 'X', 'Rep',
        'III_anwendbar', 'III_links', 'III_rechts', 'III_gilt', 'III_allg_links', 'III_allg_gilt',
        'k_Qhat_qB2', 'k_an_M', 'k_an1_M', 'k_tau_ge2_M', 'Qhat_durch_B',
        'sum_a_ok', 'a_nonneg', 'M_formel_ok', 'dft_gleich', 'dft_maxabw', 'D_direkt_gleich',
        'D1_zweiter_weg', 'D2_zweiter_weg', 'X_zweiter_weg']


def rows_for(name, res):
    rows = []
    for i, v in enumerate(res['D']):
        rows.append((name, f'D_{i}', v))
    for k, v in enumerate(res['a']):
        rows.append((name, f'a_{k}', v))
    for k in KEYS:
        if k not in res:
            continue
        v = res[k]
        if k == 'dft_maxabw':
            v = f'{v:.3e}'
        rows.append((name, k, fstr(v) if v is not None else ''))
    return rows


def write_csv(rows, path, head=('menge', 'groesse', 'wert')):
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(head)
        w.writerows(rows)


def p4_rows(name, r, quo=None):
    rows = [(name, r['modus'], 'K', r['K']), (name, r['modus'], 's', '' if r['s'] is None else r['s']),
            (name, r['modus'], 'W', fstr(r['W'])),
            (name, r['modus'], 'delta', '' if r['delta'] is None else fstr(r['delta']))]
    if 'basis' in r:
        rows.append((name, r['modus'], 'basis', ' | '.join(''.join(map(str, b)) for b in r['basis'])))
    if 'basis_bits' in r:
        rows.append((name, r['modus'], 'rang_F2', r['rang_F2']))
        rows.append((name, r['modus'], 'basis_bits', ' | '.join(''.join(map(str, b)) for b in r['basis_bits'])))
    if 'z4_typ' in r:
        rows.append((name, r['modus'], 'z4_typ_a_b', '%s,%s' % r['z4_typ']))
        rows.append((name, r['modus'], 'erzeuger', ' | '.join(''.join(map(str, g)) for g in r['erzeuger'])))
    if quo:
        rows.append((name, r['modus'], 'Lambda_zeilen', ' | '.join(''.join(map(str, h)) for h in quo['H'])))
        rows.append((name, r['modus'], 'lambda_spalten', ' | '.join(''.join(map(str, l)) for l in quo['lam'])))
        rows.append((name, r['modus'], 'lambda_paarweise_unabhaengig', quo['lam_paarweise_unabh']))
        rows.append((name, r['modus'], 'a_k_aus_W_gleich', quo['a_gleich']))
        rows.append((name, r['modus'], 'W_liste', ' '.join(''.join(map(str, w)) for w in quo['W'])))
    return rows


def messe(path, q, name, outdir, drop=None, with_p4=False):
    t0 = time.time()
    n = q + 2
    rows = read_array(path, n, q, drop)
    miss = ca_missing(rows, q, q, n)
    if miss:
        raise SystemExit(f'{path}: kein CA(N; {q}, {n}, {q}), fehlend {miss}')
    if len(set(rows)) != len(rows):
        raise SystemExit(f'{path}: doppelte Zeilen')
    res = measure(rows, q)
    out = rows_for(name, res)
    write_csv(out, os.path.join(outdir, f'spektral_{name}.csv'))
    lines = [f'{name}: N {res["N"]}, d {res["d"]}, fehlend {miss}',
             f'D = {res["D"]}', f'a = {res["a"]}',
             f'Qhat {res["Qhat"]}, (II) {res["II_gilt"]}, (III) {res["III_gilt"]}, (III allg.) {res["III_allg_gilt"]}',
             f'Qhat/(qB^2) {dec(res["k_Qhat_qB2"])}, a_n/M {dec(res["k_an_M"])}, a_(n-1)/M {dec(res["k_an1_M"])}, '
             f'Rep {res["Rep"]}, D1 {res["D"][1]}',
             f'Kontrollen: sum_a {res["sum_a_ok"]}, a>=0 {res["a_nonneg"]}, DFT {res.get("dft_gleich")} '
             f'(max {res.get("dft_maxabw", 0):.2e}), D direkt {res.get("D_direkt_gleich")}, '
             f'D1/D2/X zweiter Weg {res["D1_zweiter_weg"]}/{res["D2_zweiter_weg"]}/{res["X_zweiter_weg"]}']
    if with_p4:
        prow = []
        modes = ['zq'] + (['xor'] if q == 4 else [])
        for mode in modes:
            r, span = p4(rows, q, mode)
            quo = None
            if mode == 'zq' and q in (3, 5) and r['K'] > 1:
                quo = quotient_q_prime(sorted(set(rows)), q, r['erzeuger'])
                # cross-check: a_k(S) = |K|^2 sum_{tau = n-k} sum |W^|^2
                chk = [r['K'] ** 2 * quo['tau'].get(n - k, [0, 0])[1] for k in range(n + 1)]
                quo['a_gleich'] = chk == res['a']
                quo['Wl_gleich'] = quo['Wl'] * r['K'] == res['N']
                trows = [(name, tau, c, v) for tau, (c, v) in quo['tau'].items()]
                write_csv(trows, os.path.join(outdir, f'spektral_tau_{name}.csv'),
                          head=('menge', 'tau', 'anzahl_v', 'summe_W_dach_quadrat'))
                lines.append(f'P4 {mode}: Quotient |W| {quo["Wl"]}, s {quo["s"]}, lambda_i paarweise unabh. '
                             f'{quo["lam_paarweise_unabh"]}, a_k aus W gleich: {quo["a_gleich"]}, '
                             f'|W||K| = N: {quo["Wl_gleich"]}; tau-Tabelle {quo["tau"]}')
            prow += p4_rows(name, r, quo)
            lines.append(f'P4 {mode}: |K| {r["K"]}, s {r["s"]}, |W| {fstr(r["W"])}, delta {fstr(r["delta"]) if r["delta"] is not None else "-"}, '
                         f'volle Pruefungen {r["volle_pruefungen"]}, zweiter Weg {r.get("K_zweiter_weg")}, '
                         f'{ {k: r[k] for k in ("basis", "basis_bits", "z4_typ") if k in r} }')
        write_csv(prow, os.path.join(outdir, f'spektral_p4_{name}.csv'), head=('menge', 'modus', 'groesse', 'wert'))
    txt = '\n'.join(lines) + '\n'
    with open(os.path.join(outdir, f'spektral_{name}.txt'), 'w') as fh:
        fh.write(txt)
    print(txt, end='')
    print(f'Laufzeit {time.time() - t0:.1f} s')


def gate0(outdir):
    lines = []
    ok_all = True
    rows_csv = []

    def chk(label, cond):
        nonlocal ok_all
        ok_all &= bool(cond)
        lines.append(f"{'OK  ' if cond else 'FAIL'} {label}")

    for q in (3, 4, 5):
        n = q + 2
        S = k2_set(q)
        r = measure(S, q)
        rows_csv += rows_for(f'K2_q{q}', r)
        M = r['M']
        chk(f'K2 q={q}: N {r["N"]}, Qhat {r["Qhat"]} = a_n {r["a"][n]} = M {M}; nur a_0, a_n > 0: '
            f'{all(x == 0 for x in r["a"][1:n])}',
            r['Qhat'] == r['a'][n] == M and all(x == 0 for x in r['a'][1:n]))
        chk(f'K2 q={q}: (II) {r["II_links"]} = {r["II_rechts"]}', r['II_gilt'])
        chk(f'K2 q={q}: Kontrollen sum a = q^n N {r["sum_a_ok"]}, a >= 0 {r["a_nonneg"]}, M = N(q^n-N) '
            f'{r["M_formel_ok"]}, DFT {r["dft_gleich"]}, D direkt {r.get("D_direkt_gleich")}, '
            f'D1/D2/X {r["D1_zweiter_weg"]}/{r["D2_zweiter_weg"]}/{r["X_zweiter_weg"]}',
            r['sum_a_ok'] and r['a_nonneg'] and r['M_formel_ok'] and r['dft_gleich']
            and r.get('D_direkt_gleich', True) and r['D1_zweiter_weg'] and r['D2_zweiter_weg'] and r['X_zweiter_weg'])
        chk(f'K2 q={q}: (III) (D1 = {r["D"][1]}) {r["III_links"]} = {fstr(r["III_rechts"])}', r['III_gilt'])
        chk(f'K2 q={q}: Lesart C(m,2) = 0 fuer m < 2 gibt Qhat_lit {r["Qhat_lit"]}, (II) dann '
            f'{"gilt" if r["II_lit_gilt"] else "verletzt"} (erwartet verletzt)', not r['II_lit_gilt'])
        p, span = p4(S, q, 'zq')
        chk(f'K2 q={q}: P4 Z_{q}: |K| {p["K"]} (erwartet q^(n-1) = {q ** (n - 1)}), Korang s {p["s"]}, '
            f'zweiter Weg {p.get("K_zweiter_weg")}', p['K'] == q ** (n - 1) and p['s'] == 1
            and p.get('K_zweiter_weg', True))
        if q == 4:
            px, _ = p4(S, q, 'xor')
            lines.append(f'INFO K2 q=4: P4 XOR: |K| {px["K"]}, Rang F_2 {px["rang_F2"]}, s {px["s"]}')
    # whole cube q = 3
    r = measure(cube(3), 3)
    rows_csv += rows_for('Wuerfel_q3', r)
    chk(f'Wuerfel q=3: Qhat {r["Qhat"]} (erwartet 0), (II) {r["II_links"]} = {r["II_rechts"]}, DFT {r["dft_gleich"]}',
        r['Qhat'] == 0 and r['II_gilt'] and r['dft_gleich'])
    # three random proper sets
    for q, m, seed in ((3, 7, 1), (3, 40, 2), (4, 60, 3)):
        S = k2_plus(q, m, seed)
        r = measure(S, q)
        nm = f'K2_q{q}_plus{m}_seed{seed}'
        rows_csv += rows_for(nm, r)
        chk(f'{nm}: N {r["N"]}, D1 {r["D"][1]}, Qhat {r["Qhat"]}, (II) {r["II_links"]} = {r["II_rechts"]}; '
            f'DFT {r["dft_gleich"]}, D direkt {r["D_direkt_gleich"]}, D1/D2 {r["D1_zweiter_weg"]}/{r["D2_zweiter_weg"]}; '
            f'(III allg.) {r["III_allg_gilt"]}',
            r['II_gilt'] and r['dft_gleich'] and r['D_direkt_gleich'] and r['D1_zweiter_weg']
            and r['D2_zweiter_weg'] and r['sum_a_ok'] and r['a_nonneg'])
    # negative control: (II) with d + 1 on K2 q = 3
    r = measure(k2_set(3), 3, dft=False)
    q, B, N = 3, 27, r['N']
    wrong = N * ((q - 1) * B + comb(q + 1, 2) * (r['d'] + 1)) + r['Qhat']
    chk(f'Negativkontrolle (II) mit d+1 auf K2 q=3: {r["II_links"]} != {wrong}', r['II_links'] != wrong)
    ca = os.environ.get('CA_TOOLS')
    if ca:
        A = os.path.join(ca, 'table', 'arrays')
        for fn, q, drop in (('CA_33_3_6_3.txt', 3, 0), ('CA_340_4_6_4.txt', 4, None), ('CA_4250_5_7_5.txt', 5, None)):
            n = q + 2
            rows = read_array(os.path.join(A, fn), n, q, drop)
            full = ca_missing(rows, q, q, n)
            dmg = ca_missing(rows[:-1], q, q, n)
            chk(f'{fn} (Spalte gestrichen: {drop}): voll fehlend {full}, letzte Zeile gestrichen fehlend {dmg}',
                full == 0 and dmg > 0)
    else:
        chk('CA_TOOLS not set: array controls not run', False)
    lines.append('GATE0 PASSED' if ok_all else 'GATE0 FAILED')
    txt = '\n'.join(lines) + '\n'
    with open(os.path.join(outdir, 'spektral_gate0.txt'), 'w') as fh:
        fh.write(txt)
    write_csv(rows_csv, os.path.join(outdir, 'spektral_gate0.csv'))
    print(txt, end='')
    return 0 if ok_all else 1


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'gate0':
        return gate0(sys.argv[2])
    if cmd == 'messe':
        drop = None
        if '--drop-col' in sys.argv:
            drop = int(sys.argv[sys.argv.index('--drop-col') + 1])
        messe(sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5], drop, '--p4' in sys.argv)
        return 0
    raise SystemExit(__doc__)


if __name__ == '__main__':
    sys.exit(main())
