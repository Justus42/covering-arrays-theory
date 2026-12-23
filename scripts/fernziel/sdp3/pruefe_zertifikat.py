#!/usr/bin/env python3
"""Loeserfreie, exakte Pruefung der abgelegten Zertifikate (rationale Arithmetik).

Nutzt nur sdp3_core (Problemdaten), nicht sdp3_solve. Je Zertifikat:
  1. Jede benutzte lineare Zeile ist eine der gueltigen Bedingungen (Sherali-Adams,
     Flaechenbedingungen) und hat Gewicht >= 0.
  2. Jeder PSD-Block wird neu erzeugt; das Gewicht W = c * G G^T ist nach Bau PSD (c > 0).
  3. Identitaet: c^T y = r^T y + sum w_i f_i(y) + sum <W_j, F_j(y)> + sum mu_e E_e(y) mit
     r exakt berechnet; daraus fuer jedes echte Array mit N <= Nmax Zeilen
        c^T y >= D + mu.e(N) + r_1 N/q^n - pen(Nmax),
     pen(Nmax) = sum_{r_T < 0} |r_T| min(C(Nmax,|T|)/|Bahn T|, Nmax/q^n).
  4. cube:   N^3 < D + r_1 N/q^n - pen(B-1) fuer alle N in [q^{n-2}, B-1]  =>  CAN >= B.
     farkas: 0 < D + mu.e(N) + r_1 N/q^n - pen(b) fuer alle N in [a, b]   =>  [a, b] unmoeglich.
  (N < q^{n-2} ist unmoeglich, da die Projektion auf n-2 Spalten surjektiv sein muss.)
Aufruf: python3 pruefe_zertifikat.py <Verzeichnis>
"""
import glob
import json
import os
import sys
from fractions import Fraction
from math import comb

from sdp3_core import (all_keys, face_linear, family_blocks, objectives, orbit_sizes,
                       sa_constraints)


def F(s):
    a, b = s.split('/')
    return Fraction(int(a), int(b))


def key(k):
    if not k:
        return ()
    if k[0] == '3':
        return ('3', tuple(k[1]), k[2])
    return tuple(k)


def sig(f):
    return tuple(sorted((repr(k), v) for k, v in f.items() if v != 0))


def check(path, cache):
    d = json.load(open(path))
    q, n = d['q'], d['n']
    assert d['level'] == '3pt'
    if (q, n) not in cache:
        keys = all_keys(n, q)
        valid = set(sig(f) for f, _ in sa_constraints(n, q, keys) + face_linear(n, q))
        blocks = []
        for fam in ('M', 'M1', 'M2', 'MF'):
            blocks += family_blocks(n, q, fam)
        cache[(q, n)] = (keys, valid, blocks, objectives(n, q), orbit_sizes(n, q))
    keys, valid, blocks, objs, osize = cache[(q, n)]
    qn = q ** n
    lo = q ** (n - 2)
    resid = {k: Fraction(0) for k in keys}
    if d['kind'] == 'cube':
        for k, v in objs['cube'].items():
            resid[k] += v
    D = Fraction(0)
    # 1. lineare Zeilen
    for r in d['rows']:
        w = F(r['w'])
        assert w >= 0, 'negatives Gewicht'
        f = {key(k): v for k, v in r['form']}
        assert sig(f) in valid, 'unbekannte Zeile'
        for k, v in f.items():
            if k == ():
                D -= w * v
            else:
                resid[k] -= w * v
    # 2. PSD-Bloecke
    icsc = F(d['icsc'])
    assert icsc > 0
    assert len(d['blocks']) == len(blocks)
    for b, (lab, forms) in zip(d['blocks'], blocks):
        assert b['label'] == lab, (b['label'], lab)
        G = [[F(x) for x in row] for row in b['G']]
        s = len(forms)
        assert len(G) == s
        W = [[icsc * sum(G[a][t] * G[c][t] for t in range(s)) for c in range(s)] for a in range(s)]
        for a in range(s):
            for c in range(s):
                if W[a][c] == 0:
                    continue
                for k, v in forms[a][c].items():
                    if k == ():
                        D -= W[a][c] * v
                    else:
                        resid[k] -= W[a][c] * v
    # 3. Gleichungen
    mu = [F(x) for x in d['mu']]
    for m_, nm in zip(mu, d['eqn']):
        for k, v in objs[nm].items():
            resid[k] -= m_ * v
    r1 = resid[('1',)]

    def pen(Nmax):
        p = Fraction(0)
        for k, r in resid.items():
            if k != ('1',) and r < 0:
                t = int(k[0])
                p += -r * min(Fraction(comb(Nmax, t), osize[k]), Fraction(Nmax, qn))
        return p

    def e(N):
        vals = {'lin': N, 'sq': N * N, 'cube': N ** 3}
        return sum(m_ * vals[nm] for m_, nm in zip(mu, d['eqn']))

    if d['kind'] == 'cube':
        B = d['claim']
        P = pen(B - 1)
        ok = all(Fraction(N) ** 3 < D + r1 * Fraction(N, qn) - P for N in range(lo, B))
        return (q, n, 'cube', [lo, B - 1], ok)
    a, b = d['claim']
    P = pen(b)
    ok = all(D + e(N) + r1 * Fraction(N, qn) - P > 0 for N in range(a, b + 1))
    return (q, n, 'farkas', [a, b], ok)


if __name__ == '__main__':
    files = sorted(glob.glob(os.path.join(sys.argv[1], 'cert_*.json')))
    cache = {}
    res = {}
    allok = True
    for fpath in files:
        q, n, kind, iv, ok = check(fpath, cache)
        print('  %-40s %-6s schliesst N in [%d, %d] aus: %s' % (os.path.basename(fpath), kind, iv[0], iv[1],
                                                                 'OK' if ok else 'FEHLER'))
        allok &= ok
        if ok:
            res.setdefault((q, n), set()).update(range(iv[0], iv[1] + 1))
    for (q, n), ex in sorted(res.items()):
        B = q ** (n - 2)
        while B in ex:
            B += 1
        print('  => CA(N; %d, %d, %d): exakt zertifiziert N >= %d' % (n - 2, n, q, B))
    print('pruefe_zertifikat:', 'OK' if allok and files else 'FEHLER')
    sys.exit(0 if allok and files else 1)
