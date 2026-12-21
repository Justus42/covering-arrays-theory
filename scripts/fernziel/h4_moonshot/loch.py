#!/usr/bin/env python3
"""H4-Moonshot, Rechnung 3: Loch-Relaxation.

Ein (n+1, q^(k+1), d)-Code hat als Schicht einen (n, q^k, d)-Code C', und jedes Wort einer anderen Schicht
ist (ohne die letzte Spalte) ein tiefes Loch w von C': Abstand >= n - k von jedem Codewort. Frage: Schliessen
die Paarstatistiken um ein einzelnes Loch ein solches Loch aus? Wenn ja, haette jeder (n, q^k, d)-Code
Ueberdeckungsradius < n - k und liesse sich nicht verlaengern, ohne jede Klassifikation.

Variablen: x_c = Lambda_c(w) / gamma_c fuer Konfigurationen c des Tripels (w, y, z), y, z in C' (wie tripel.py,
mit w an der Stelle von x). Bedingungen:
  (D) i, j >= n - k;  l = 0 oder l >= d (und A_l > 0).
  (P) y = z: Lambda = B_i(w); die aeussere Verteilung B eines tiefen Lochs ist durch die k + 1 Momente bestimmt.
  (S) nur y <-> z, also c1 <-> c2.
  (M) Design, gemeinsam fuer (y, z): fuer alle s mit |s| = k
        sum_c prod_r C(c_r, s_r) Lambda_c = Multinom(n; s, n-k) (q-1)^(s1+s2+s3) ((q-1)(q-2))^s4.
      (Die nach i bedingte Form gilt fuer ein Loch nicht: die Traeger sind nicht gleichverteilt.)
  (N) 0 <= x_c <= min(a_i, a_j),  a_i = B_i / (C(n,i)(q-1)^i).
  (R) R_w = sum_c x_c M_c - a a^T >= 0 (Kovarianz der Indikatorfunktion von C' um w, ueber den Stabilisator
      von w gemittelt). Der Rang-1-Term liegt im Block (0, 0): in der rationalen Form ist 1_{S_i} = C(n,i) e_i.
  (K) R_w E_j = 0 fuer j = 0..k (E_j Idempotente des Hamming-Schemas): C' - w ist ein Design der Staerke k,
      und fuer festes y ist z auf je k Koordinaten gleichverteilt. Das sind lineare Gleichungen in x.

Aufruf: loch.py selftest | cell q n k | table      (n, k: Parameter der Schicht C')
"""
import sys
import time
from fractions import Fraction as Fr
from math import comb

import tripel as T
from tripel import configs, dists, gamma, multinom, mds_weights, block_coeffs


def outer_hole(n, q, k):
    """Aeussere Verteilung B_0..B_n eines Worts im Abstand >= n - k (eindeutig)."""
    from flint import fmpq, fmpq_mat
    r = n - k
    idx = list(range(r, n + 1))
    M = fmpq_mat([[fmpq(comb(n - i, s)) for i in idx] + [fmpq(comb(n, s) * q ** (k - s))] for s in range(k + 1)])
    R, rk = M.rref()
    assert rk == k + 1
    B = [Fr(0)] * (n + 1)
    for t, i in enumerate(idx):
        B[i] = Fr(int(R[t, k + 1].p), int(R[t, k + 1].q))
    return B


def canon(c):
    return (c[0], min(c[1], c[2]), max(c[1], c[2]), c[3], c[4])


def build(n, q, k):
    d = n - k + 1
    A = mds_weights(n, q, k)
    B = outer_hole(n, q, k)
    scale = Fr(q) ** (2 * (n - k))
    a = [B[i] / (comb(n, i) * (q - 1) ** i) for i in range(n + 1)]
    fixed, free = {}, {}
    for c in configs(n):
        i, j, l = dists(c)
        if B[i] <= 0 or B[j] <= 0:
            fixed[c] = Fr(0)
        elif l == 0:
            fixed[c] = a[i]          # gamma_c = C(n,i)(q-1)^i, Lambda = B_i
        elif A[l] == 0:
            fixed[c] = Fr(0)
        else:
            free.setdefault(canon(c), []).append(c)
    orbs = sorted(free)
    idx = {o: t for t, o in enumerate(orbs)}
    rows, rhs = [], []
    seen = set()
    for s in configs(k):
        ss = canon(s)
        if ss in seen:
            continue
        seen.add(ss)
        R = Fr(multinom(n, s + (n - k,)) * (q - 1) ** (s[1] + s[2] + s[3]) * ((q - 1) * (q - 2)) ** s[4])
        row, const = {}, Fr(0)
        for c in configs(n):
            h = 1
            for r in range(5):
                h *= comb(c[r], s[r])
                if h == 0:
                    break
            if h == 0:
                continue
            coef = h * gamma(n, q, c)
            if c in fixed:
                const += coef * fixed[c]
            else:
                t = idx[canon(c)]
                row[t] = row.get(t, 0) + coef
        if not row:
            if const != R:
                return dict(inkonsistent=(s, str(const), str(R)), B=B, orbs=orbs)
            continue
        g = max(row.values())
        rows.append({t: Fr(cf, g) for t, cf in row.items()})
        rhs.append((R - const) * scale / g)
    ub = [min(a[dists(o)[0]], a[dists(o)[1]]) * scale for o in orbs]
    mod = dict(n=n, q=q, k=k, d=d, A=A, B=B, a=a, fixed=fixed, orbs=orbs, idx=idx, free=free, rows=rows, rhs=rhs,
               scale=scale, ub=ub, canon=canon)
    mod['blocks_fn'] = blocks_hole
    mod['raw'] = raw_blocks(mod)
    kr = kernel_rows(mod)
    if kr is None:
        mod['inkonsistent'] = 'Kern-Gleichung mit festen Werten verletzt'
        return mod
    mod['nM'] = len(rows)
    mod['rows'] = rows + kr[0]
    mod['rhs'] = rhs + kr[1]
    return mod


