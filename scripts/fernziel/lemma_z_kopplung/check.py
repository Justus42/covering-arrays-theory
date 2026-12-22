"""Lemma Z, Kopplung (Fable). Exakte Kontrollen der Identitaeten aus LEMMA_Z_KOPPLUNG_FABLE.md.

Fuer jede Menge S in [q]^(q+2) ohne doppelte Zeilen (Geraden duerfen mehrfach besetzt sein):
(D')  (q^3+q+6) d = 4(q-1)B + 4 n0 + 4 (X~ - V) - 2 (2Y~) - 4 q Lambda
      X~ = sum_F (r_F c_F - m_F),  2Y~ = sum_F (2 r_F c_F - 2 m_F - (q+1)(m_F-1)),
      Lambda = sum_Geraden (Belegung - 1)_+ .  Geradeneinfach: Lambda = 0, r = c = m, das ist (D).
Nur fuer geradeneinfache Mengen:
(FW)  sum_{w aussen} (t_w - 2) mu_w = q (2Y) + W_1,  mu_w = sum_{F durch w} (m_F - 1),
      W_1 = sum_C sum_{F in C} e_F (k_C - e_F)
(MU)  2 mu_w = tau_w + (q+4) t_w - (q+1)(q+2),  tau_w = Summe der t ueber die aeusseren Nachbarn
(T3)  X - V <= sum_w C(t_w, 3) = Summe der Zusatzdreiecke ueber alle Wuerfel
(RL)  sum_Geraden C(h_l, 2) <= sum_C (Paare schwerer Flaechen verschiedener Klassen in C),
      je Wuerfel hoechstens 18,75 (k_C/q)^2;  schwer: 5 (m_F - 1) > 2q
(G4)  Mehrpunktflaechen je Aussenpunkt mit t = 2 (Mittel 4 - 2/(q+1) im Gleichheitsfall von Satz 4)
Nur ganze Zahlen. Keine Suche.
"""
import random
import sys
from itertools import combinations, product
from math import comb
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
F = ROOT / "scripts" / "fernziel"
M = F / "kriterium_b_naben/modelle"
INPUTS = [
    (3, M / "CA_33_3_5_3_s1.txt"),
    (3, M / "CA_34_3_5_3_s1.txt"),
    (3, F / "streifen_reparatur_dot/CA35.txt"),
    (3, M / "CA_36_3_5_3_s1.txt"),
    (3, M / "CA_40_3_5_3_s1.txt"),
    (3, F / "streifen_reparatur_dot/CA45-plus.txt"),
    (3, F / "streifen_reparatur_dot/CA45-minus.txt"),
    (4, M / "CA_380_4_6_4_s1.txt"),
    (4, M / "CA_420_4_6_4_s1.txt"),
    (5, ROOT / "results/phase7/CA_4250_5_7_5.txt"),
]


