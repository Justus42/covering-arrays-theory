"""Lemma Z, Moonshot 2 (Fable). Exakte Kontrollen an vorhandenen Arrays.

(F)  Flaechenbilanz je Flaeche (geradeneinfach):
     sum_{w in F ohne S} (t_w - 2) = q(2 m_F - q - 1) + sum_l (k_l - m_F + 1)
(G)  G = sum_{w nicht in S} C(t_w - 1, 2) + C(q,2) d - C(q+1,2) d^2 / B,  C(-1,2) = 1
(K)  Kernform: B * Z = sum_I sum_{x,y} a(x) a(y) ([x=y] B - (-1)^i (q-1)^(q-i)) - J d^2,
     i = Abstand der Restwoerter; Vergleich mit der direkten Projektion.
Nur ganze Zahlen. Keine Suche.
"""
import sys
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
F = ROOT / "scripts" / "fernziel"
INPUTS = [
    (3, F / "kriterium_b_naben/modelle/CA_33_3_5_3_s1.txt"),
    (3, F / "streifen_reparatur_dot/CA35.txt"),
    (3, F / "streifen_reparatur_dot/CA45-plus.txt"),
    (3, F / "streifen_reparatur_dot/CA45-minus.txt"),
    (5, ROOT / "results/phase7/CA_4250_5_7_5.txt"),
]


def c2(x):
    return x * (x - 1) // 2


def run(q, path):
    rows = np.loadtxt(path, dtype=np.int64)
    n, B, N = q + 2, q**q, len(rows)
    d, J = N - B, comb(n, 2)
    assert rows.shape[1] == n
    f = np.zeros((q,) * n, dtype=np.int64)
    f[tuple(rows.T)] = 1
    assert f.sum() == N
    assert all(f.sum(axis=i).max() == 1 for i in range(n)), "nicht geradeneinfach"
    t = sum(f.sum(axis=i, keepdims=True) for i in range(n)) * (1 - f)
    out = 1 - f
    # (G)
    X = 0
    for p in combinations(range(n), 2):
        m = f.sum(axis=p)
        assert m.min() >= 1
        X += int((m * (m - 1)).sum())
    BG = B * (X - (q - 1) * N) - comb(q + 1, 2) * N * d
    pts = int((out * c2(t - 1)).sum())          # C(-1,2) = 1 bei t = 0
    assert BG == B * pts + B * comb(q, 2) * d - comb(q + 1, 2) * d * d
    V = int((out * np.maximum(t - 1, 0)).sum())
    n0 = int((out * (t == 0)).sum())
    assert V == (q - 1) * B + (q * q + q - 1) * d + n0
    # (F) und (K)
    BZ_proj = BZ_kern = 0
    mhist, dev = Counter(), Counter()
    W = Counter()
    for p in combinations(range(n), 2):
        m = f.sum(axis=p)
        lhs = (out * (t - 2)).sum(axis=p)
        rhs = q * (2 * m - q - 1)
        for l in range(q):
            rhs = rhs + (m.sum(axis=l, keepdims=True) - q) - m + 1
        assert (lhs == rhs).all()
        mhist.update(m.ravel().tolist())
        not2 = (out * (t != 2)).sum(axis=p)
        for mm, z in zip(m.ravel().tolist(), not2.ravel().tolist()):
            dev[mm] += z
        a = m - 1
        top = a.copy()
        for i in range(q):
            top = q * top - top.sum(axis=i, keepdims=True)   # B * P a
        BZ_proj += int((a * (B * a - d - top)).sum())
        idx = np.argwhere(a > 0)
        w = a[tuple(idx.T)]
        dist = (idx[:, None, :] != idx[None, :, :]).sum(axis=2)
        ww = w[:, None] * w[None, :]
        for i in range(q + 1):
            W[i] += int(ww[dist == i].sum())
    for i in range(q + 1):
        BZ_kern += W[i] * ((B if i == 0 else 0) - (-1)**i * (q - 1)**(q - i))
    BZ_kern -= J * d * d
    assert BZ_proj == BZ_kern and 0 <= BZ_kern <= 3 * BG
    # (CS) Cauchy-Schwarz mit phi = sum_l E_l a:  Z * Den >= Num^2
    num_q = q * B * W[0] + B * W[1] - J * q * q * d * d          # q B Num
    den_q = W[0] * (2 * q * q - q) + W[1] * (3 * q - 2) + 2 * W[2]  # q^2 Den
    assert num_q > 0 and BZ_kern * den_q * B >= num_q**2
    # Wert je Ueberschuss gegen (q+1)/2
    assert 2 * V <= (q + 1) * J * d
    alt = sum((-1)**i * W[i] / (q - 1)**i for i in range(q + 1)) / W[0]
    print(f"{path.name}: q={q} N={N} d={d} d/Q={d * q * q / B:.4f}")
    print(f"  (F) fuer alle {J * B} Flaechen, (G), (K) exakt erfuellt")
    print(f"  V={V} n0={n0} X={X} X-V={X - V} B*G={BG} B*Z={BZ_kern} Z/(3G)={BZ_kern / (3 * BG):.4f}")
    print(f"  (CS) Z >= Num^2/Den: Quotient Z*Den/Num^2 = {BZ_kern * den_q * B / num_q**2:.4f}; "
          f"2V/((q+1)Jd) = {2 * V / ((q + 1) * J * d):.4f}")
    th = Counter(t[f == 0].ravel().tolist())
    print("  t-Verteilung aussen:", dict(sorted(th.items())))
    print("  m-Verteilung:", dict(sorted(mhist.items())))
    print("  Aussenpunkte mit t != 2 je Flaeche, Mittel nach m:",
          {k: round(dev[k] / mhist[k], 3) for k in sorted(mhist)})
    print("  Abstandsprofil W_i (alle Orientierungen):", [W[i] for i in range(q + 1)])
    print(f"  alternierende Summe sum (-1)^i W_i/(q-1)^i / W_0 = {alt:.6f}; "
          f"Sollwert bei Z = 0: (q/(q-1))^q = {(q / (q - 1))**q:.6f}")
    # Schwere Flaechen (m >= q/2 aufgerundet), Kreise und Geraden
    thr = (q + 1) // 2
    hs = np.zeros(N, dtype=np.int64)
    deg = np.zeros((N, n), dtype=np.int64)
    for p in combinations(range(n), 2):
        m = f.sum(axis=p, keepdims=True)
        heavy = np.broadcast_to(m >= thr, f.shape)[tuple(rows.T)].astype(np.int64)
        hs += heavy
        deg[:, p[0]] += heavy
        deg[:, p[1]] += heavy
    print(f"  schwer ab m >= {thr}: h(s)-Verteilung", dict(sorted(Counter(hs.tolist()).items())))
    print("  h_l-Verteilung (schwere Flaechen je besetzter Geraden):",
          dict(sorted(Counter(deg.ravel().tolist()).items())))
    kh = Counter()
    for c in combinations(range(n), 3):
        kh.update((f.sum(axis=c) - q).ravel().tolist())
    print("  k_C-Verteilung:", dict(sorted(kh.items())))