def krawtchouk(n, q, j, l):
    return sum((-1) ** s * (q - 1) ** (j - s) * comb(l, s) * comb(n - l, j - s) for s in range(j + 1))


def raw_blocks(mod):
    """Je Block: Konstante (feste Konfigurationen und Rang-1-Term) und lineare Teile je Bahn, exakt, in
    v-Skalierung; dazu die Bilder der Idempotenten E_0..E_k (mal D^2), deren Spalten im Kern liegen muessen."""
    n, q, k = mod['n'], mod['q'], mod['k']
    sc = mod['scale']
    a = mod['a']
    out = []
    for (aa, kk), dct in block_coeffs(n, q).items():
        m = n - aa
        size = m - 2 * kk + 1
        wt = lambda t: t + kk + aa
        keep = [t for t in range(size) if a[wt(t)] > 0]
        if not keep:
            continue
        pos = {t: u for u, t in enumerate(keep)}
        sz = len(keep)
        C0 = [[Fr(0)] * sz for _ in range(sz)]
        Bv = {}
        Al = {}                                  # Bild von A_l (Abstandsmatrix), volle Groesse
        for c, (ip, jp, val) in dct.items():
            Al.setdefault(dists(c)[2], {})
            Al[dists(c)[2]][(ip, jp)] = Al[dists(c)[2]].get((ip, jp), Fr(0)) + val
            if c in mod['fixed']:
                if mod['fixed'][c] == 0:
                    continue
                C0[pos[ip]][pos[jp]] += val * mod['fixed'][c] * sc
            else:
                e = Bv.setdefault(mod['idx'][canon(c)], {})
                key = (pos[ip], pos[jp])
                e[key] = e.get(key, Fr(0)) + val
        if (aa, kk) == (0, 0):                   # Rang-1-Term a a^T; 1_{S_i} = C(n,i) e_i in der rationalen Form
            for t in keep:
                for u in keep:
                    C0[pos[t]][pos[u]] -= a[t] * comb(n, t) * a[u] * comb(n, u) * sc
        D2 = [Fr((q - 1) ** ip, comb(m - 2 * kk, ip - kk)) for ip in range(kk, m - kk + 1)]
        kern = []
        for j in range(k + 1):
            Ej = [[sum(krawtchouk(n, q, j, l) * Al[l].get((u, w), 0) for l in Al) for w in range(size)] for u in range(size)]
            for w in range(size):
                col = [D2[u] * Ej[u][w] for u in keep]
                if any(col):
                    kern.append(col)
        out.append(dict(key=(aa, kk, 0), size=sz, C0=C0, Bv=Bv, kern=kern))
    return out


def kernel_rows(mod):
    """Lineare Gleichungen  (R_w - a a^T) E_j = 0  fuer j = 0..k (C' - w ist ein Design der Staerke k)."""
    rows, rhs = [], []
    for B in mod['raw']:
        sz = B['size']
        for col in B['kern']:
            for u in range(sz):
                row = {}
                for t, e in B['Bv'].items():
                    val = sum(cf * col[w] for (uu, w), cf in e.items() if uu == u)
                    if val:
                        row[t] = val
                const = sum(B['C0'][u][w] * col[w] for w in range(sz))
                if row:
                    g = max(abs(x) for x in row.values())
                    rows.append({t: x / g for t, x in row.items()})
                    rhs.append(-const / g)
                elif const != 0:
                    return None
    return rows, rhs


def blocks_hole(mod, v0, N):
    out = []
    for B in mod['raw']:
        sz = B['size']
        C0 = [row[:] for row in B['C0']]
        for t, e in B['Bv'].items():
            for (u, w), cf in e.items():
                C0[u][w] += cf * v0[t]
        Bw = []
        for col in N:
            Mx = [[Fr(0)] * sz for _ in range(sz)]
            for t, e in B['Bv'].items():
                if col[t]:
                    for (u, w), cf in e.items():
                        Mx[u][w] += cf * col[t]
            Bw.append(Mx)
        out.append(dict(key=B['key'], size=sz, C0=C0, Bw=Bw, E=[1.0] * sz))
    return out


