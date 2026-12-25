#!/usr/bin/env python3
"""Kern fuer docs/fernziel/LEMMA_Z_LV_OPUS.md: dichte Mengen S in [q]^(q+2), exakte Kennzahlen.

S ist ein uint8-Feld der Form (q,)*n, n = q+2, mit Eintraegen 0/1.
  - geradeneinfach: jede Koordinatengerade enthaelt hoechstens einen Punkt von S;
  - blockierend: jede Koordinaten-2-Flaeche enthaelt mindestens einen Punkt von S;
  - g(x) = Zahl der Geraden durch x, die einen Punkt von S enthalten (fuer x nicht in S ist das cov(x));
  - L(S) = Summe_{x nicht in S} (g-1)(g-2)/2  (H0 zaehlt mit 1), Lambda3 = #{g >= 3};
  - Flaechen: m_F = |S cap F|; Verlustidentitaet 2 P2 = Summe m_F (m_F - 1) = (q-1) B + (q^2+q-1) d + L
    und Flaechenform L = Summe (m_F - 1)^2 - (q-1) B - (q^2-q-4) d / 2 werden exakt (ganzzahlig) geprueft.
Nur ganze Zahlen; Gleitkomma nur in der Anzeige.
"""
from itertools import combinations
from math import comb

import numpy as np


def params(q):
    n = q + 2
    return n, q ** q, q ** (q - 2), comb(n, 2)


def h(k):
    return (k - 1) * (k - 2) // 2


def gfield(q):
    """Additions- und Multiplikationstafel von F_q fuer q in {2,3,4,5,7,8,9,...} (Primzahl oder 4)."""
    if q == 4:
        add = np.array([[a ^ b for b in range(4)] for a in range(4)], dtype=np.int64)
        # F_4 = F_2[a]/(a^2+a+1): 0,1,a,a+1 als 0,1,2,3
        def mul1(a, b):
            r = 0
            for i in range(2):
                if (b >> i) & 1:
                    r ^= a << i
            if r & 4:
                r ^= 0b111
            return r
        mul = np.array([[mul1(a, b) for b in range(4)] for a in range(4)], dtype=np.int64)
        return add, mul
    for p in range(2, q):
        if q % p == 0:
            raise ValueError("nur Primzahlen und 4")
    a = np.arange(q)
    return (a[:, None] + a[None, :]) % q, (a[:, None] * a[None, :]) % q


def axis_array(q, n, i, values):
    """Feld der Form (q,)*n, das an der Stelle x den Wert values[x_i] hat (broadcastbar)."""
    shape = [1] * n
    shape[i] = q
    return np.asarray(values).reshape(shape)


def linear_form(q, n, coeffs, add, mul):
    """Dichtes Feld y(x) = Summe_i coeffs[i] * x_i ueber F_q (Werte 0..q-1)."""
    y = np.zeros((q,) * n, dtype=np.uint8)
    for i in range(n):
        contrib = axis_array(q, n, i, mul[np.arange(q), coeffs[i]].astype(np.uint8))
        y = add[y, contrib].astype(np.uint8) if q == 4 else ((y + contrib) % q).astype(np.uint8)
    return y


def analyse(S, q, faces=True):
    """Exakte Kennzahlen. Gibt dict zurueck; wirft AssertionError bei Verletzung der Identitaeten."""
    n, B, Q, J = params(q)
    S = S.astype(np.uint8)
    size = int(S.sum(dtype=np.int64))
    d = size - B
    g = np.zeros(S.shape, dtype=np.uint8)
    ge = True
    for i in range(n):
        ls = S.sum(axis=i, keepdims=True, dtype=np.uint8)
        if ls.max() > 1:
            ge = False
        g += ls
    out = {"q": q, "size": size, "d": d, "c": d / Q, "geradeneinfach": ge}
    if not ge:
        return out
    cnt = np.bincount(g[S == 0].ravel(), minlength=n + 1).astype(np.int64)
    L = sum(int(cnt[k]) * h(k) for k in range(n + 1))
    out.update(L=L, H0=int(cnt[0]), Lam3=int(cnt[3:].sum()), gdist=[int(x) for x in cnt])
    if faces:
        blocking = True
        s_mm1 = s_m1sq = 0
        maxm = 0
        heavy = 0
        for i, j in combinations(range(n), 2):
            m = S.sum(axis=(i, j), dtype=np.int16).astype(np.int64)
            if m.min() < 1:
                blocking = False
            s_mm1 += int((m * (m - 1)).sum())
            s_m1sq += int(((m - 1) ** 2).sum())
            maxm = max(maxm, int(m.max()))
            heavy += int((2 * m > q + 1).sum())
        out.update(blocking=blocking, max_m=maxm, heavy_faces=heavy, twoP2=s_mm1)
        if blocking:
            assert s_mm1 == (q - 1) * B + (q * q + q - 1) * d + L, "Verlustidentitaet verletzt"
            assert 2 * s_m1sq == 2 * L + 2 * (q - 1) * B + (q * q - q - 4) * d, "Flaechenform verletzt"
    if d > 0:
        out["L_over_B"] = L / B
        out["kappa"] = L / (q * q * d)
    return out


def fmt(r):
    keys = ["q", "size", "d", "c", "geradeneinfach", "blocking", "L", "H0", "Lam3", "max_m", "heavy_faces",
            "L_over_B", "kappa"]
    parts = []
    for k in keys:
        if k in r:
            v = r[k]
            parts.append(f"{k}={v:.4f}" if isinstance(v, float) else f"{k}={v}")
    return " ".join(parts)


def from_rows(rows, q):
    n = q + 2
    S = np.zeros((q,) * n, dtype=np.uint8)
    for r in rows:
        S[tuple(r)] = 1
    return S
