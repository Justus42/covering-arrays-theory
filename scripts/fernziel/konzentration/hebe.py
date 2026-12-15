#!/usr/bin/env python3
"""Unabhaengige Nachzaehlung in der vollen linearen Huelle (oberste Stufe n = q+1).

Liest eine Rohausgabe von quot.py (Zeilen 'P [...]' und 'C [...]'), bildet
T = {y in F_q^n : sum y = 0, sum_i y_i v_i in C} durch Aufzaehlung aller y
(benutzt nichts aus quot.py ausser den Daten) und zaehlt direkt an den
Definitionen:
  - jede 2-Flaeche (Typ ij, Werte ausserhalb ij) getroffen,
  - s = |T| - q^{n-2},  sigma = s q^2 / q^{n-2},
  - Flaechenueberschuss je Typ (muss s sein) und phi_h fuer h = 1..q-1,
  - Satz K' (a) mit jedem h, Lemma U und Satz S als Zusicherungen.
Aufruf: hebe.py datei
"""
import sys, ast, itertools
sys.path.insert(0, __file__.rsplit('/', 3)[0] + '/fernziel/packung')
from koerper import Koerper


def lies(datei):
    q = P = C = None
    for z in open(datei):
        if z.startswith('q='):
            q = int(z.split()[0][2:])
        elif z.startswith('P '):
            P = ast.literal_eval(z[2:])
        elif z.startswith('C '):
            C = ast.literal_eval(z[2:])
    return q, P, C


def main():
    q, P, C = lies(sys.argv[1])
    K = Koerper(q)
    n = q + 1
    c = len(P[0])
    Cs = set(map(tuple, C))
    T = []
    for kopf in itertools.product(range(q), repeat=n - 1):
        summe = 0
        for v in kopf:
            summe = K.add[summe][v]
        y = kopf + (K.neg[summe],)
        bild = [0] * c
        for yi, vi in zip(y, P):
            for k in range(c):
                bild[k] = K.add[bild[k]][K.mul[yi][vi[k]]]
        if tuple(bild) in Cs:
            T.append(y)
    b = q ** (n - 2)
    s = len(T) - b
    # je Typ getrennt zaehlen (Speicher): Histogramm der u-Werte je Typ
    typen = n * (n - 1) // 2
    hist = {}
    unbedeckt = 0
    for i, j in itertools.combinations(range(n), 2):
        bel = {}
        for y in T:
            key = tuple(y[k] for k in range(n) if k not in (i, j))
            bel[key] = bel.get(key, 0) + 1
        unbedeckt += b - len(bel)
        assert sum(u - 1 for u in bel.values()) == s, 'Ueberschuss je Typ != s'
        for u in bel.values():
            hist[u] = hist.get(u, 0) + 1
    print(f'q={q} n={n} c={c} |T|={len(T)} b={b} s={s} sigma={s * q * q / b:.4f} unbedeckt={unbedeckt}')
    gesamt = typen * s
    for h in range(1, q):
        schwer = sum((u - 1) * k for u, k in hist.items() if u > h)
        phi = schwer / gesamt
        # Satz K' (a): s >= (q-1) b / (1 + (h + q phi) q (q-1) / 2)
        schranke = (q - 1) * b / (1 + (h + q * phi) * q * (q - 1) / 2)
        assert s >= schranke - 1e-9
        print(f'phi_{h}={phi:.4f}  K-Schranke(h={h})={schranke:.2f}')
    Pi = sum(u * (u - 1) * k for u, k in hist.items())
    ubar = Pi / gesamt
    # Lemma U: ubar >= 2q/sigma - 2/(q(q-1));  Satz S: u_max - 1 <= s/g, g = q^{n-1-c}
    sigma = s * q * q / b
    assert ubar >= 2 * q / sigma - 2 / (q * (q - 1)) - 1e-9
    g = q ** (n - 1 - c)
    assert max(hist) - 1 <= s / g
    print(f'Pi={Pi} E={gesamt} ubar={ubar:.4f} 2q/sigma-2/(q(q-1))={2 * q / sigma - 2 / (q * (q - 1)):.4f} '
          f'u_max={max(hist)} s/g={s / g:.1f}')
    print('u-Histogramm', dict(sorted(hist.items())))


if __name__ == '__main__':
    main()
