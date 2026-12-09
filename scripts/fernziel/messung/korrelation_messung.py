#!/usr/bin/env python3
"""KORRELATION-MESSUNG: valuable faces and excess cells on the best arrays CA(N; q, q+2, q).

Usage:
  korrelation_messung.py messe <array> <q> <name> <outdir> [--drop-col c]
  korrelation_messung.py gate0 <outdir>          (needs CA_TOOLS for the damaged-array control)

Own code, standard library only. Nothing from ca-tools is executed; arrays are only read.
Definitions: docs/fernziel/claude/R3_TQ_SATZ_E_FABLE.md (sections 1, 4, 6) and
docs/fernziel/AUFTRAG_KORRELATION_MESSUNG.md.
  t(x)   number of occupied lines through x (x not in S)
  v(F)   sum over x in G_F \\ S of 2/t(x), G_F = A x B' (projections of S cap F)
  V(F)   outer zone ([q] \\ A) x ([q] \\ B')
  eps-valuable: m_F >= 2 and v(F) >= eps*q*(m_F - 1); heavy: m_F >= 3
Measurements:
  K1  distribution of v(F)/(m_F - 1); eta_eps; vbar = sum v / (J d)
  K2  c_eps(x), c_H(x) = number of eps-valuable / heavy faces F with x in V(F), x not in S
  K3  D_F = sum_{x in V(F)} sum_{k not in {i,j}} (r_k(x) - 1)_+, compared with n d - P1
  K4  cells x not in S with t(x) >= q/2; share of high-type cells in the grids of eps-valuable faces
Reuses build_faces, fix_of from ordnung_messung.py and read_array, ca_missing, fs from satz_t_messung.py.
"""
import csv
import hashlib
import json
import os
import sys
import time
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from satz_t_messung import read_array, ca_missing, fs  # noqa: E402
from ordnung_messung import build_faces, fix_of  # noqa: E402

EPS = (Fr(1, 4), Fr(1, 3), Fr(1, 2))
# bins for v(F)/(m_F - 1) in units of q: [lo, hi)
BINS = ((Fr(0), Fr(1, 4)), (Fr(1, 4), Fr(1, 3)), (Fr(1, 3), Fr(1, 2)), (Fr(1, 2), Fr(3, 4)), (Fr(3, 4), Fr(2)))


def fstr(x):
    if x is None:
        return ''
    if isinstance(x, Fr):
        return fs(x) if x.denominator != 1 else str(x.numerator)
    return str(x)


def binlabel(lo, hi):
    return f'[{fstr(lo)}q,{fstr(hi)}q)' if hi != 2 else f'[{fstr(lo)}q,q]'


