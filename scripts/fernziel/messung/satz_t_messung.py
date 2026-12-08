#!/usr/bin/env python3
"""SATZ-T-MESSUNG: Satz T (Fable) und das M3-Konto an echten Arrays CA(N; q, q+2, q) nachmessen.

Aufruf:
  satz_t_messung.py messe <array> <q> <name> <outdir> [--drop-col c]
  satz_t_messung.py gate0 <outdir>

Eigener Code, std-only (Python 3). Nichts aus ca-tools wird ausgefuehrt; die Arrays werden nur gelesen.
Definitionen wie in docs/fernziel/claude/R3_TQ_M3P_GEGENKONTO_FABLE.md (L0, L1, Satz T),
docs/fernziel/R3_TQ_RHO_EXAKT.md (rho, Z, T) und docs/fernziel/katalog/KATALOG_BILLIG.md (Flaechentypen,
Profil, Muster). Die Zeilen werden als Menge S gelesen (Vielfachheiten werden gezaehlt und genannt).
"""
import csv
import hashlib
import json
import os
import random
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
RHO_Q = {3: Fr(14, 15), 4: Fr(1), 5: Fr(1), 6: Fr(1)}          # A3 (R3_TQ_RHO_EXAKT.md)
KAT_SCHWELLE = {4: Fr(3, 2), 5: Fr(13, 10)}                      # KATALOG_BILLIG.md


def fs(x):
    x = Fr(x)
    return f"{x.numerator}/{x.denominator}"


# ---------------------------------------------------------------- Einlesen und CA-Pruefung
def read_array(path, n, q, drop_col=None):
    rows = []
    with open(path) as fh:
        for ln, line in enumerate(fh, 1):
            tok = line.split()
            vals = [int(x) for x in tok]
            k0 = n + (1 if drop_col is not None else 0)
            if len(vals) != k0 or any(v < 0 or v >= q for v in vals):
                raise SystemExit(f"Formatfehler Zeile {ln}: {line!r}")
            if drop_col is not None:
                vals = vals[:drop_col] + vals[drop_col + 1:]
            rows.append(tuple(vals))
    return rows


def ca_missing(rows, t, q, n):
    """Zahl der nicht abgedeckten t-Tupel ueber alle t-Spaltenmengen (eigene Pruefung)."""
    miss = 0
    for cols in combinations(range(n), t):
        seen = {tuple(r[c] for c in cols) for r in rows}
        miss += q ** t - len(seen)
    return miss


def essential_rows(rows, t, q, n):
    """Zeilenindizes, die ein t-Tupel als einzige abdecken."""
    ess = set()
    for cols in combinations(range(n), t):
        cnt = Counter(tuple(r[c] for c in cols) for r in rows)
        for i, r in enumerate(rows):
            if cnt[tuple(r[c] for c in cols)] == 1:
                ess.add(i)
    return ess


