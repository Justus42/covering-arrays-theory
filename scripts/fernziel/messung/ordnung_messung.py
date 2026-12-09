#!/usr/bin/env python3
"""ORDNUNG-MESSUNG: first steps of the order round (Delta = omega(q^{q-2})) measured on real arrays.

Usage:
  ordnung_messung.py messe <array> <q> <name> <outdir> [--drop-col c]
  ordnung_messung.py behrend <outdir>
  ordnung_messung.py gate0 <outdir>

Own code, standard library only. Nothing from ca-tools is executed; arrays are only read.
Measurements (docs/fernziel/AUFTRAG_ORDNUNG_MESSUNG.md):
  M1  star balance (Fable approach 1): joint distribution of (z_v(p), h_v(p)), sum z_v h_v, s*.
  M2  W/L/E triples (Fable approach 3): roles of (p, F, c) with m_F >= 3, s_eps, efficient excess share.
  M3  complement of heavy grids (Astra approach 1): W_F + D_F + sum_V (t-1)_+ >= q(q-1) - (q-a)(q-b),
      plus multiplicity of claiming cells.
  M4  Behrend control: A in Z_q maximal without 3-term AP, C = {(x, x+a, x+2a)}.
Reuses read_array, ca_missing, sec_feats from satz_t_messung.py (same directory, own code).
"""
import csv
import hashlib
import json
import os
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from satz_t_messung import read_array, ca_missing, sec_feats, fs  # noqa: E402

EPS = (Fr(1, 4), Fr(1, 2))


def fstr(x):
    if x is None:
        return ''
    if isinstance(x, Fr):
        return fs(x) if x.denominator != 1 else str(x.numerator)
    return str(x)


# ---------------------------------------------------------------- faces
def build_faces(S, q, n):
    """Return dict (i, j, fix) -> (m, a, b, Ai, Bj, pts) for all 2-faces; check hole-freeness."""
    B = q ** q
    faces = {}
    for (i, j) in combinations(range(n), 2):
        dct = defaultdict(list)
        for p in S:
            dct[p[:i] + p[i + 1:j] + p[j + 1:]].append(p)
        if len(dct) != q ** (n - 2):
            raise SystemExit('not hole-free: empty 2-face')
        for fix, pts in dct.items():
            Ai = frozenset(p[i] for p in pts)
            Bj = frozenset(p[j] for p in pts)
            faces[i, j, fix] = (len(pts), len(Ai), len(Bj), Ai, Bj, pts)
    assert B == q ** q
    return faces


def fix_of(p, i, j):
    return p[:i] + p[i + 1:j] + p[j + 1:]


def face_of(faces, p, u, v):
    i, j = (u, v) if u < v else (v, u)
    return faces[i, j, fix_of(p, i, j)]


def efficient(m, a, b, q, eps):
    """Non-singleton with a*b - m >= eps*q*(m-1). Singletons are never counted as efficient."""
    return m >= 2 and Fr(a * b - m) >= eps * q * (m - 1)


# ---------------------------------------------------------------- M1
def m1(S, faces, q, n, hpred):
    joint = Counter()
    szh = 0
    szh_h3 = 0
    sstar = 0
    sum_z = sum_h = 0
    for p in S:
        for v in range(n):
            z = h = 0
            for w in range(n):
                if w == v:
                    continue
                m, a, b, _, _, _ = face_of(faces, p, v, w)
                if m == 2:
                    z += 1
                if hpred(m, a, b):
                    h += 1
            joint[z, h] += 1
            szh += z * h
            if h >= 3:
                szh_h3 += z * h
            sstar = max(sstar, h)
            sum_z += z
            sum_h += h
    nZ = sum(1 for f in faces.values() if f[0] == 2)
    sum_mH = sum(f[0] for f in faces.values() if hpred(f[0], f[1], f[2]))
    nH = sum(1 for f in faces.values() if hpred(f[0], f[1], f[2]))
    # control identities: sum z = 2 * sum_{Z} m_F = 4 #Z ; sum h = 2 * sum_{H} m_F
    ok = (sum_z == 4 * nZ) and (sum_h == 2 * sum_mH)
    return dict(joint=joint, sum_zh=szh, sum_zh_h3=szh_h3,
                anteil_h3=(Fr(szh_h3, szh) if szh else None), s_stern=sstar,
                n_Z=nZ, n_H=nH, kontrolle_summen=ok)