def binary():
    """q = 2, n = 4: alle geradeneinfachen Mengen, die jede 2-Flaeche treffen."""
    q, n = 2, 4
    planes = []
    for p in combinations(range(n), 2):
        rest = [i for i in range(n) if i not in p]
        for v in range(4):
            base = sum(((v >> j) & 1) << rest[j] for j in range(2))
            planes.append([base | (a << p[0]) | (b << p[1]) for a in range(2) for b in range(2)])
    cnt, worst, tight = 0, None, 0
    for mask in range(1 << 16):
        pts = [x for x in range(16) if mask >> x & 1]
        if any(mask >> (x ^ (1 << i)) & 1 for x in pts for i in range(n)):
            continue
        if any(not any(mask >> x & 1 for x in pl) for pl in planes):
            continue
        cnt += 1
        d = len(pts) - 4
        V = 0
        for w in range(16):
            if not mask >> w & 1:
                V += max(sum(mask >> (w ^ (1 << i)) & 1 for i in range(n)) - 1, 0)
        gap = (q + 1) * 6 * d - 2 * V
        assert gap >= 0
        tight += gap == 0
        worst = gap if worst is None else min(worst, gap)
    print(f"binaer n=4: {cnt} geradeneinfache blockierende Mengen, "
          f"min((q+1)Jd - 2V) = {worst}, Gleichheit {tight} mal")


if __name__ == "__main__":
    for q, path in INPUTS:
        run(q, path)
    binary()