def cell(q, n, k, log=None):
    t0 = time.time()
    mod = build(n, q, k)
    if 'inkonsistent' in mod:
        return dict(q=q, n=n, k=k, urteil='unzulaessig (feste Werte verletzen (M))', B=mod['B'])
    if min(mod['B']) < 0:
        return dict(q=q, n=n, k=k, urteil='unzulaessig (aeussere Verteilung negativ)', B=mod['B'])
    cons, rk, v0, N = T.eliminate(mod)
    res = dict(q=q, n=n, k=k, B=mod['B'], bahnen=len(mod['orbs']), rang=rk)
    if not cons:
        res['urteil'] = 'unzulaessig (Gleichungen)'
        return res
    res['frei'] = len(N)
    lp = T.cutting(mod, v0, N, use_psd=False, log=log)
    res['lp'] = lp['urteil']
    if lp['urteil'].startswith('zul'):
        sd = T.cutting(mod, v0, N, use_psd=True, log=log)
        res['urteil'] = sd['urteil'] + (f", Radius {sd['rad']:.1e}, {sd['schnitte']} Schnitte" if 'rad' in sd else
                                        f", t* = {sd['tstar']:.1e}, {len(sd['beleg'])} Zeilen" if 'tstar' in sd else '')
        res['detail'] = sd
    else:
        res['urteil'] = 'LP: ' + lp['urteil']
    print(f"   Zeit {time.time() - t0:.1f} s", file=sys.stderr)
    return res


def fmt(r):
    B = ' '.join(str(b) for b in r['B'] if b)
    return (f"Schicht ({r['n']}, {r['q']}^{r['k']}, {r['n'] - r['k'] + 1})_{r['q']} | B(Loch) = {B} | "
            f"Bahnen {r.get('bahnen', '-')} Rang {r.get('rang', '-')} frei {r.get('frei', '-')} | {r['urteil']}")


def selftest():
    """Echtes Loch: RS(q, k) ueber F_q (Laenge q) ist Schicht von RS(q+1, k+1); Loch = Wort einer anderen Schicht."""
    import itertools
    for q, k in ((5, 2), (5, 3), (7, 2), (7, 3)):
        n = q
        ev = lambda co: tuple(sum(co[i] * pow(t, i, q) for i in range(len(co))) % q for t in range(q))
        C = [ev(co) for co in itertools.product(range(q), repeat=k)]
        w = ev((0,) * k + (1,))          # t^k: Abstand >= n - k von allen Polynomen kleineren Grads
        assert min(sum(a != b for a, b in zip(w, y)) for y in C) == n - k
        Lam = {}
        for y in C:
            for z in C:
                c = [0] * 5
                for a, b, cc in zip(w, y, z):
                    c[0 if a == b == cc else 1 if a == cc else 2 if a == b else 3 if b == cc else 4] += 1
                Lam[tuple(c)] = Lam.get(tuple(c), 0) + 1
        mod = build(n, q, k)
        xs = {c: Fr(Lam.get(c, 0), gamma(n, q, c)) for c in configs(n)}
        assert all(xs[c] == val for c, val in mod['fixed'].items()), 'feste Werte'
        v = [xs[o] * mod['scale'] for o in mod['orbs']]
        assert all(sum(cf * v[t] for t, cf in row.items()) == b for row, b in zip(mod['rows'], mod['rhs'])), 'Gleichungen'
        assert all(0 <= v[t] <= mod['ub'][t] for t in range(len(v)))
        bl = blocks_hole(mod, v, [])
        ok = all(T.psd_cut(B['C0']) is None for B in bl)
        print(f"selftest Loch RS({n},{k})_{q}: {mod['nM']} Gleichungen (M) und {len(mod['rows']) - mod['nM']} Kern-Gleichungen "
              f"erfuellt, {len(bl)} Bloecke exakt PSD: {ok}")
        assert ok


CONTROLS = [(5, 5, 2), (5, 5, 3), (7, 7, 3), (7, 7, 4), (8, 8, 4), (9, 9, 3), (9, 9, 5), (9, 9, 6), (8, 9, 2), (8, 9, 6)]
TARGETS = [(5, 6, 2), (5, 6, 3), (7, 8, 2), (7, 8, 3), (7, 8, 4), (7, 8, 5), (8, 9, 3), (8, 9, 4), (8, 9, 5),
           (9, 10, 2), (9, 10, 3), (9, 10, 4), (9, 10, 5), (9, 10, 6), (9, 10, 7)]

if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        selftest()
    elif sys.argv[1] == 'cell':
        q, n, k = map(int, sys.argv[2:5])
        print(fmt(cell(q, n, k, log=sys.stdout if '-v' in sys.argv else None)), flush=True)
    elif sys.argv[1] == 'table':
        print('Positivkontrollen (Schicht hat tiefe Loecher, weil der laengere Code existiert):')
        for q, n, k in CONTROLS:
            print(fmt(cell(q, n, k)), flush=True)
        print('Schichten der Laenge q + 1 (kein laengerer Code):')
        for q, n, k in TARGETS:
            print(fmt(cell(q, n, k)), flush=True)
