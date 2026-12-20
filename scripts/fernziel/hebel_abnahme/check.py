#!/usr/bin/env python3
"""Pruefer zur Abnahme der Hebelsuche (Nachtrag 116): die entkoppelte Frage (B-T) hat die Antwort Ja.

Konstruktion (q Primzahl, k >= 1 Steuerkoordinaten): L = {x in F_q^(q+1): Summe 0}, b = q^(q-1).
Fuer jedes c in F_q^k waehle einen injektiven Vektor a_c in F_q^(q+1-k); die Ebenen span(1, a_c)
seien paarweise verschieden. T = {x in L : mit c = (x_1..x_k), y = Rest: a_c . y = 0}.

Behauptung: |T| = b, jede nichttriviale Charaktersumme <= b/q^k,
mittlere Kollisionszahl = J_k (1/q) + ... exakt  cbar = (k(q+1-k) + C(k,2)) / q.
Geprueft bei q = 7, k = 1 und 2, vollstaendig ueber alle Charaktere (FFT) und alle Geraden.
"""
import itertools
import random
from fractions import Fraction as F
from math import comb

import numpy as np


def classes(q, m, need, rng):
    """need injektive Vektoren der Laenge m, paarweise verschieden modulo a -> alpha + beta a."""
    out, seen = [], set()
    while len(out) < need:
        a = rng.sample(range(q), m)
        inv = pow(a[1] - a[0], -1, q)
        key = tuple((v - a[0]) * inv % q for v in a)
        if key not in seen:
            seen.add(key)
            out.append(a)
    return out


def run(q, k, rng):
    n, b = q + 1, q ** (q - 1)
    m = n - k
    A = np.array(classes(q, m, q**k, rng))
    # Punkte von L ueber die ersten q Koordinaten
    X = np.indices((q,) * q).reshape(q, -1)
    last = (-X.sum(axis=0)) % q
    full = np.vstack([X, last])
    idx = np.zeros(full.shape[1], dtype=np.int64)
    for i in range(k):
        idx = idx * q + full[i]
    f = ((A[idx].T * full[k:]).sum(axis=0) % q == 0).astype(np.int64)
    size = int(f.sum())
    assert size == b
    # alle Charaktere von L: Frequenzen a mit a_(q+1) = 0
    G = np.abs(np.fft.fftn(f.reshape((q,) * q)))
    G2 = G**2
    G[(0,) * q] = 0
    sup = G.max()
    assert sup <= b / q**k + 1e-5
    # Geraden direkt: Varianz je Richtung
    cube = f.reshape((q,) * q)
    total, bad = 0, 0
    for i, j in itertools.combinations(range(n), 2):
        if j == n - 1:                        # x_i laeuft, letzte Koordinate gleicht aus
            mm = cube.sum(axis=i)
        else:                                 # Scherung: x_i + t, x_j - t
            mv = np.moveaxis(cube, (i, j), (0, 1))
            mm = sum(np.roll(mv[t], t, axis=0) for t in range(q))   # fester Wert x_i + x_j
        assert int(mm.sum()) == b
        v = int(((mm - 1) ** 2).sum())
        total += v
        bad += v > 0
        # nur Richtungen mit einer Steuerkoordinate sind defekt
        assert (v > 0) == (i < k)
        assert v in (0, b - b // q)
    cbar = F(b * total, size * (q * b - size))
    assert bad == k * m + comb(k, 2)
    assert cbar == F(bad, q)
    # Gegenprobe spektral
    a = np.vstack([X, np.zeros_like(last)])
    c = sum((a[i] == a[j]).astype(np.int64) for i, j in itertools.combinations(range(n), 2))
    g = G2.reshape(-1).copy()
    g[0] = 0
    assert abs((c * g).sum() / g.sum() - float(cbar)) < 1e-6
    print(f"q={q} k={k}: |T|=b={b}, max Bias={sup:.3f} = {sup / size * q**k:.4f}*|T|/q^{k}, "
          f"cbar={cbar} = {float(cbar):.4f}, defekte Richtungen {bad} von {comb(n, 2)}")


rng = random.Random(20261220)
for k in (1, 2):
    run(7, k, rng)
print("ALLES OK")