# ---------------------------------------------------------------- 3-Schnitt-Merkmale (Katalog)
def sec_feats(q, S):
    """S: Menge von 3-Tupeln, lochfrei. Merkmale wie KATALOG_BILLIG §1 (Definitionen)."""
    n = q + 2
    k = len(S) - q
    info = {}
    P = defaultdict(list)
    for p in S:
        for c in range(3):
            P[c, p[c]].append(p)
    Z = 0
    typ = Counter()
    exs = Counter()
    for c in range(3):
        free = [d for d in range(3) if d != c]
        for g in range(q):
            pts = P[c, g]
            m = len(pts)
            assert m >= 1, 'Loch im 3-Schnitt'
            pr = {d: {p[d] for p in pts} for d in free}
            a, b = len(pr[free[0]]), len(pr[free[1]])
            info[c, g] = (m, a, b, pr)
            Z += q * (m - 1) - (a * b - m)
            if m == 1:
                ty = 'sing'
            elif m == 2 and a == 2 and b == 2:
                ty = 'zw'
            elif m == 2:
                ty = 'pin'
            else:
                ty = 'heavy'
            typ[ty] += 1
            exs[ty] += m - 1
    # Geraden
    proj = [Counter((p[1], p[2]) for p in S), Counter((p[0], p[2]) for p in S), Counter((p[0], p[1]) for p in S)]
    hist = Counter()
    for d in range(3):
        for v in proj[d].values():
            hist[v] += 1
    T = 0
    for w in product(range(q), repeat=3):
        if w in S:
            continue
        if (w[1], w[2]) in proj[0] and (w[0], w[2]) in proj[1] and (w[0], w[1]) in proj[2]:
            T += 1
    # Pin mit Wand, Muster, Muster_reg
    pinwand = muster = muster_reg = 0
    for c in range(3):
        free = [d for d in range(3) if d != c]
        zw = [g for g in range(q) if info[c, g][0] == 2 and info[c, g][1] == 2 and info[c, g][2] == 2]
        has_pw = False
        for g in range(q):
            m, a, b, pr = info[c, g]
            if m != 2 or (a == 2 and b == 2):
                continue
            ax = free[0] if a == 1 else free[1]
            val = next(iter(pr[ax]))
            if all(info[ax, bb][0] == 1 for bb in range(q) if bb != val):
                pinwand += 1
                has_pw = True
                other = free[1] if ax == free[0] else free[0]
                for h in zw:
                    for p in P[c, h]:
                        if info[other, p[other]][0] == 1:
                            muster_reg = 1
        if zw and has_pw:
            muster = 1
    cls = []
    for c in range(3):
        tr = sorted(((m, max(a, b), min(a, b)) for (cc, g), (m, a, b, _) in info.items() if cc == c and m >= 2),
                    reverse=True)
        cls.append('[' + ','.join(f"{m}/{a}/{b}" for m, a, b in tr) + ']')
    fam = '+'.join(x for x, key in (('Z', 'zw'), ('P', 'pin'), ('S', 'heavy')) if typ[key]) or '-'
    cost = Fr(Z) + Fr(3 * q, n) * T                     # Z + (3q/n) T
    rho = cost / (q * k) if k > 0 else None
    return dict(k=k, Z=Z, T=T, cost=cost, rho=rho, sing=typ['sing'], zw=typ['zw'], pin=typ['pin'],
                heavy=typ['heavy'], exs_zw=exs['zw'], exs_pin=exs['pin'], exs_heavy=exs['heavy'],
                lines=';'.join(f"{l}:{hist[l]}" for l in sorted(hist)), pinwand=pinwand, muster=muster,
                muster_reg=muster_reg, profil=''.join(sorted(cls)), fam=fam)


def load_katalog(q):
    path = os.path.join(REPO, 'docs', 'fernziel', 'katalog', f'katalog_q{q}.csv')
    if not os.path.exists(path):
        return None
    keys = set()
    with open(path) as fh:
        for r in csv.DictReader(fh):
            keys.add((int(r['k']), r['rho'], int(r['Z']), int(r['T']), r['profil'], r['geradenlaengen'],
                      int(r['n_singleton']), int(r['n_zweier']), int(r['n_pin']), int(r['n_schwer']),
                      int(r['muster'])))
    return keys