# ---------------------------------------------------------------- M2
def m2(S, faces, q, n, eps):
    roles = Counter()
    roles_w = Counter()
    ntrip = 0
    for (i, j, fix), (m, a, b, Ai, Bj, pts) in faces.items():
        if m < 3:
            continue
        for p in pts:
            for c in range(n):
                if c in (i, j):
                    continue
                f1 = face_of(faces, p, i, c)
                f2 = face_of(faces, p, j, c)
                if efficient(f1[0], f1[1], f1[2], q, eps) or efficient(f2[0], f2[1], f2[2], q, eps):
                    r = 'E'
                elif f1[0] >= 2 or f2[0] >= 2:
                    r = 'L'
                else:
                    r = 'W'
                roles[r] += 1
                roles_w[r] += m - 1
                ntrip += 1
    # s_eps
    s_eps = 0
    e_hist = Counter()
    for p in S:
        for v in range(n):
            e = 0
            for w in range(n):
                if w == v:
                    continue
                m, a, b, _, _, _ = face_of(faces, p, v, w)
                if efficient(m, a, b, q, eps):
                    e += 1
            s_eps = max(s_eps, e)
            e_hist[e] += 1
    exc_all = sum(f[0] - 1 for f in faces.values())
    exc_eff = sum(f[0] - 1 for f in faces.values() if efficient(f[0], f[1], f[2], q, eps))
    n_eff = sum(1 for f in faces.values() if efficient(f[0], f[1], f[2], q, eps))
    n_eff_heavy = sum(1 for f in faces.values() if f[0] >= 3 and efficient(f[0], f[1], f[2], q, eps))
    sum_heavy_m = sum(f[0] for f in faces.values() if f[0] >= 3)
    ok = ntrip == (n - 2) * sum_heavy_m
    return dict(roles=roles, roles_w=roles_w, tripel=ntrip, s_eps=s_eps, e_hist=e_hist,
                ueberschuss=exc_all, ueberschuss_eff=exc_eff,
                anteil_eff=(Fr(exc_eff, exc_all) if exc_all else None),
                n_eff=n_eff, n_eff_schwer=n_eff_heavy, kontrolle_tripel=ok)


# ---------------------------------------------------------------- M3
def m3(S, faces, q, n):
    Sset = set(S)
    linecnt = [Counter() for _ in range(n)]
    for p in S:
        for l in range(n):
            linecnt[l][p[:l] + p[l + 1:]] += 1

    tcache = {}

    def t_of(p):
        t = tcache.get(p)
        if t is None:
            t = sum(1 for l in range(n) if linecnt[l][p[:l] + p[l + 1:]] > 0)
            tcache[p] = t
        return t

    n_f = 0
    viol = []
    slack_hist = Counter()
    min_slack = None
    sum_W = sum_D = sum_T = sum_rhs = 0
    claims = defaultdict(int)          # cell -> number of heavy faces claiming it (t >= 2)
    cells_all = set()
    sum_V = 0
    ident_bad = 0
    for (i, j, fix), (m, a, b, Ai, Bj, pts) in faces.items():
        if m < 3:
            continue
        n_f += 1
        notA = [x for x in range(q) if x not in Ai]
        notB = [y for y in range(q) if y not in Bj]
        V = []
        for x in notA:
            for y in notB:
                p = list(fix)
                p.insert(i, x)
                p.insert(j, y)
                V.append(tuple(p))
        sum_V += len(V)
        D = 0
        T = 0
        tsum = 0
        for p in V:
            assert p not in Sset
            for k in range(n):
                if k in (i, j):
                    continue
                c = linecnt[k][p[:k] + p[k + 1:]]
                if c > 1:
                    D += c - 1
            t = t_of(p)
            tsum += t
            if t >= 2:
                T += t - 1
                claims[p] += 1
            cells_all.add(p)
        # W_F: points in the q(q-1) parallel faces differing in exactly one fixed value, ij-pair outside V
        W = 0
        mpar = 0
        nfaces_par = 0
        for r in range(n - 2):
            for val in range(q):
                if val == fix[r]:
                    continue
                fix2 = fix[:r] + (val,) + fix[r + 1:]
                f2 = faces[i, j, fix2]
                nfaces_par += 1
                mpar += f2[0]
                for s in f2[5]:
                    if s[i] in Ai or s[j] in Bj:
                        W += 1
        assert nfaces_par == q * (q - 1)
        # identity check (independent path): sum of m over parallel faces = W + D + sum_V t(p)
        if mpar != W + D + tsum:
            ident_bad += 1
        rhs = q * (q - 1) - (q - a) * (q - b)
        lhs = W + D + T
        sl = lhs - rhs
        slack_hist[sl] += 1
        min_slack = sl if min_slack is None else min(min_slack, sl)
        if sl < 0 and len(viol) < 5:
            viol.append(dict(i=i, j=j, fix=fix, m=m, a=a, b=b, W=W, D=D, T=T, rhs=rhs))
        sum_W += W
        sum_D += D
        sum_T += T
        sum_rhs += rhs
    mult = Counter(claims.values())
    cells_once = sum(t_of(p) - 1 for p in claims)
    return dict(schwere_flaechen=n_f, verletzungen=sum(c for s, c in slack_hist.items() if s < 0),
                beispiele=viol, min_slack=min_slack, gleichheit=slack_hist.get(0, 0),
                sum_W=sum_W, sum_D=sum_D, sum_T_mehrfach=sum_T, sum_rhs=sum_rhs,
                sum_V_mehrfach=sum_V, zellen_V=len(cells_all), zellen_t2=len(claims),
                vielfachheit=mult, sum_t_minus_1_einmal=cells_once,
                verhaeltnis=(Fr(sum_rhs, cells_once) if cells_once else None), identitaet_abweichungen=ident_bad,
                slack_hist=slack_hist)


