#!/usr/bin/env python3
"""Gesamtlauf SDP3: 2-Punkt- und 3-Punkt-Schranke fuer die 2-Flaechen-Ueberdeckung in H(n, q),
n = t + 2. Zielzellen t = q (q = 3, 4, 5), Positivkontrolle q = 2 (t = 2..7), Trend q = 6, 7.

Je Zelle:
  2pt lin/sq, 3pt lin/sq/cube: numerischer Wert und exakt zertifizierte Schranke (Dual rational).
  3pt fixN: kleinstes N, fuer das die Relaxation mit |C| = N, |C|^2 = N^2, |C|^3 = N^3 zulaessig
            ist (numerisch); exakt zertifiziert durch Farkas-Zertifikate, die zusammen jedes
            N in [q^{n-2}, B-1] ausschliessen.
Ausgabe: Tabelle auf stdout, Rohdaten als JSON-Zeilen (Datei als 1. Argument, optional).
"""
import json
import math
import sys
import time
import warnings
from fractions import Fraction

warnings.filterwarnings('ignore')

import sdp3_solve as S

DUMP = {(3, 5), (4, 6), (5, 7), (6, 8)}

KNOWN = {  # (q, n): (Wert, Art)
    (2, 4): (5, 'exakt'), (2, 5): (10, 'exakt'), (2, 6): (21, 'exakt'), (2, 7): (42, 'exakt'),
    (2, 8): (85, 'exakt'), (2, 9): (170, 'exakt'),
    (3, 5): (33, 'exakt'),
    (4, 6): (294, 'Untergrenze Nr. 277'),
    (5, 7): (3459, 'Untergrenze Nr. 278'),
    (6, 8): (50191, 'Untergrenze Nr. 279'),
}


def ceil_num(x):
    return math.ceil(x - 1e-6)


CERTDIR = None


def fr(x):
    return '%d/%d' % (x.numerator, x.denominator)


def dump_cert(P, cert, kind, N, claim):
    """Rationales Zertifikat als JSON (fuer pruefe_zertifikat.py, loeserfrei).
    kind 'cube': behauptet CAN >= claim; kind 'farkas': behauptet, dass alle N' in claim=[a,b]
    unmoeglich sind (Zertifikat bei N = b)."""
    if CERTDIR is None:
        return None
    raw = cert['raw']
    rows = []
    for li, L in raw['lam']:
        f, lab = P.lin[li]
        rows.append({'w': fr(L), 'form': [[list(k) if k else [], v] for k, v in f.items()]})
    blocks = []
    for (lab, forms), G in zip(P.blocks, raw['SL']):
        blocks.append({'label': lab, 'G': [[fr(x) for x in row] for row in G]})
    d = {'q': P.q, 'n': P.n, 'level': P.level, 'kind': kind, 'N': N, 'claim': claim,
         'icsc': fr(raw['icsc']), 'mu': [fr(x) for x in raw['mu']], 'eqn': raw['eqn'],
         'rows': rows, 'blocks': blocks}
    import os
    os.makedirs(CERTDIR, exist_ok=True)
    path = os.path.join(CERTDIR, 'cert_q%d_n%d_%s_%s.json' % (P.q, P.n, kind, N if N else claim))
    with open(path, 'w') as fh:
        json.dump(d, fh)
    return os.path.basename(path)


def run_obj(P, obj):
    t0 = time.time()
    res = P.solve(obj)
    out = {'level': P.level, 'obj': obj, 'status': res['status']}
    if 'value' not in res:
        out['time'] = round(time.time() - t0, 2)
        return out
    p = {'lin': 1, 'sq': 2, 'cube': 3}[obj]
    root = res['value'] ** (1 / p)
    cert = P.certify(res, obj)
    B = S.bound_from_cert(P, cert, obj, ceil_num(root))
    out.update(num=root, num_ceil=ceil_num(root), cert=B, maxres=cert['maxres'], time=round(time.time() - t0, 2))
    if obj == 'cube' and P.level == '3pt' and (P.q, P.n) in DUMP:
        out['file'] = dump_cert(P, cert, 'cube', None, B)
    return out