# ---------------------------------------------------------------- Hauptmessung
def measure(S, q, with_sections=True):
    n = q + 2
    B = q ** q
    J = comb(n, 2)
    res = {}
    d = len(S) - B
    res['n'] = n
    res['B'] = B
    res['S'] = len(S)
    res['d'] = d
    # --- Geraden und Typen t(p)
    occ = [set() for _ in range(n)]
    for p in S:
        for l in range(n):
            occ[l].add(p[:l] + p[l + 1:])
    L = sum(len(o) for o in occ)
    tp = {}
    for p in product(range(q), repeat=n):
        tp[p] = sum(1 for l in range(n) if p[:l] + p[l + 1:] in occ[l])
    A = {p for p, t in tp.items() if t == n}
    assert S <= A
    hist_t = Counter(tp.values())
    hist_t_out = Counter(t for p, t in tp.items() if p not in S)
    n0 = hist_t[0]
    sumW = sum(t - 1 for p, t in tp.items() if t >= 2 and t < n)
    res.update(L=L, L_je_richtung=[len(o) for o in occ], A=len(A), A_minus_B=len(A) - B,
               t_hist={str(t): hist_t[t] for t in sorted(hist_t)},
               t_hist_ausserhalb_S={str(t): hist_t_out[t] for t in sorted(hist_t_out)},
               n0=n0, sum_W_t_minus_1=sumW)
    # Bilanz Schritt 1-4 (exakt): sum_W (t-1) + (q+1)(|A|-B) = (q-1)B + q(L - nB) + n0
    lhs_id = sumW + (q + 1) * (len(A) - B)
    rhs_id = (q - 1) * B + q * (L - n * B) + n0
    res['bilanz_schritt4'] = dict(links=lhs_id, rechts=rhs_id, gleich=lhs_id == rhs_id,
                                  geradenueberschuss_q_L_minus_nB=q * (L - n * B), n0=n0)
    # --- 2-Flaechen
    faces = {}
    for (i, j) in combinations(range(n), 2):
        dct = defaultdict(list)
        for p in S:
            dct[p[:i] + p[i + 1:j] + p[j + 1:]].append(p)
        assert len(dct) == B, 'nicht lochfrei'
        faces[i, j] = dct
    facem = {}
    facetyp = {}
    flist = []          # (i, j, fix, m, a, b, typ, pts, Ai, Bj)
    typ_cnt = Counter()
    m_hist = Counter()
    ab_hist = Counter()
    sum_ab = 0
    l04_ok = True
    l01_ok = True
    sum_AF = 0
    for (i, j), dct in faces.items():
        per_orient = 0
        for fix, pts in dct.items():
            m = len(pts)
            Ai = {p[i] for p in pts}
            Bj = {p[j] for p in pts}
            a, b = len(Ai), len(Bj)
            facem[i, j, fix] = m
            if m == 1:
                ty = 'singleton'
            elif m == 2 and a == 2 and b == 2:
                ty = 'zweier'
            elif m == 2:
                ty = 'pin'
            else:
                ty = 'schwer'
            facetyp[i, j, fix] = ty
            typ_cnt[ty] += 1
            m_hist[m] += 1
            if m >= 2:
                ab_hist[a * b] += 1
                sum_ab += a * b
                flist.append((i, j, fix, m, a, b, ty, pts, Ai, Bj))
                # L0.1 und |A cap F|
                cntA = 0
                for x in range(q):
                    for y in range(q):
                        p = list(fix)
                        p.insert(i, x)
                        p.insert(j, y)
                        p = tuple(p)
                        both = (p[:i] + p[i + 1:] in occ[i]) and (p[:j] + p[j + 1:] in occ[j])
                        if both != (x in Ai and y in Bj):
                            l01_ok = False
                        cntA += p in A
                per_orient += cntA - 1
        sum_AF += per_orient
        if per_orient != len(A) - B:
            l04_ok = False
    res.update(flaechen_gesamt=J * B, flaechentypen=dict(typ_cnt), m_hist={str(k): m_hist[k] for k in sorted(m_hist)},
               ab_hist_nichtsingleton={str(k): ab_hist[k] for k in sorted(ab_hist)},
               sum_ab_nichtsingleton=sum_ab, L0_1_ok=l01_ok, L0_4_ok=l04_ok,
               mittel_L0_4=fs(Fr(2, n) * sum_AF))
    # Pruefung Sum_F (m_F - 1) = J d
    assert sum(m - 1 for (_, _, _, m, *_r) in flist) == J * d
    # --- Satz T
    lhs = (q - 1) * B
    st = dict(links=lhs, rechts_leer=sum_ab, verhaeltnis_leer=float(Fr(sum_ab, lhs)))

    def grid(f):
        i, j, fix, m, a, b, ty, pts, Ai, Bj = f
        out = []
        for x in Ai:
            for y in Bj:
                p = list(fix)
                p.insert(i, x)
                p.insert(j, y)
                out.append(tuple(p))
        return out

    def splits(key, name):
        vals = sorted({key(f) for f in flist}, reverse=True)
        order = sorted(flist, key=key, reverse=True)
        U = set()
        rest = sum_ab
        idx = 0
        rowsx = [dict(regel=f"{name} >= {vals[0] + 1} (N^d leer)", Nd=0, U=0, rechts=sum_ab,
                      verhaeltnis=float(Fr(sum_ab, lhs)))]
        for s in vals:
            while idx < len(order) and key(order[idx]) >= s:
                f = order[idx]
                U.update(grid(f))
                rest -= f[4] * f[5]
                idx += 1
            r = (q + 1) * len(U) + rest
            rowsx.append(dict(regel=f"{name} >= {s}", Nd=idx, U=len(U), rechts=r, verhaeltnis=float(Fr(r, lhs))))
        return rowsx

    st['zerlegungen_m'] = splits(lambda f: f[3], 'm_F')
    st['zerlegungen_ab'] = splits(lambda f: f[4] * f[5], 'a_F b_F')
    allrows = st['zerlegungen_m'] + st['zerlegungen_ab']
    best = min(allrows, key=lambda r: r['rechts'])
    st['beste'] = best
    st['schwer_in_Nd'] = next(r for r in st['zerlegungen_m'] if r['regel'] == 'm_F >= 3') \
        if any(r['regel'] == 'm_F >= 3' for r in st['zerlegungen_m']) else None
    st['verletzt'] = any(r['rechts'] < lhs for r in allrows)
    res['satz_t'] = st
    # Zerlegung des Spielraums bei N^d = leer:
    # rechts - links = [sum_ab - (sum_W(t-1) + (q+1)(|A|-B))] + [q(L-nB) + n0]
    res['spielraum_leer'] = dict(gesamt=sum_ab - lhs,
                                 schritt5=sum_ab - lhs_id,
                                 schritt1_geraden=q * (L - n * B), schritt3_t0=n0)
    # --- schwere Flaechen: Bauform
    heavy = [f for f in flist if f[3] >= 3]
    res['schwer'] = heavy_structure(q, n, B, heavy, facem, facetyp, tp, S, grid)
    # --- 3-Schnitte
    if with_sections:
        res['schnitte'] = sections(q, n, S, d)
    return res