# ---------------------------------------------------------------- full measurement on one set S
def measure(S, q):
    n = q + 2
    B = q ** q
    J = comb(n, 2)
    d = len(S) - B
    faces = build_faces(S, q, n)
    thr = Fr(3 * q, 4)
    res = dict(q=q, n=n, B=B, J=J, S=len(S), d=d, Jd=J * d)
    res['M1_H'] = m1(S, faces, q, n, lambda m, a, b: min(a, b) >= thr)
    res['M1_Hs'] = m1(S, faces, q, n, lambda m, a, b: m >= 3)
    for e in EPS:
        res[f'M2_{fs(e)}'] = m2(S, faces, q, n, e)
    res['M3'] = m3(S, faces, q, n)
    return res


# ---------------------------------------------------------------- M4 Behrend
def ap3_free(A, q):
    As = set(A)
    for x in A:
        for dd in range(1, q):
            if (x + dd) % q in As and (x + 2 * dd) % q in As:
                return False
    return True


def max_ap3_free(q):
    for size in range(q, 0, -1):
        found = [A for A in combinations(range(q), size) if ap3_free(A, q)]
        if found:
            return size, found
    return 0, []


def behrend_check(q, A):
    C = {(x % q, (x + a) % q, (x + 2 * a) % q) for x in range(q) for a in A}
    m = len(A)
    planes_ok = True
    for c in range(3):
        free = [d_ for d_ in range(3) if d_ != c]
        for g in range(q):
            pts = [p for p in C if p[c] == g]
            if len(pts) != m:
                planes_ok = False
            if len({p[free[0]] for p in pts}) != len(pts) or len({p[free[1]] for p in pts}) != len(pts):
                planes_ok = False
    lochfrei = all(any(p[c] == g for p in C) for c in range(3) for g in range(q))
    f = sec_feats(q, C)
    rho_soll = 3 - Fr(3 * m, q)
    return dict(q=q, A=list(A), groesse=m, punkte=len(C), lochfrei=lochfrei, ebenen_partperm=planes_ok,
                k=f['k'], Z=f['Z'], T=f['T'], rho=f['rho'], rho_soll=rho_soll,
                rho_gleich=(f['rho'] == rho_soll), profil=f['profil'])


# ---------------------------------------------------------------- output
def rows_for(res):
    out = []
    add = lambda *r: out.append([fstr(x) for x in r])  # noqa: E731
    for k in ('q', 'n', 'B', 'J', 'S', 'd', 'Jd'):
        add('kennzahl', k, '', res[k])
    for key, lab in (('M1_H', 'H'), ('M1_Hs', "H'")):
        r = res[key]
        for (z, h), c in sorted(r['joint'].items()):
            add(f'M1_{lab}', 'verteilung_z_h', f'{z},{h}', c)
        for k in ('sum_zh', 'sum_zh_h3', 'anteil_h3', 's_stern', 'n_Z', 'n_H', 'kontrolle_summen'):
            add(f'M1_{lab}', k, '', r[k])
    for e in EPS:
        r = res[f'M2_{fs(e)}']
        lab = f'M2_eps={fs(e)}'
        for role in 'WLE':
            add(lab, 'rolle_anzahl', role, r['roles'][role])
            add(lab, 'rolle_gewichtet', role, r['roles_w'][role])
        for ev, c in sorted(r['e_hist'].items()):
            add(lab, 'verteilung_e_v', ev, c)
        for k in ('tripel', 's_eps', 'n_eff', 'n_eff_schwer', 'ueberschuss', 'ueberschuss_eff', 'anteil_eff',
                  'kontrolle_tripel'):
            add(lab, k, '', r[k])
    r = res['M3']
    for k in ('schwere_flaechen', 'verletzungen', 'min_slack', 'gleichheit', 'sum_W', 'sum_D', 'sum_T_mehrfach',
              'sum_rhs', 'sum_V_mehrfach', 'zellen_V', 'zellen_t2', 'sum_t_minus_1_einmal', 'verhaeltnis',
              'identitaet_abweichungen'):
        add('M3', k, '', r[k])
    for v, c in sorted(r['vielfachheit'].items()):
        add('M3', 'vielfachheit', v, c)
    for s, c in sorted(r['slack_hist'].items()):
        add('M3', 'spielraum_links_minus_rechts', s, c)
    for i, b in enumerate(r['beispiele']):
        add('M3', 'verletzung_beispiel', i, json.dumps(b, default=str))
    return out


