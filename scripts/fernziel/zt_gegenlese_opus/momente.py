"""Viertes zentrales Moment, R3_TQ_ZT_RANG8_CODEX.md §6 (eigener Code, unabhaengig von zt_rang8/check.py).

(a) Modell unabhaengiger Farben: alle q^s Faerbungen von s Punkten, exakt (Fraction).
(b) Momentkurve t -> (t, t^2, ..., t^7) ueber F_5, F_7, F_11 (Primkoerper), alle q^7
    Linearformen, Kollisionszahl Z(f) = #{i<j : f(c_i) = f(c_j)}; exakt gegen die Formel.
    Bei q = 11 sind je acht der elf Punkte affin unabhaengig (Vandermonde), vier Kanten
    beruehren bis zu acht Punkte: echter Test der Unabhaengigkeitsannahme.
(c) Groessenordnung: Formel / q^2 fuer s = q + 2 beschraenkt.
Braucht numpy.
"""
from fractions import Fraction as Fr
from itertools import product
from math import comb
import numpy as np


def formel(s, q):
    h = comb(s, 2)
    p = Fr(1, q)
    u = p * (1 - p)
    return (h * u * (1 - 3 * u) + 6 * comb(h, 2) * u ** 2
            + 36 * comb(s, 3) * (1 - 2 * p) * p ** 2 * (1 - p)
            + 72 * comb(s, 4) * p ** 3 * (1 - p))


def moment_aus_histogramm(hist, h, q):
    tot = sum(hist.values())
    m = Fr(h, q)
    return sum(Fr(c) * (z - m) ** 4 for z, c in hist.items()) / tot


print("(a) unabhaengige Farben, alle Faerbungen")
for q in (2, 3, 4, 5):
    for s in range(2, 8):
        if q ** s > 400000:
            continue
        hist = {}
        for col in product(range(q), repeat=s):
            cnt = [0] * q
            for c in col:
                cnt[c] += 1
            z = sum(c * (c - 1) // 2 for c in cnt)
            hist[z] = hist.get(z, 0) + 1
        got = moment_aus_histogramm(hist, comb(s, 2), q)
        assert got == formel(s, q), (q, s, got, formel(s, q))
    print(f"  q = {q}: Formel exakt fuer alle s <= 7 mit q^s <= 400000")


def momentkurve(q, d=7):
    pts = np.array([[pow(t, k, q) for k in range(1, d + 1)] for t in range(q)], dtype=np.int64)
    s = len(pts)
    hist = np.zeros(comb(s, 2) + 1, dtype=np.int64)
    # Formen f = (a_1..a_7); Werte f(c_t) = sum a_k t^k. Blockweise ueber (a_1, a_2).
    rest = np.array(list(product(range(q), repeat=d - 2)), dtype=np.int64)  # a_3..a_7
    base = (rest @ pts[:, 2:].T) % q                                       # (q^5, s)
    for a1 in range(q):
        for a2 in range(q):
            vals = (base + a1 * pts[:, 0] + a2 * pts[:, 1]) % q
            z = np.zeros(len(vals), dtype=np.int64)
            for v in range(q):
                c = (vals == v).sum(axis=1)
                z += c * (c - 1) // 2
            hist += np.bincount(z, minlength=len(hist))
    assert hist.sum() == q ** d
    return s, {z: int(c) for z, c in enumerate(hist) if c}


print("(b) Momentkurve in F_q^7, alle Formen")
for q in (5, 7, 11):
    s, hist = momentkurve(q)
    h = comb(s, 2)
    got = moment_aus_histogramm(hist, h, q)
    assert got == formel(s, q), (q, got, formel(s, q))
    # Mittelwert und Varianz ebenfalls wie im Modell
    tot = sum(hist.values())
    mean = Fr(sum(z * c for z, c in hist.items()), tot)
    var = Fr(sum(c * (z - mean) ** 2 for z, c in hist.items()), tot)
    assert mean == Fr(h, q) and var == h * Fr(1, q) * (1 - Fr(1, q))
    print(f"  q = {q}: s = {s} Punkte, {tot} Formen, E Z = {mean}, Var = {var}, "
          f"4. zentr. Moment = {got} = Formel")

print("(c) Formel / q^2 bei s = q + 2")
mx = Fr(0)
for q in [4, 5, 7, 8, 9, 11, 13, 101, 1009, 10007, 100003]:
    r = formel(q + 2, q) / q ** 2
    mx = max(mx, r)
    print(f"  q = {q:6d}: Formel/q^2 = {float(r):.6f}")
assert mx < 4 and abs(float(formel(10**6 + 2, 10**6)) / 10**12 - 0.75) < 1e-3
print("  beschraenkt (Grenzwert 3/4 aus 6 binom(h,2) u^2): O(q^2) bestaetigt")
print("Ende momente.py")