def heavy_structure(q, n, B, heavy, facem, facetyp, tp, S, grid):
    out = dict(anzahl=len(heavy))
    if not heavy:
        return out
    # (a) Vereinzelung: in jedem der q Schnitte durch F (dritte Achse l) sind die beiden anderen
    # Ebenen durch jeden Zeugenpunkt p in S cap F Singletons?
    per_F = Counter()
    plane_typ = Counter()
    nonsing_per_pair = Counter()
    iso_pairs = 0
    tot_pairs = 0
    sing_planes = 0
    tot_planes = 0
    for (i, j, fix, m, a, b, ty, pts, Ai, Bj) in heavy:
        cnt_l = 0
        for l in range(n):
            if l in (i, j):
                continue
            ok = True
            ns = 0
            for p in pts:
                for u in (i, j):
                    x, y = min(u, l), max(u, l)
                    key = (x, y, p[:x] + p[x + 1:y] + p[y + 1:])
                    tot_planes += 1
                    plane_typ[facetyp[key]] += 1
                    if facem[key] == 1:
                        sing_planes += 1
                    else:
                        ok = False
                        ns += 1
            nonsing_per_pair[ns] += 1
            tot_pairs += 1
            if ok:
                iso_pairs += 1
                cnt_l += 1
        per_F[cnt_l] += 1
    out['vereinzelt_schnitte_je_F_hist'] = {str(k): per_F[k] for k in sorted(per_F)}
    out['vereinzelt_alle_q_schnitte'] = per_F[q]
    out['anteil_schnitte_vereinzelt'] = float(Fr(iso_pairs, tot_pairs))
    out['anteil_ebenen_singleton'] = float(Fr(sing_planes, tot_planes))
    out['ebenen_durch_zeugen_typ'] = dict(plane_typ)
    out['nichtsingleton_ebenen_je_F_und_schnitt_hist'] = {str(k): nonsing_per_pair[k] for k in sorted(nonsing_per_pair)}
    # (b) Typ der Gitterpunkte ausserhalb S
    gt = Counter()
    U = set()
    for f in heavy:
        g = grid(f)
        U.update(g)
        for p in g:
            if p not in S:
                gt[tp[p]] += 1
    out['gitter_ausserhalb_S_t_hist'] = {str(k): gt[k] for k in sorted(gt)}
    out['U_schwer'] = len(U)
    out['U_schwer_durch_B'] = float(Fr(len(U), B))
    # (c) Schichten: parallele schwere Nachbarn (gleiche Orientierung, Festwerte in genau einer
    # Koordinate verschieden) und Konzentration der Festwerte
    hset = defaultdict(set)
    for (i, j, fix, *_r) in heavy:
        hset[i, j].add(fix)
    nb = Counter()
    nbpos = Counter()
    for (i, j), fixes in hset.items():
        for fix in fixes:
            c = 0
            per = []
            for pos in range(n - 2):
                cp = 0
                for v in range(q):
                    if v != fix[pos] and fix[:pos] + (v,) + fix[pos + 1:] in fixes:
                        cp += 1
                per.append(cp)
                c += cp
            nb[c] += 1
            nbpos[','.join(str(x) for x in sorted(per, reverse=True))] += 1
    out['parallele_schwere_nachbarn_hist'] = {str(k): nb[k] for k in sorted(nb)}
    out['parallele_schwere_nachbarn_je_festkoordinate_hist'] = dict(nbpos.most_common())
    konst = Counter()
    for (i, j), fixes in hset.items():
        konst[sum(1 for pos in range(n - 2) if len({f[pos] for f in fixes}) == 1)] += 1
    out['orientierungen_nach_zahl_konstanter_festkoordinaten'] = {str(k): konst[k] for k in sorted(konst)}
    conc = []
    for (i, j), fixes in hset.items():
        tot = len(fixes)
        for pos in range(n - 2):
            cv = Counter(f[pos] for f in fixes)
            conc.append(max(cv.values()) * q / tot)
    out['festwert_konzentration_max'] = max(conc)
    out['festwert_konzentration_mittel'] = sum(conc) / len(conc)
    out['je_orientierung'] = {f"{i}{j}": len(v) for (i, j), v in sorted(hset.items())}
    return out