# ---------------------------------------------------------------- core measurement
def measure(S, q):
    n = q + 2
    B = q ** q
    J = comb(n, 2)
    d = len(S) - B
    Sset = set(S)
    faces = build_faces(S, q, n)          # raises if a 2-face is empty
    # lines
    linecnt = [Counter() for _ in range(n)]
    for p in S:
        for k in range(n):
            linecnt[k][p[:k] + p[k + 1:]] += 1
    L = sum(len(c) for c in linecnt)
    P1 = L - n * B
    rep_budget = sum(c - 1 for lc in linecnt for c in lc.values())      # second path for n d - P1
    # t(x) for all x not in S
    tval = {}
    for x in product(range(q), repeat=n):
        if x in Sset:
            continue
        tval[x] = sum(1 for k in range(n) if (x[:k] + x[k + 1:]) in linecnt[k])
    n0 = sum(1 for t in tval.values() if t == 0)
    sum_exc = sum(t - 1 for t in tval.values() if t >= 2)
    rhs_I = (q - 1) * B - (q + 1) * d + n0 + q * P1
    high = lambda t: 2 * t >= q  # noqa: E731  (t >= q/2)
    n_high = sum(1 for t in tval.values() if high(t))

    # per-face data
    fd = {}
    for key, (m, a, b, Ai, Bj, pts) in faces.items():
        i, j, fix = key
        tcnt = Counter()
        nhigh = 0
        for xa in Ai:
            for yb in Bj:
                p = list(fix)
                p.insert(i, xa)
                p.insert(j, yb)
                p = tuple(p)
                if p in Sset:
                    continue
                t = tval[p]
                tcnt[t] += 1
                if high(t):
                    nhigh += 1
        g = sum(tcnt.values())
        assert g == a * b - m
        assert all(t >= 2 for t in tcnt)
        v = sum((Fr(2 * c, t) for t, c in tcnt.items()), Fr(0))
        fd[key] = dict(m=m, a=a, b=b, v=v, g=g, nhigh=nhigh, D=None)

    def valuable(f, e):
        return f['m'] >= 2 and f['v'] >= e * q * (f['m'] - 1)

    # D_F (K3) for faces that are heavy or valuable for some eps
    for key, f in fd.items():
        if not (f['m'] >= 3 or any(valuable(f, e) for e in EPS)):
            continue
        i, j, fix = key
        Ai, Bj = faces[key][3], faces[key][4]
        D = 0
        for xa in range(q):
            if xa in Ai:
                continue
            for yb in range(q):
                if yb in Bj:
                    continue
                p = list(fix)
                p.insert(i, xa)
                p.insert(j, yb)
                p = tuple(p)
                for k in range(n):
                    if k in (i, j):
                        continue
                    r = linecnt[k].get(p[:k] + p[k + 1:], 0)
                    if r > 1:
                        D += r - 1
        f['D'] = D

    res = dict(q=q, n=n, B=B, J=J, S=len(S), d=d, Jd=J * d, L=L, P1=P1, n0=n0,
               zellen_ausserhalb=len(tval), ueberschusszellen=sum(1 for t in tval.values() if t >= 2),
               sum_t_minus_1=sum_exc, I_rechts=rhs_I, I_gilt=(sum_exc == rhs_I),
               budget_nd_minus_P1=n * d - P1, budget_zweiter_weg=rep_budget,
               budget_gleich=(n * d - P1 == rep_budget),
               flaechen=len(fd), flaechen_m2=sum(1 for f in fd.values() if f['m'] == 2),
               flaechen_schwer=sum(1 for f in fd.values() if f['m'] >= 3),
               t_verteilung=Counter(tval.values()))
    exc_total = sum(f['m'] - 1 for f in fd.values())
    res['sum_m_minus_1'] = exc_total
    res['sum_m_minus_1_gleich_Jd'] = (exc_total == J * d)

    # ---------------- K1
    sum_v = sum((f['v'] for f in fd.values()), Fr(0))
    res['K1_sum_v'] = sum_v
    res['K1_vbar'] = Fr(sum_v, J * d) if d else None
    res['K1_sum_v_gleich_sum_t_minus_1'] = (sum_v == sum_exc)
    for cls, pred in (('m2', lambda f: f['m'] == 2), ('m3', lambda f: f['m'] >= 3)):
        sel = [f for f in fd.values() if pred(f)]
        ratios = sorted(f['v'] / (f['m'] - 1) for f in sel)
        hist = Counter(ratios)
        binc = []
        for lo, hi in BINS:
            ff = [f for f in sel if lo * q <= f['v'] / (f['m'] - 1) < hi * q]
            binc.append((binlabel(lo, hi), len(ff), sum(f['m'] - 1 for f in ff)))
        sv = sum((f['v'] for f in sel), Fr(0))
        sm = sum(f['m'] - 1 for f in sel)
        res[f'K1_{cls}'] = dict(anzahl=len(sel), sum_m_minus_1=sm, sum_v=sv,
                                quotient_der_summen=(sv / sm if sm else None),
                                mittel_der_quotienten=(sum(ratios, Fr(0)) / len(ratios) if ratios else None),
                                min=(ratios[0] if ratios else None), max=(ratios[-1] if ratios else None),
                                median=(ratios[(len(ratios) - 1) // 2] if ratios else None),
                                verteilung=hist, klassen=binc)

    # ---------------- K2 (all cells x not in S, full count)
    flags = {}
    for key, f in fd.items():
        flags[key] = tuple(valuable(f, e) for e in EPS) + (f['m'] >= 3,)
    nfl = len(EPS) + 1
    cvals = {}
    for x, t in tval.items():
        c = [0] * nfl
        for (i, j) in combinations(range(n), 2):
            key = (i, j, fix_of(x, i, j))
            Ai, Bj = faces[key][3], faces[key][4]
            if x[i] in Ai or x[j] in Bj:
                continue
            fl = flags[key]
            for r in range(nfl):
                if fl[r]:
                    c[r] += 1
        cvals[x] = c
    labels = [f'eps={fs(e)}' for e in EPS] + ['H']
    for r, lab in enumerate(labels):
        if r < len(EPS):
            sel = [key for key, f in fd.items() if valuable(f, EPS[r])]
        else:
            sel = [key for key, f in fd.items() if f['m'] >= 3]
        V_total = sum((q - fd[k]['a']) * (q - fd[k]['b']) for k in sel)
        sum_c = sum(c[r] for c in cvals.values())
        w_num = sum((tval[x] - 1) * c[r] for x, c in cvals.items() if tval[x] >= 2)
        mean_a = Fr(w_num, sum_exc) if sum_exc else None
        mean_b = Fr(sum_c, len(tval)) if tval else None
        ratio = (mean_a / mean_b) if (mean_a is not None and mean_b) else None
        dist = Counter(c[r] for x, c in cvals.items() if tval[x] >= 2)
        dist_w = Counter()
        for x, c in cvals.items():
            if tval[x] >= 2:
                dist_w[c[r]] += tval[x] - 1
        dist_all = Counter(c[r] for c in cvals.values())
        res[f'K2_{lab}'] = dict(flaechen=len(sel), sum_V=V_total, sum_c=sum_c, kontrolle_sum_c=(sum_c == V_total),
                                a_gewichtet=mean_a, b_ungewichtet=mean_b, c_quotient=ratio,
                                max_c=max((c[r] for c in cvals.values()), default=0),
                                verteilung_ueberschuss=dist, verteilung_ueberschuss_gewichtet=dist_w,
                                verteilung_alle=dist_all)

    # ---------------- K1 eta, K3, K4 per eps
    for e in EPS:
        sel = [f for f in fd.values() if valuable(f, e)]
        exc_v = sum(f['m'] - 1 for f in sel)
        g_tot = sum(f['g'] for f in sel)
        g_high = sum(f['nhigh'] for f in sel)
        res[f'eps={fs(e)}'] = dict(
            wertvoll=len(sel), wertvoll_m2=sum(1 for f in sel if f['m'] == 2),
            wertvoll_schwer=sum(1 for f in sel if f['m'] >= 3),
            sum_m_minus_1=exc_v, eta=(Fr(exc_v, J * d) if d else None),
            K3_sum_D=sum(f['D'] for f in sel), K3_anteil_budget=(Fr(sum(f['D'] for f in sel), n * d - P1)
                                                                 if n * d - P1 else None),
            K3_flaechen_D_positiv=sum(1 for f in sel if f['D'] > 0),
            K4_gitterzellen=g_tot, K4_hochtyp_gitterzellen=g_high,
            K4_anteil=(Fr(g_high, g_tot) if g_tot else None))
    heavy = [f for f in fd.values() if f['m'] >= 3]
    res['schwer'] = dict(anzahl=len(heavy), K3_sum_D=sum(f['D'] for f in heavy),
                         K3_anteil_budget=(Fr(sum(f['D'] for f in heavy), n * d - P1) if n * d - P1 else None),
                         K3_flaechen_D_positiv=sum(1 for f in heavy if f['D'] > 0),
                         sum_v=sum((f['v'] for f in heavy), Fr(0)))
    res['K4_hochtyp_zellen'] = n_high
    res['K4_hochtyp_ueberschuss'] = sum(1 for t in tval.values() if high(t) and t >= 2)
    return res


# ---------------------------------------------------------------- output
def rows_for(res):
    out = []
    add = lambda *r: out.append([fstr(x) for x in r])  # noqa: E731
    for k in ('q', 'n', 'B', 'J', 'S', 'd', 'Jd', 'L', 'P1', 'n0', 'zellen_ausserhalb', 'ueberschusszellen',
              'sum_t_minus_1', 'I_rechts', 'I_gilt', 'budget_nd_minus_P1', 'budget_zweiter_weg', 'budget_gleich',
              'flaechen', 'flaechen_m2', 'flaechen_schwer', 'sum_m_minus_1', 'sum_m_minus_1_gleich_Jd'):
        add('kennzahl', k, '', res[k])
    for t, c in sorted(res['t_verteilung'].items()):
        add('kennzahl', 't_verteilung', t, c)
    add('K1', 'sum_v', '', res['K1_sum_v'])
    add('K1', 'vbar', '', res['K1_vbar'])
    add('K1', 'sum_v_gleich_sum_t_minus_1', '', res['K1_sum_v_gleich_sum_t_minus_1'])
    for cls in ('m2', 'm3'):
        r = res[f'K1_{cls}']
        lab = 'K1_m=2' if cls == 'm2' else 'K1_m>=3'
        for k in ('anzahl', 'sum_m_minus_1', 'sum_v', 'quotient_der_summen', 'mittel_der_quotienten', 'min',
                  'max', 'median'):
            add(lab, k, '', r[k])
        for name, cnt, sm in r['klassen']:
            add(lab, 'klasse_anzahl', name, cnt)
            add(lab, 'klasse_sum_m_minus_1', name, sm)
        for val, c in sorted(r['verteilung'].items()):
            add(lab, 'verteilung_v_durch_m_minus_1', fstr(val), c)
    for e in EPS:
        r = res[f'eps={fs(e)}']
        lab = f'eps={fs(e)}'
        for k in ('wertvoll', 'wertvoll_m2', 'wertvoll_schwer', 'sum_m_minus_1', 'eta'):
            add(f'K1_{lab}', k, '', r[k])
        for k in ('K3_sum_D', 'K3_anteil_budget', 'K3_flaechen_D_positiv'):
            add(f'K3_{lab}', k[3:], '', r[k])
        for k in ('K4_gitterzellen', 'K4_hochtyp_gitterzellen', 'K4_anteil'):
            add(f'K4_{lab}', k[3:], '', r[k])
    r = res['schwer']
    for k in ('anzahl', 'K3_sum_D', 'K3_anteil_budget', 'K3_flaechen_D_positiv', 'sum_v'):
        add('K3_schwer', k.replace('K3_', ''), '', r[k])
    add('K4', 'hochtyp_zellen_t_ge_q_halbe', '', res['K4_hochtyp_zellen'])
    add('K4', 'davon_ueberschusszellen', '', res['K4_hochtyp_ueberschuss'])
    for lab in [f'eps={fs(e)}' for e in EPS] + ['H']:
        r = res[f'K2_{lab}']
        for k in ('flaechen', 'sum_V', 'sum_c', 'kontrolle_sum_c', 'a_gewichtet', 'b_ungewichtet', 'c_quotient',
                  'max_c'):
            add(f'K2_{lab}', k, '', r[k])
        for c, cnt in sorted(r['verteilung_ueberschuss'].items()):
            add(f'K2_{lab}', 'verteilung_ueberschusszellen', c, cnt)
        for c, cnt in sorted(r['verteilung_ueberschuss_gewichtet'].items()):
            add(f'K2_{lab}', 'verteilung_ueberschusszellen_gewicht_t_minus_1', c, cnt)
        for c, cnt in sorted(r['verteilung_alle'].items()):
            add(f'K2_{lab}', 'verteilung_alle_x_nicht_in_S', c, cnt)
    return out


def write_csv(rows, path):
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['messgroesse', 'schluessel', 'index', 'wert'])
        w.writerows(rows)


def summary(res):
    s = dict(d=res['d'], Jd=res['Jd'], P1=res['P1'], n0=res['n0'], I_gilt=res['I_gilt'],
             vbar=fstr(res['K1_vbar']), budget=res['budget_nd_minus_P1'])
    for e in EPS:
        r = res[f'eps={fs(e)}']
        k2 = res[f'K2_eps={fs(e)}']
        s[f'eps={fs(e)}'] = dict(wertvoll=r['wertvoll'], eta=fstr(r['eta']), K2_a=fstr(k2['a_gewichtet']),
                                 K2_b=fstr(k2['b_ungewichtet']), K2_c=fstr(k2['c_quotient']), K3=r['K3_sum_D'],
                                 K4=fstr(r['K4_anteil']))
    k2 = res['K2_H']
    s['H'] = dict(K2_a=fstr(k2['a_gewichtet']), K2_b=fstr(k2['b_ungewichtet']), K2_c=fstr(k2['c_quotient']),
                  K3=res['schwer']['K3_sum_D'])
    s['K4_hochtyp'] = res['K4_hochtyp_zellen']
    return s


# ---------------------------------------------------------------- commands
def messe(path, q, name, outdir, drop=None):
    t0 = time.time()
    n = q + 2
    rows = read_array(path, n, q, drop)
    miss = ca_missing(rows, q, q, n)
    if miss:
        raise SystemExit(f'not a CA(N; {q}, {n}, {q}): {miss} missing tuples')
    S = set(rows)
    res = measure(sorted(S), q)
    res['quelle'] = dict(datei=os.path.basename(path), sha256=hashlib.sha256(open(path, 'rb').read()).hexdigest(),
                         spalte_gestrichen=drop, N=len(rows), mehrfache_zeilen=len(rows) - len(S),
                         ca_pruefung_fehlend=miss)
    write_csv(rows_for(res), os.path.join(outdir, f'korrelation_{name}.csv'))
    s = summary(res)
    s['quelle'] = res['quelle']
    s['laufzeit_s'] = round(time.time() - t0, 1)
    with open(os.path.join(outdir, f'korrelation_{name}.json'), 'w') as fh:
        json.dump(s, fh, indent=1, sort_keys=True)
    print(json.dumps(s), flush=True)
    return res


def k2_set(q):
    n = q + 2
    return sorted(p for p in product(range(q), repeat=n) if sum(p) % q == 0)


def k2_prediction(q):
    """Hand prediction for the K2 set (sum x_i = 0 mod q).

    Every 2-face is a Latin transversal: m = a = b = q, grid q x q, |G \\ S| = q^2 - q.
    Every line meets S exactly once, so t(x) = n = q + 2 for all x not in S, n0 = 0, P1 = n q^{n-1} - n B.
    v(F) = (q^2 - q) * 2/(q+2), v/(m-1) = 2q/(q+2): valuable iff eps <= 2/(q+2).
      q = 3: 2/5 -> eps 1/4, 1/3 all valuable, 1/2 none.  q = 4: 1/3 -> eps 1/4, 1/3 (equality) all, 1/2 none.
    Outer zones empty: c = 0, D_F = 0; budget n d - P1 = 0.
    """
    n = q + 2
    B = q ** q
    J = comb(n, 2)
    d = q ** (n - 1) - B
    nf = J * q ** (n - 2)
    out_cells = q ** n - q ** (n - 1)
    allv = {e: (e <= Fr(2, q + 2)) for e in EPS}
    return dict(d=d, nf=nf, vbar=Fr(2 * q, q + 2), P1=n * q ** (n - 1) - n * B, n0=0, budget=0,
                allv=allv, out_cells=out_cells, n_high=out_cells,
                sum_exc=(q + 1) * out_cells, ratio=Fr(2 * q, q + 2))


def gate0(outdir):
    lines = []
    ok_all = True

    def chk(label, cond):
        nonlocal ok_all
        ok_all &= bool(cond)
        lines.append(f"{'OK  ' if cond else 'FAIL'} {label}")

    for q in (3, 4):
        S = k2_set(q)
        res = measure(S, q)
        P = k2_prediction(q)
        chk(f'K2 q={q}: d = {res["d"]} (pred {P["d"]}), Flaechen {res["flaechen"]} (pred {P["nf"]}), '
            f'alle m = q: {res["flaechen_schwer"] == P["nf"] if q >= 3 else None}',
            res['d'] == P['d'] and res['flaechen'] == P['nf'] and res['flaechen_schwer'] == P['nf'])
        chk(f'K2 q={q}: vbar = {fstr(res["K1_vbar"])} (pred {fstr(P["vbar"])})', res['K1_vbar'] == P['vbar'])
        r3 = res['K1_m3']
        chk(f'K2 q={q}: v/(m-1) alle = {fstr(r3["min"])}..{fstr(r3["max"])} (pred {fstr(P["ratio"])})',
            r3['min'] == P['ratio'] and r3['max'] == P['ratio'])
        chk(f'K2 q={q}: P1 = {res["P1"]}, n0 = {res["n0"]} (pred {P["P1"]}, 0); (I) {res["sum_t_minus_1"]} = '
            f'{res["I_rechts"]} (pred {P["sum_exc"]})',
            res['P1'] == P['P1'] and res['n0'] == 0 and res['I_gilt'] and res['sum_t_minus_1'] == P['sum_exc'])
        chk(f'K2 q={q}: Budget n d - P1 = {res["budget_nd_minus_P1"]} (pred 0), zweiter Weg '
            f'{res["budget_zweiter_weg"]}', res['budget_nd_minus_P1'] == 0 and res['budget_gleich'])
        for e in EPS:
            r = res[f'eps={fs(e)}']
            exp_n = P['nf'] if P['allv'][e] else 0
            chk(f'K2 q={q} eps={fs(e)}: wertvoll {r["wertvoll"]} (pred {exp_n}, '
                f'{"alle" if P["allv"][e] else "keine"}), eta = {fstr(r["eta"])} (pred {1 if P["allv"][e] else 0})',
                r['wertvoll'] == exp_n and r['eta'] == (1 if P['allv'][e] else 0))
            k2 = res[f'K2_eps={fs(e)}']
            chk(f'K2 q={q} eps={fs(e)}: c_eps max {k2["max_c"]}, sum {k2["sum_c"]} (pred 0); K3 sum D = '
                f'{r["K3_sum_D"]} (pred 0)', k2['max_c'] == 0 and k2['sum_c'] == 0 and r['K3_sum_D'] == 0)
            exp_share = Fr(1) if P['allv'][e] else None
            chk(f'K2 q={q} eps={fs(e)}: K4 Anteil {fstr(r["K4_anteil"])} (pred {fstr(exp_share)})',
                r['K4_anteil'] == exp_share)
        k2 = res['K2_H']
        chk(f'K2 q={q} H: c_H max {k2["max_c"]} (pred 0); K3 schwer sum D = {res["schwer"]["K3_sum_D"]} (pred 0)',
            k2['max_c'] == 0 and res['schwer']['K3_sum_D'] == 0)
        chk(f'K2 q={q}: Hochtyp-Zellen {res["K4_hochtyp_zellen"]} (pred {P["n_high"]})',
            res['K4_hochtyp_zellen'] == P['n_high'])
    # negative control for the identity check: (I) with d + 1 must fail on K2 q = 3
    res = measure(k2_set(3), 3)
    q = 3
    wrong = (q - 1) * res['B'] - (q + 1) * (res['d'] + 1) + res['n0'] + q * res['P1']
    chk(f'Negativkontrolle (I) mit d+1 auf K2 q=3: {res["sum_t_minus_1"]} != {wrong}', res['sum_t_minus_1'] != wrong)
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
            r = measure(sorted(set(rows)), q)
            chk(f'{fn}: (I) {r["sum_t_minus_1"]} = (q-1)B - (q+1)d + n0 + qP1 = {r["I_rechts"]} '
                f'(d {r["d"]}, n0 {r["n0"]}, P1 {r["P1"]})', r['I_gilt'])
    else:
        chk('CA_TOOLS not set: array controls not run', False)
    lines.append('GATE0 PASSED' if ok_all else 'GATE0 FAILED')
    txt = '\n'.join(lines) + '\n'
    with open(os.path.join(outdir, 'korrelation_gate0.txt'), 'w') as fh:
        fh.write(txt)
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
        messe(sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5], drop)
        return 0
    raise SystemExit(__doc__)


if __name__ == '__main__':
    sys.exit(main())
