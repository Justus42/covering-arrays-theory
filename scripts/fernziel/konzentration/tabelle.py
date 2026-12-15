#!/usr/bin/env python3
"""Markdown-Tabelle aus den Rohausgaben von quot.py / ls_quot.py.

Rechnet aus P und C (Ebene F_q^c) je Paar {i,j} das Geradenprofil in Richtung
v_i - v_j und daraus m, sigma = q^{3-c} m, ubar = Sum u(u-1) / Sum (u-1) und
phi_h (gewichtet mit den Paaren, wie in der vollen Huelle: jede Gerade steht
fuer q^{n-1-c} Flaechen).  Aufruf: tabelle.py datei...
"""
import sys, ast, itertools
from quot import Koerper, normiere, vsub, geraden


def lies(datei):
    kopf = P = C = None
    status = ''
    for z in open(datei):
        if z.startswith('q='):
            kopf = z.split()
            status = [w for w in kopf if w.startswith('status=')][0][7:]
        elif z.startswith('P '):
            P = ast.literal_eval(z[2:])
        elif z.startswith('C '):
            C = ast.literal_eval(z[2:])
        elif z.startswith('|C|=') and 'untere_schranke_cpsat=' in z:
            status += ' / Schranke ' + z.split('untere_schranke_cpsat=')[1].split()[0]
    return kopf, status, P, C


def main():
    print('| Datei | `q` | `c` | `P` | `\\|D(P)\\|` | Status / CP-SAT-Schranke `\\|C\\|` | `m` | `σ` | `ū` | `2q/σ` | `φ_2` | `φ_{⌈q/3⌉}` |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for datei in sys.argv[1:]:
        kopf, status, P, C = lies(datei)
        q = int(kopf[0][2:]); c = int(kopf[1][2:]); art = kopf[2][2:]
        K = Koerper(q)
        Cs = set(map(tuple, C))
        R = {}
        for i, j in itertools.combinations(range(len(P)), 2):
            R.setdefault(normiere(K, vsub(K, P[j], P[i])), []).append((i, j))
        prof = []  # (Gewicht, [u...])
        for d, paare in R.items():
            us = [sum(p in Cs for p in g) for g in geraden(K, c, d)]
            assert min(us) >= 1
            prof.append((len(paare), us))
        m = len(C) - q ** (c - 1)
        E = sum(w * sum(u - 1 for u in us) for w, us in prof)
        Pi = sum(w * sum(u * (u - 1) for u in us) for w, us in prof)
        sigma = m * q ** (3 - c) if c <= 3 else m / q ** (c - 3)

        def phi(h):
            return sum(w * sum(u - 1 for u in us if u > h) for w, us in prof) / E if E else 0
        h3 = -(-q // 3)
        name = datei.rsplit('/', 1)[-1]
        print(f'| `{name}` | {q} | {c} | {art} | {len(R)} | {status} | {m} | {sigma:.2f} | '
              f'{Pi / E:.2f} | {2 * q / sigma:.2f} | {phi(2):.2f} | {phi(h3):.2f} |')


if __name__ == '__main__':
    main()