def sections(q, n, S, d):
    kat = load_katalog(q)
    thr = KAT_SCHWELLE.get(q)
    agg_k = Counter()
    agg_rho = defaultdict(lambda: [0, 0, Fr(0)])        # rho -> [Schnitte, sum k, sum cost]
    agg_prof = defaultdict(lambda: [0, 0, Fr(0)])
    agg_fam = defaultdict(lambda: [0, 0, Fr(0)])
    agg_cls = defaultdict(lambda: [0, 0, Fr(0)])        # (k, rho, fam, profil, lines, muster) -> ...
    muster = [0, 0, Fr(0)]
    muster_reg = [0, 0, Fr(0)]
    tot_k = 0
    tot_cost = Fr(0)
    T_k0 = 0
    nsec = 0
    min_rho = None
    kat_in = kat_out = 0
    kat_out_list = Counter()
    exs = Counter()
    rows_check = []
    for tri in combinations(range(n), 3):
        rest = [c for c in range(n) if c not in tri]
        dct = defaultdict(set)
        for p in S:
            dct[tuple(p[c] for c in rest)].add(tuple(p[c] for c in tri))
        assert len(dct) == q ** (n - 3)
        for fix, P3 in dct.items():
            f = sec_feats(q, P3)
            nsec += 1
            k = f['k']
            tot_k += k
            tot_cost += f['cost']
            agg_k[k] += 1
            exs['zw'] += f['exs_zw']
            exs['pin'] += f['exs_pin']
            exs['heavy'] += f['exs_heavy']
            if k == 0:
                T_k0 += f['T']
                rk = 'k=0'
            else:
                rk = f['rho']
                if min_rho is None or rk < min_rho:
                    min_rho = rk
            for agg, key in ((agg_rho, rk), (agg_prof, f['profil']), (agg_fam, f['fam']),
                             (agg_cls, (k, fs(rk) if k else '-', f['fam'], f['profil'], f['lines'], f['muster']))):
                agg[key][0] += 1
                agg[key][1] += k
                agg[key][2] += f['cost']
            for acc, flag in ((muster, f['muster']), (muster_reg, f['muster_reg'])):
                if flag:
                    acc[0] += 1
                    acc[1] += k
                    acc[2] += f['cost']
            if kat is not None and k > 0 and f['rho'] < thr:
                key = (k, fs(f['rho']), f['Z'], f['T'], f['profil'], f['lines'], f['sing'], f['zw'], f['pin'],
                       f['heavy'], f['muster'])
                if key in kat:
                    kat_in += 1
                else:
                    kat_out += 1
                    kat_out_list[key] += 1
            if k > 0:
                rows_check.append(sorted(P3))
    assert tot_k == comb(n, 3) * d, (tot_k, comb(n, 3) * d)
    out = dict(anzahl=nsec, sum_k=tot_k, sum_kosten=fs(tot_cost), rho_mittel_gewichtet=fs(tot_cost / (q * tot_k)),
               rho_mittel_gewichtet_dez=float(tot_cost / (q * tot_k)), T_in_k0_schnitten=T_k0,
               min_rho=fs(min_rho) if min_rho is not None else None,
               ueberschuss_anteile=dict(zweier=float(Fr(exs['zw'], 3 * tot_k)), pin=float(Fr(exs['pin'], 3 * tot_k)),
                                        schwer=float(Fr(exs['heavy'], 3 * tot_k))))
    out['k_hist'] = {str(k): agg_k[k] for k in sorted(agg_k)}

    def tab(agg, keyf=str):
        return [dict(schluessel=keyf(k), schnitte=v[0], sum_k=v[1], anteil_k=float(Fr(v[1], tot_k)),
                     anteil_kosten=float(v[2] / tot_cost)) for k, v in agg.items()]
    out['rho'] = sorted(tab(agg_rho, lambda r: r if r == 'k=0' else fs(r)),
                        key=lambda r: (-1 if r['schluessel'] == 'k=0' else Fr(r['schluessel'])))
    out['familien'] = sorted(tab(agg_fam), key=lambda r: -r['sum_k'])
    out['profile'] = sorted(tab(agg_prof), key=lambda r: -r['sum_k'])
    out['klassen'] = sorted(tab(agg_cls, lambda k: '|'.join(str(x) for x in k)), key=lambda r: -r['sum_k'])
    s_fam = [r for r in out['klassen'] if r['schluessel'].split('|')[2] == 'S']
    out['familie_S_klassen'] = s_fam
    out['muster_H2'] = dict(schnitte=muster[0], sum_k=muster[1], anteil_k=float(Fr(muster[1], tot_k)),
                            anteil_kosten=float(muster[2] / tot_cost))
    out['muster_reg'] = dict(schnitte=muster_reg[0], sum_k=muster_reg[1], anteil_k=float(Fr(muster_reg[1], tot_k)),
                             anteil_kosten=float(muster_reg[2] / tot_cost))
    if kat is not None:
        out['katalog_abgleich'] = dict(schwelle=fs(thr), im_katalog=kat_in, nicht_im_katalog=kat_out,
                                       fehlende=[list(map(str, k)) + [c] for k, c in kat_out_list.most_common(10)])
    out['_stichprobe'] = rows_check
    return out


