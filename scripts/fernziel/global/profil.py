#!/usr/bin/env python3
"""Flaechenprofil einer Ueberdeckung T in L (Zeilendatei, q prim): u-Histogramm,
E, Pi, u_quer = Pi/E, sigma, Lemma-U-Schranke 2q/sigma.   Aufruf: profil.py q datei"""
import sys, itertools, collections
q, datei = int(sys.argv[1]), sys.argv[2]
T = [tuple(map(int, z.split())) for z in open(datei)]
n, b = q + 1, q ** (q - 1)
assert all(len(y) == n and sum(y) % q == 0 for y in T)
hist = collections.Counter()
je_typ = {}
for i, j in itertools.combinations(range(n), 2):
    z = collections.Counter(tuple(y[k] for k in range(n) if k not in (i, j)) for y in T)
    assert len(z) == b
    hist.update(z.values())
    je_typ[(i, j)] = dict(sorted(collections.Counter(z.values()).items()))
E = sum((u - 1) * a for u, a in hist.items())
Pi = sum(u * (u - 1) * a for u, a in hist.items())
s = len(T) - b
assert E == n * (n - 1) // 2 * s
print(f'q={q} |T|={len(T)} s={s} sigma={s * q * q / b:.3f} E={E} Pi={Pi} u_quer={Pi / E:.3f} 2q/sigma={2 * q * b / (s * q * q):.3f}')
print('u-Histogramm aller 2-Flaechen:', dict(sorted(hist.items())))
profile = collections.Counter(tuple(sorted(v.items())) for v in je_typ.values())
for p, a in profile.items():
    print(f'  {a} Flaechentypen mit Profil {dict(p)}')