def fixn(P, start, pre):
    """Feste-N-Variante, exakt: N gilt als ausgeschlossen, wenn das Farkas-Zertifikat bei N
    (rational geprueft) N ausschliesst. Suche des kleinsten nicht ausgeschlossenen N ab start,
    dann Abdeckung von [lo, B-1] durch die Zertifikate (jedes gilt fuer alle N' <= N, deren
    Polynom positiv bleibt) plus das Wuerfelzertifikat [lo, pre-1]."""
    t0 = time.time()
    lo = P.q ** (P.n - 2)
    qn = P.q ** P.n
    cache = {}

    def cert_at(N):
        if N not in cache:
            res = P.solve('farkas', N)
            if 'value' not in res:
                cache[N] = (False, None, res['status'], None)
            else:
                cert = P.certify(res, 'farkas', N)
                ok, val = S.farkas_excludes(P, cert, N)
                cache[N] = (ok, cert, res['status'], res['value'])
        return cache[N]

    # kleinstes nicht ausgeschlossenes N >= start (exponentiell, dann binaer)
    a = start - 1               # a: letzter ausgeschlossener Kandidat (bzw. start-1)
    if not cert_at(start)[0]:
        Nf = start
    else:
        a, step = start, 1
        b = a + step
        while cert_at(b)[0]:
            a, step = b, step * 2
            b = a + step
        while b - a > 1:
            mid = (a + b) // 2
            if cert_at(mid)[0]:
                a = mid
            else:
                b = mid
        Nf = b
    # Abdeckung
    excluded = set(range(lo, pre))
    certs = []
    Ntry = Nf - 1
    while Ntry >= pre:
        ok, cert, st, tv = cert_at(Ntry)
        if not ok:
            certs.append({'N': Ntry, 'covers': None, 'status': st})
            break
        pen = P.penalty(cert, Ntry)
        Nc = Ntry
        while Nc >= lo:
            val = (cert['D'] + cert['mu1'] * Nc + cert['mu2'] * Nc * Nc + cert['mu3'] * Nc ** 3
                   + cert['coef_y1'] * Fraction(Nc, qn) - pen)
            if val <= 0:
                break
            excluded.add(Nc)
            Nc -= 1
        certs.append({'N': Ntry, 'covers': [Nc + 1, Ntry], 'maxres': cert['maxres'], 'status': st, 't': tv})
        if (P.q, P.n) in DUMP:
            certs[-1]['file'] = dump_cert(P, cert, 'farkas', Ntry, [Nc + 1, Ntry])
        Ntry = Nc
        while Ntry in excluded:
            Ntry -= 1
    Bc = lo
    while Bc in excluded:
        Bc += 1
    return {'level': '3pt', 'obj': 'fixN', 'num_threshold': Nf, 'cert': Bc, 'certs': certs,
            'scan': sorted((N, v[0], v[2], v[3]) for N, v in cache.items()),
            'time': round(time.time() - t0, 2)}


def main():
    global CERTDIR
    jout = open(sys.argv[1], 'w') if len(sys.argv) > 1 else None
    CERTDIR = sys.argv[2] if len(sys.argv) > 2 else None
    cases = [(2, n) for n in range(4, 10)] + [(3, 5), (4, 6), (5, 7), (6, 8), (7, 9)]
    rows = []
    T0 = time.time()
    for q, n in cases:
        t_case = time.time()
        rec = {'q': q, 'n': n, 't': n - 2, 'known': KNOWN.get((q, n))}
        P2 = S.Problem(n, q, '2pt')
        P3 = S.Problem(n, q, '3pt')
        rec['size3'] = {'vars': P3.m, 'blocks': len(P3.blocks), 'maxblock': max(len(f) for _, f in P3.blocks),
                        'lin': len(P3.lin), 'build_s': round(P3.build_time, 2)}
        rec['runs'] = [run_obj(P2, 'lin'), run_obj(P2, 'sq')]
        for obj in ('lin', 'sq', 'cube'):
            rec['runs'].append(run_obj(P3, obj))
        cube = rec['runs'][-1]
        start = cube.get('num_ceil', q ** (n - 2))
        rec['runs'].append(fixn(P3, start, cube.get('cert', q ** (n - 2))))
        rec['runs'][-1]['pre_file'] = cube.get('file')
        rec['time_case'] = round(time.time() - t_case, 1)
        rows.append(rec)
        if jout:
            jout.write(json.dumps(rec, default=str) + '\n')
            jout.flush()
        print_case(rec)
        sys.stdout.flush()
    print('\n== Gegenprobe mit SCS (nur numerisch, Wuerfelziel)')
    for q, n in ((3, 5), (4, 6), (5, 7)):
        P3 = S.Problem(n, q, '3pt')
        t0 = time.time()
        res = P3.solve('cube', solver='SCS')
        v = res.get('value')
        print('   q=%d n=%d  SCS %s  Wert^(1/3) = %s  (%.1f s)' % (
            q, n, res['status'], ('%.4f' % v ** (1 / 3)) if v else '-', time.time() - t0))
        if jout:
            jout.write(json.dumps({'q': q, 'n': n, 'scs_cube': v, 'status': res['status']}) + '\n')
    print('\nGesamtzeit %.1f s' % (time.time() - T0))


def print_case(rec):
    q, n, t = rec['q'], rec['n'], rec['t']
    kn = rec['known']
    print('\n== CA(N; %d, %d, %d)  (q=%d, n=%d)  bekannt: %s' % (t, n, q, q, n, '%d (%s)' % kn if kn else '-'))
    s = rec['size3']
    print('   3pt-Groesse: %d Bahnvariablen, %d PSD-Bloecke (max %d), %d lineare Bedingungen, Aufbau %.1f s' % (
        s['vars'], s['blocks'], s['maxblock'], s['lin'], s['build_s']))
    for r in rec['runs']:
        if r['obj'] == 'fixN':
            print('   %-3s %-5s  kleinstes nicht ausgeschlossenes N: %d  -> zertifiziert N >= %d  (%d Zertifikate, %.1f s)' % (
                r['level'], r['obj'], r['num_threshold'], r['cert'], len(r['certs']), r['time']))
            for c in r['certs']:
                print('          Farkas-Zertifikat bei N=%d schliesst %s aus' % (
                    c['N'], ('alle N in [%d, %d]' % tuple(c['covers'])) if c['covers'] else 'NICHTS'))
        elif 'num' in r:
            print('   %-3s %-5s  numerisch %.4f -> %d   zertifiziert N >= %d   [%s, %.2f s]' % (
                r['level'], r['obj'], r['num'], r['num_ceil'], r['cert'], r['status'], r['time']))
        else:
            print('   %-3s %-5s  %s' % (r['level'], r['obj'], r['status']))


if __name__ == '__main__':
    main()