def m6_bound(q, rho):
    theta = 1 - Fr(2 * q, (q + 1) ** 2)
    Gamma = theta * rho / 3 + Fr(2, q + 1)
    J = comb(q + 2, 2)
    den = q * J * (1 - Gamma) + q + 1
    num = Fr((q - 1) * q ** q)
    dd = num / den
    return -(-dd.numerator // dd.denominator)


# ---------------------------------------------------------------- Kreuzpruefung mit A3/Katalog-Code
def crosscheck(q, samples):
    sys.path.insert(0, os.path.join(REPO, 'scripts', 'fernziel', 'rho_exakt'))
    sys.path.insert(0, os.path.join(REPO, 'scripts', 'fernziel', 'katalog'))
    from count_ref import counts  # noqa
    from feat_ref import feats    # noqa
    bad = 0
    for P3 in samples:
        S3 = set(map(tuple, P3))
        mine = sec_feats(q, S3)
        c = counts(q, S3)
        ref = feats(q, sorted(S3))
        chk = [(mine['Z'], c['Z']), (mine['T'], c['T']), (fs(mine['rho']), ref['rho']), (mine['lines'], ref['lines']),
               (mine['profil'], ref['profil']), (mine['muster'], ref['muster']), (mine['muster_reg'], ref['muster_reg']),
               (mine['pinwand'], ref['pinwand']), (mine['zw'], ref['zw']), (mine['pin'], ref['pin']),
               (mine['heavy'], ref['heavy'])]
        bad += sum(1 for x, y in chk if x != y)
    return len(samples), bad


# ---------------------------------------------------------------- Gate 0
def gate0(outdir):
    log = []

    def say(*a):
        s = ' '.join(str(x) for x in a)
        print(s, flush=True)
        log.append(s)
    ok = True
    # (a) K2 = {sum x_i = 0 mod q}
    for q in (3, 4):
        n = q + 2
        B = q ** q
        K2 = {p for p in product(range(q), repeat=n) if sum(p) % q == 0}
        r = measure(K2, q, with_sections=False)
        b = r['bilanz_schritt4']
        fable = (q - 1) * B + q * n * (q - 1) * B - (q + 1) * (q * q - 1) * B
        cond = (r['sum_W_t_minus_1'] == 0 and r['A'] == q ** n and r['L'] == n * q ** (n - 1) and b['gleich']
                and fable == 0 and b['geradenueberschuss_q_L_minus_nB'] == q * n * (q - 1) * B
                and r['A_minus_B'] * (q + 1) == (q + 1) * (q * q - 1) * B and not r['satz_t']['verletzt']
                and r['L0_1_ok'] and r['L0_4_ok'])
        ok &= cond
        say(f"K2 q={q}: |S|={len(K2)} W-Summe={r['sum_W_t_minus_1']} |A|={r['A']} (=q^n: {r['A'] == q ** n}) "
            f"L={r['L']} (=n q^(n-1): {r['L'] == n * q ** (n - 1)}); Bilanz Schritt 1-4 links={b['links']} rechts={b['rechts']} "
            f"gleich={b['gleich']}; Fable §6: (q-1)B + qn(q-1)B - (q+1)(q^2-1)B = {fable}; "
            f"Satz T Endform: links={r['satz_t']['links']} rechts(N^d leer)={r['satz_t']['rechts_leer']} "
            f"beste={r['satz_t']['beste']['rechts']} verletzt={r['satz_t']['verletzt']}; L0.1={r['L0_1_ok']} L0.4={r['L0_4_ok']} "
            f"-> {'OK' if cond else 'FEHLER'}")
    # (b) zufaellige lochfreie Mengen (wie r3r4_tq_satz_t.py)
    rng = random.Random(20261208)
    for q, trials in ((3, 30), (4, 6)):
        n = q + 2
        pts = list(product(range(q), repeat=n))
        viol = 0
        idfail = 0
        minratio = None
        for _ in range(trials):
            S = set(rng.sample(pts, rng.randrange(q ** q, 2 * q ** q)))
            for (i, j) in combinations(range(n), 2):
                seen = {p[:i] + p[i + 1:j] + p[j + 1:] for p in S}
                for fix in product(range(q), repeat=n - 2):
                    if fix not in seen:
                        p = list(fix)
                        p.insert(i, rng.randrange(q))
                        p.insert(j, rng.randrange(q))
                        S.add(tuple(p))
            r = measure(S, q, with_sections=False)
            viol += r['satz_t']['verletzt']
            idfail += not (r['bilanz_schritt4']['gleich'] and r['L0_1_ok'] and r['L0_4_ok'])
            rr = r['satz_t']['beste']['verhaeltnis']
            minratio = rr if minratio is None else min(minratio, rr)
        ok &= viol == 0 and idfail == 0
        say(f"Zufall q={q}: {trials} lochfreie Mengen (Seed 20261208), Satz-T-Verletzungen (alle Zerlegungen) {viol}, "
            f"Identitaetsfehler {idfail}, kleinstes Verhaeltnis rechts/links {minratio:.4f}")
    # (c) Array-Pruefung mit Negativkontrolle
    arrdir = os.environ.get('CA_TOOLS', '')
    for fname, q, drop in (('CA_33_3_6_3.txt', 3, 0), ('CA_340_4_6_4.txt', 4, None), ('CA_4250_5_7_5.txt', 5, None)):
        path = os.path.join(arrdir, 'table', 'arrays', fname)
        n = q + 2
        rows = read_array(path, n, q, drop)
        m0 = ca_missing(rows, q, q, n)
        m1 = ca_missing(rows[:-1], q, q, n)
        ess = essential_rows(rows, q, q, n)
        e0 = min(ess) if ess else None
        m2 = ca_missing(rows[:e0] + rows[e0 + 1:], q, q, n) if ess else None
        cond = m0 == 0 and (m1 > 0 or (m2 is not None and m2 > 0)) and (m2 is None or m2 > 0)
        ok &= cond
        say(f"Array {fname}{' ohne Spalte %d' % drop if drop is not None else ''}: fehlende {q}-Tupel {m0}; "
            f"letzte Zeile gestrichen -> fehlend {m1}; wesentliche Zeilen {len(ess)}/{len(rows)}; "
            f"erste wesentliche Zeile {e0} gestrichen -> fehlend {m2} -> {'OK' if cond else 'FEHLER'}")
    # (d) Negativkontrolle Satz-T-Pruefer: lochhaltige Menge wird abgewiesen
    q = 3
    K2 = {p for p in product(range(q), repeat=q + 2) if sum(p) % q == 0}
    K2.discard(next(iter(sorted(K2))))
    try:
        measure(K2, q, with_sections=False)
        hole = False
    except AssertionError:
        hole = True
    # Eine Zeile aus K2 zu streichen laesst noch alle 2-Flaechen getroffen (m_F = q >= 2); daher Loch erzwingen:
    S = {p for p in product(range(q), repeat=q + 2) if sum(p) % q == 0}
    p0 = (0,) * (q + 2)
    S = {p for p in S if p[2:] != p0[2:]}      # 2-Flaeche (0,1) bei Festwert 0...0 leer
    try:
        measure(S, q, with_sections=False)
        hole2 = False
    except AssertionError:
        hole2 = True
    ok &= hole2
    say(f"Negativkontrolle lochhaltig: K2 minus 1 Punkt abgewiesen={hole} (erwartet False, m_F = q), "
        f"K2 ohne eine ganze 2-Flaeche abgewiesen={hole2} (erwartet True)")
    say('GATE0', 'PASSED' if ok else 'FAILED')
    with open(os.path.join(outdir, 'gate0.txt'), 'w') as fh:
        fh.write('\n'.join(log) + '\n')
    return 0 if ok else 1


# ---------------------------------------------------------------- Ausgabe
def write_csv(res, path):
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['bereich', 'schluessel', 'wert', 'schnitte', 'sum_k', 'anteil_k', 'anteil_kosten'])
        for key in ('N', 'S', 'mehrfache_zeilen', 'B', 'd', 'd_durch_q_hoch_q_minus_2', 'L', 'A', 'A_minus_B', 'n0',
                    'sum_W_t_minus_1', 'sum_ab_nichtsingleton', 'flaechen_gesamt', 'L0_1_ok', 'L0_4_ok'):
            w.writerow(['kennzahl', key, res[key], '', '', '', ''])
        for key, v in res['bilanz_schritt4'].items():
            w.writerow(['bilanz_schritt1_4', key, v, '', '', '', ''])
        for key, v in res['spielraum_leer'].items():
            w.writerow(['spielraum_satz_t_leer', key, v, '', '', '', ''])
        for t, c in res['t_hist'].items():
            w.writerow(['t_hist', t, c, '', '', '', ''])
        for t, c in res['t_hist_ausserhalb_S'].items():
            w.writerow(['t_hist_ausserhalb_S', t, c, '', '', '', ''])
        for t, c in res['flaechentypen'].items():
            w.writerow(['flaechentyp', t, c, '', '', '', ''])
        for t, c in res['m_hist'].items():
            w.writerow(['m_F_hist', t, c, '', '', '', ''])
        for t, c in res['ab_hist_nichtsingleton'].items():
            w.writerow(['aFbF_hist', t, c, '', '', '', ''])
        st = res['satz_t']
        w.writerow(['satz_t', 'links', st['links'], '', '', '', ''])
        for r in st['zerlegungen_m'] + st['zerlegungen_ab']:
            w.writerow(['satz_t_zerlegung', r['regel'], r['rechts'], f"Nd={r['Nd']}", f"U={r['U']}",
                        f"{r['verhaeltnis']:.6f}", ''])
        for key, v in res['schwer'].items():
            if isinstance(v, dict):
                for kk, vv in v.items():
                    w.writerow(['schwer_' + key, kk, vv, '', '', '', ''])
            else:
                w.writerow(['schwer', key, v, '', '', '', ''])
        sc = res.get('schnitte')
        if sc:
            for key in ('anzahl', 'sum_k', 'sum_kosten', 'rho_mittel_gewichtet', 'T_in_k0_schnitten', 'min_rho'):
                w.writerow(['schnitte', key, sc[key], '', '', '', ''])
            for key, v in sc['ueberschuss_anteile'].items():
                w.writerow(['schnitte_ueberschussanteil', key, f"{v:.6f}", '', '', '', ''])
            for k, c in sc['k_hist'].items():
                w.writerow(['schnitte_k_hist', k, c, '', '', '', ''])
            for name in ('rho', 'familien', 'profile', 'klassen'):
                for r in sc[name]:
                    w.writerow(['schnitte_' + name, r['schluessel'], '', r['schnitte'], r['sum_k'],
                                f"{r['anteil_k']:.6f}", f"{r['anteil_kosten']:.6f}"])
            for name in ('muster_H2', 'muster_reg'):
                r = sc[name]
                w.writerow(['schnitte_' + name, name, '', r['schnitte'], r['sum_k'], f"{r['anteil_k']:.6f}",
                            f"{r['anteil_kosten']:.6f}"])
            if 'katalog_abgleich' in sc:
                ka = sc['katalog_abgleich']
                w.writerow(['katalog_abgleich', f"rho<{ka['schwelle']}", f"im={ka['im_katalog']} nicht={ka['nicht_im_katalog']}",
                            '', '', '', ''])