def write_csv(rows, path):
    with open(path, 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['messgroesse', 'schluessel', 'index', 'wert'])
        w.writerows(rows)


def summary(res):
    s = dict(d=res['d'], Jd=res['Jd'])
    for key in ('M1_H', 'M1_Hs'):
        r = res[key]
        s[key] = dict(sum_zh=r['sum_zh'], anteil_h3=fstr(r['anteil_h3']), s_stern=r['s_stern'],
                      kontrolle=r['kontrolle_summen'])
    for e in EPS:
        r = res[f'M2_{fs(e)}']
        s[f'M2_{fs(e)}'] = dict(W=r['roles']['W'], L=r['roles']['L'], E=r['roles']['E'], s_eps=r['s_eps'],
                                anteil_eff=fstr(r['anteil_eff']), kontrolle=r['kontrolle_tripel'])
    r = res['M3']
    s['M3'] = dict(flaechen=r['schwere_flaechen'], verletzungen=r['verletzungen'], min_slack=r['min_slack'],
                   identitaet_abweichungen=r['identitaet_abweichungen'],
                   verhaeltnis=fstr(r['verhaeltnis']))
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
    write_csv(rows_for(res), os.path.join(outdir, f'ordnung_{name}.csv'))
    s = summary(res)
    s['quelle'] = res['quelle']
    s['laufzeit_s'] = round(time.time() - t0, 1)
    with open(os.path.join(outdir, f'ordnung_{name}.json'), 'w') as fh:
        json.dump(s, fh, indent=1, sort_keys=True)
    print(json.dumps(s), flush=True)
    return res


def behrend(outdir):
    out = []
    lines = []
    for q in (9, 11):
        size, found = max_ap3_free(q)
        allok = True
        first = None
        for A in found:
            r = behrend_check(q, A)
            ok = r['lochfrei'] and r['ebenen_partperm'] and r['T'] == 0 and r['rho_gleich']
            allok &= ok
            if first is None:
                first = r
        out.append(dict(q=q, max_groesse=size, anzahl_maximaler_mengen=len(found), alle_bestanden=allok,
                        erste=first))
        lines.append([q, size, len(found), ' '.join(map(str, first['A'])), first['punkte'], first['k'],
                      first['lochfrei'], first['ebenen_partperm'], first['T'], fstr(first['rho']),
                      fstr(first['rho_soll']), allok])
    with open(os.path.join(outdir, 'ordnung_behrend.csv'), 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['q', 'max_A', 'anzahl_max_mengen', 'A_erste', 'punkte', 'k', 'lochfrei', 'ebenen_partperm',
                    'T', 'rho', 'rho_soll_3_minus_3A_durch_q', 'alle_max_mengen_bestanden'])
        w.writerows([[fstr(x) for x in ln] for ln in lines])
    print(json.dumps(out, default=fstr), flush=True)
    return out


def k2_set(q):
    n = q + 2
    return sorted(p for p in product(range(q), repeat=n) if sum(p) % q == 0)