def measure(q, f):
    """f: 0/1-Feld der Form (q,)*(q+2). Gibt ein Woerterbuch exakter Groessen zurueck."""
    n = q + 2
    B, N = q**q, int(f.sum())
    d, J = N - B, comb(n, 2)
    out = 1 - f
    lam = [f.sum(axis=i, keepdims=True) for i in range(n)]
    occ = [(x > 0).astype(np.int64) for x in lam]
    Lam = sum(int(np.maximum(x - 1, 0).sum()) for x in lam)
    simple = Lam == 0
    t = sum(occ) * out
    n0 = int((out * (t == 0)).sum())
    V = int((out * np.maximum(t - 1, 0)).sum())
    XV = int((out * (t >= 3) * (t - 1) * (t - 2) // 2).sum())
    Xt = Y2 = 0
    uncovered = 0
    for p in combinations(range(n), 2):
        m = f.sum(axis=p)
        r = occ[p[1]].sum(axis=p)          # besetzte Geraden in Richtung p[1], je Flaeche
        c = occ[p[0]].sum(axis=p)
        uncovered += int((m == 0).sum())
        Xt += int((r * c - m).sum())
        Y2 += int((2 * r * c - 2 * m - (q + 1) * (m - 1)).sum())
    assert Xt - V == XV
    assert (q**3 + q + 6) * d == 4 * (q - 1) * B + 4 * n0 + 4 * XV - 2 * Y2 - 4 * q * Lam, "(D')"
    res = dict(q=q, N=N, d=d, simple=simple, Lam=Lam, n0=n0, V=V, XV=XV, Y2=Y2, uncovered=uncovered)
    if not simple:
        return res
    # (FW), (MU)
    mu = np.zeros_like(f)
    W1 = Yp2 = Ym2 = 0
    for p in combinations(range(n), 2):
        m = f.sum(axis=p, keepdims=True)
        e = m - 1
        mu = mu + e
        y = e * (2 * m - q - 1)
        Yp2 += int(y[y > 0].sum())
        Ym2 -= int(y[y < 0].sum())
        for l in range(n):
            if l not in p:
                W1 += int((e * (m.sum(axis=l, keepdims=True) - q - e)).sum())
    assert Yp2 - Ym2 == Y2
    assert int((out * (t - 2) * mu).sum()) == q * Y2 + W1, "(FW)"
    tt = out * t
    tau = sum(tt.sum(axis=i, keepdims=True) - tt for i in range(n))
    assert (out * (2 * mu - tau - (q + 4) * t + (q + 1) * (q + 2)) == 0).all(), "(MU)"
    T3 = int((out * t * (t - 1) * (t - 2) // 6).sum())
    assert XV <= T3
    M3 = int((out * t * np.maximum(t - 2, 0)**2).sum())
    # (RL): reiche Geraden gegen fette Wuerfel
    hl = [np.zeros_like(f) for _ in range(n)]
    heavy = {}
    for p in combinations(range(n), 2):
        hv = (5 * (f.sum(axis=p, keepdims=True) - 1) > 2 * q).astype(np.int64)
        heavy[p] = hv
        hl[p[0]] = hl[p[0]] + hv
        hl[p[1]] = hl[p[1]] + hv
    rich = sum(int((f * h * (h - 1) // 2).sum()) for h in hl)      # je besetzter Geraden einmal
    pairs = phi_num = 0
    for a, b, c in combinations(range(n), 3):
        k = f.sum(axis=(a, b, c), keepdims=True) - q
        ca = heavy[(a, b)].sum(axis=c, keepdims=True)
        cb = heavy[(a, c)].sum(axis=b, keepdims=True)
        cc = heavy[(b, c)].sum(axis=a, keepdims=True)
        pr = ca * cb + ca * cc + cb * cc
        assert (4 * q * q * pr <= 75 * k * k).all(), "(RL) je Wuerfel"
        pairs += int(pr.sum())
        phi_num += int((k * k * (k > q)).sum())
    assert rich <= pairs, "(RL)"
    multi = sum((f.sum(axis=p, keepdims=True) >= 2).astype(np.int64) for p in combinations(range(n), 2))
    sel = (out == 1) & (t == 2)
    g2 = (int((multi * sel).sum()), int(sel.sum()))
    res.update(W1=W1, Yp2=Yp2, Ym2=Ym2, T3=T3, M3=M3, tmax=int(t.max()), rich=rich, pairs=pairs,
               phi_num=phi_num, g2=g2)
    return res


def show(name, r):
    q, d = r["q"], r["d"]
    B = q**q
    head = f"{name}: q={q} N={r['N']} d={d} d/Q={d * q * q / B:.4f}"
    if not r["simple"]:
        print(head + f"  nicht geradeneinfach: Lambda={r['Lam']} n0={r['n0']} X~-V={r['XV']} "
              f"2Y~={r['Y2']}  (D') exakt")
        return
    delta2 = 2 * r["n0"] + 2 * r["XV"] - r["Y2"]          # 2 * Defekt
    print(head + f"  n0={r['n0']} X-V={r['XV']} 2Y+={r['Yp2']} 2Y-={r['Ym2']} 2*Defekt={delta2} "
          f"Defekt/(qB)={delta2 / (2 * q * B):.4f}")
    print(f"    W1={r['W1']} sum C(t,3)={r['T3']} sum t(t-2)^2={r['M3']} max t={r['tmax']}  "
          f"(D), (FW), (MU), (T3) exakt; Vermutung Y <= X-V: {'ja' if r['Y2'] <= 2 * r['XV'] else 'NEIN'}")
    print(f"    (RL): sum C(h_l,2)={r['rich']} <= Paare schwerer Flaechen={r['pairs']}; "
          f"sum_(k>q) k^2 = {r['phi_num']}; Mehrpunktflaechen je Punkt mit t=2: "
          f"{r['g2'][0]}/{r['g2'][1]} = {r['g2'][0] / max(r['g2'][1], 1):.4f} (4 - 2/(q+1) = {4 - 2 / (q + 1):.4f})")


def from_rows(q, rows):
    f = np.zeros((q,) * (q + 2), dtype=np.int64)
    f[tuple(np.asarray(rows).T)] = 1
    return f


def binary():
    """q = 2: alle 2^16 Teilmengen von [2]^4, (D') fuer jede; geradeneinfach: alle weiteren Identitaeten."""
    q, n = 2, 4
    pts = list(product(range(2), repeat=4))
    cnt = simp = cov = viol = 0
    for mask in range(1, 1 << 16):
        f = np.zeros((2,) * 4, dtype=np.int64)
        for i, p in enumerate(pts):
            if mask >> i & 1:
                f[p] = 1
        r = measure(q, f)
        cnt += 1
        if r["simple"]:
            simp += 1
            if r["uncovered"] == 0:
                cov += 1
                viol += r["Y2"] > 2 * r["XV"]
    print(f"binaer n=4: (D') fuer alle {cnt} nichtleeren Mengen; {simp} geradeneinfach mit (FW), (MU), (T3); "
          f"davon {cov} blockierend, Vermutung verletzt {viol} mal")


def zufall(q, seed, runs):
    """Zufaellige geradeneinfache Mengen (meist nicht blockierend) und beliebige Mengen: nur Identitaeten."""
    rng = random.Random(seed)
    n = q + 2
    pts = list(product(range(q), repeat=n))
    ok = 0
    for run in range(runs):
        rng.shuffle(pts)
        size = rng.randrange(1, q**(n - 1) + 1)
        f = np.zeros((q,) * n, dtype=np.int64)
        if run % 2 == 0:
            used = [set() for _ in range(n)]
            for p in pts:
                keys = [p[:a] + p[a + 1:] for a in range(n)]
                if all(keys[a] not in used[a] for a in range(n)):
                    f[p] = 1
                    for a in range(n):
                        used[a].add(keys[a])
                    if f.sum() >= size:
                        break
        else:
            for p in pts[:size]:
                f[p] = 1
        measure(q, f)
        ok += 1
    print(f"Zufall q={q}, Seed {seed}: {ok} Mengen (je zur Haelfte geradeneinfach und beliebig), alle Identitaeten exakt")


if __name__ == "__main__":
    for q, path in INPUTS:
        rows = np.loadtxt(path, dtype=np.int64)
        rows = np.unique(rows, axis=0)
        show(path.name, measure(q, from_rows(q, rows)))
    binary()
    zufall(3, 186, 400)
    zufall(4, 186, 40)