def messe(path, q, name, outdir, drop=None):
    t0 = time.time()
    n = q + 2
    rows = read_array(path, n, q, drop)
    miss = ca_missing(rows, q, q, n)
    if miss:
        raise SystemExit(f"{path}: kein CA, {miss} fehlende Tupel")
    S = set(rows)
    res = measure(S, q)
    res['N'] = len(rows)
    res['mehrfache_zeilen'] = len(rows) - len(S)
    res['d_durch_q_hoch_q_minus_2'] = float(Fr(res['d'], q ** (q - 2)))
    res['quelle'] = dict(datei=os.path.basename(path), sha256=hashlib.sha256(open(path, 'rb').read()).hexdigest(),
                         spalte_gestrichen=drop, ca_pruefung_fehlend=miss)
    res['m3'] = dict(rho_q=fs(RHO_Q[q]), d_M6=m6_bound(q, RHO_Q[q]), d=res['d'])
    sc = res['schnitte']
    smp = sc.pop('_stichprobe')
    nchk, bad = crosscheck(q, smp)
    sc['kreuzpruefung_A3_katalog'] = dict(schnitte=nchk, abweichungen=bad)
    res['laufzeit_s'] = round(time.time() - t0, 1)
    with open(os.path.join(outdir, f'satz_t_{name}.json'), 'w') as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
    write_csv(res, os.path.join(outdir, f'satz_t_{name}.csv'))
    print(json.dumps({k: res[k] for k in ('N', 'S', 'd', 'A_minus_B', 'laufzeit_s')}), flush=True)
    return res


def main():
    cmd = sys.argv[1]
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