def k2_prediction(q):
    n = q + 2
    B = q ** q
    J = comb(n, 2)
    d = q ** (n - 1) - B
    nf = J * q ** (n - 2)
    pred = dict(d=d, sum_zh=0, s_stern=n - 1, joint={(0, n - 1): q ** (n - 1) * n}, n_Z=0, n_H=nf,
                W=0, L=0, E=nf * q * (n - 2), s_eps=n - 1, anteil_eff=Fr(1),
                m3_faces=nf, m3_viol=0, sum_W=nf * q * q * (q - 1), sum_D=0, sum_T=0,
                sum_rhs=nf * q * (q - 1), zellen=0)
    return pred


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
        for key in ('M1_H', 'M1_Hs'):
            r = res[key]
            chk(f'K2 q={q} {key}: sum z h = {r["sum_zh"]} (pred 0)', r['sum_zh'] == P['sum_zh'])
            chk(f'K2 q={q} {key}: s* = {r["s_stern"]} (pred {P["s_stern"]})', r['s_stern'] == P['s_stern'])
            chk(f'K2 q={q} {key}: joint = {dict(r["joint"])} (pred {P["joint"]})', dict(r['joint']) == P['joint'])
            chk(f'K2 q={q} {key}: #Z = {r["n_Z"]}, #H = {r["n_H"]} (pred 0, {P["n_H"]})',
                r['n_Z'] == 0 and r['n_H'] == P['n_H'])
        chk(f'K2 q={q}: d = {res["d"]} (pred {P["d"]})', res['d'] == P['d'])
        for e in EPS:
            r = res[f'M2_{fs(e)}']
            chk(f'K2 q={q} M2 eps={fs(e)}: W/L/E = {r["roles"]["W"]}/{r["roles"]["L"]}/{r["roles"]["E"]} '
                f'(pred 0/0/{P["E"]})', (r['roles']['W'], r['roles']['L'], r['roles']['E']) == (0, 0, P['E']))
            chk(f'K2 q={q} M2 eps={fs(e)}: s_eps = {r["s_eps"]} (pred {P["s_eps"]}), '
                f'Anteil eff = {fstr(r["anteil_eff"])} (pred 1)',
                r['s_eps'] == P['s_eps'] and r['anteil_eff'] == 1)
        r = res['M3']
        chk(f'K2 q={q} M3: Flaechen {r["schwere_flaechen"]}, Verletzungen {r["verletzungen"]}, '
            f'sum W {r["sum_W"]}, sum D {r["sum_D"]}, sum T {r["sum_T_mehrfach"]}, sum rechts {r["sum_rhs"]}, '
            f'Zellen in V {r["zellen_V"]} (pred {P["m3_faces"]}, 0, {P["sum_W"]}, 0, 0, {P["sum_rhs"]}, 0)',
            (r['schwere_flaechen'], r['verletzungen'], r['sum_W'], r['sum_D'], r['sum_T_mehrfach'], r['sum_rhs'],
             r['zellen_V']) == (P['m3_faces'], 0, P['sum_W'], 0, 0, P['sum_rhs'], 0))
    # M4 witness C_*: A = {0,1}, q = 8
    r = behrend_check(8, (0, 1))
    chk(f'M4 q=8 A={{0,1}}: lochfrei {r["lochfrei"]}, partperm {r["ebenen_partperm"]}, T = {r["T"]}, '
        f'rho = {fstr(r["rho"])} (pred 9/4)', r['lochfrei'] and r['ebenen_partperm'] and r['T'] == 0
        and r['rho'] == Fr(9, 4))
    # M4 negative control: a set with a 3-AP must give T > 0 (q = 9, A = {0,1,2})
    r = behrend_check(9, (0, 1, 2))
    chk(f'M4 Negativkontrolle q=9 A={{0,1,2}} (3-AP): T = {r["T"]} > 0', r['T'] > 0)
    # damaged arrays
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
            try:
                measure(sorted(set(rows[:-1])), q)
                lochfrei = True
            except SystemExit:
                lochfrei = False
            lines.append(f'     info: {fn} ohne letzte Zeile lochfrei (alle 2-Flaechen belegt): {lochfrei}')
    else:
        chk('CA_TOOLS not set: damaged-array control not run', False)
    lines.append('GATE0 PASSED' if ok_all else 'GATE0 FAILED')
    txt = '\n'.join(lines) + '\n'
    with open(os.path.join(outdir, 'ordnung_gate0.txt'), 'w') as fh:
        fh.write(txt)
    print(txt, end='')
    return 0 if ok_all else 1


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'gate0':
        return gate0(sys.argv[2])
    if cmd == 'behrend':
        behrend(sys.argv[2])
        return 0
    if cmd == 'messe':
        drop = None
        if '--drop-col' in sys.argv:
            drop = int(sys.argv[sys.argv.index('--drop-col') + 1])
        messe(sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5], drop)
        return 0
    raise SystemExit(__doc__)


if __name__ == '__main__':
    sys.exit(main())
