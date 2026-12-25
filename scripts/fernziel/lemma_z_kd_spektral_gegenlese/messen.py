#!/usr/bin/env python3
"""Ueberdeckungsverlust L(S) an vorhandenen Arrays, zu docs/fernziel/GEGENLESE_KD_SPEKTRAL_OPUS.md.

Fuer jede Menge S in [q]^(q+2) (Zeilen eines Arrays bzw. eines CP-SAT-Zeugen):
  - geradeneinfach (kein Zeilenpaar im Abstand 1), blockierend (jede 2-Flaeche getroffen, d. h. CA der Staerke q);
  - cov(x) = Zahl der Nachbarn in S fuer x nicht in S, H0, Lambda3 = #{cov >= 3};
  - L(S) = H0 + Summe_{cov>=1} C(cov-1, 2), unabhaengig davon ueber die Flaechen: 2 P2 = Summe_F m_F (m_F - 1);
    Verlustidentitaet 2 P2 = (q-1) B + (q^2+q-1) d + L exakt (ganzzahlig) geprueft;
  - Flaechenform L = Summe_F (m_F - 1)^2 - (q-1) B - (q^2-q-4) d / 2 (exakt geprueft);
  - mu = Summe_F (m_F-1)^2 / Summe_F (m_F-1) (ueberschussgewichtetes Mittel von m_F - 1) gegen 2(q-1)/c;
  - lokale Flaechenidentitaet Summe_{x in F\\S} cov(x) = 2 m_F (q-1) + Summe_{F' parallel benachbart} m_F' an ALLEN Flaechen,
    daraus Summe_{x in F\\S} (cov(x) - 2) >= q (2 m_F - q - 1) (Folgerung cov <= 2  =>  m_F <= (q+1)/2);
  - mit Code K (falls vorhanden): K in S, Mindestabstand 3, P_KR, Gram-Groessen von Satz S2 exakt, Cauchy-Schwarz.
Nur ganze Zahlen und Brueche; Gleitkomma nur in der Anzeige.
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FZ = ROOT / "scripts" / "fernziel"


def load(path):
    rows = []
    for line in Path(path).read_text().split("\n"):
        if line.strip():
            rows.append(tuple(int(x) for x in line.split()))
    return rows


def encode(rows, q):
    n = len(rows[0])
    w = q ** np.arange(n, dtype=np.int64)
    return (np.array(rows, dtype=np.int64) * w).sum(axis=1)


def analyse(name, q, Srows, Krows=None):
    n = q + 2
    B, Q, J = q ** q, q ** (q - 2), comb(n, 2)
    N = q ** n
    if any(len(r) != n or min(r) < 0 or max(r) >= q for r in Srows):
        print(f"{name}: Format passt nicht zu q={q}, uebersprungen")
        return None
    s = encode(Srows, q)
    if len(np.unique(s)) != len(s):
        print(f"{name}: doppelte Zeilen, uebersprungen")
        return None
    inS = np.zeros(N, dtype=bool)
    inS[s] = True
    weights = [q ** i for i in range(n)]
    digits = [(s // w) % q for w in weights]
    # cov und Abstand-1-Paare
    cov = np.zeros(N, dtype=np.int64)
    for i, w in enumerate(weights):
        for delta in range(1, q):
            nb = s + (((digits[i] + delta) % q) - digits[i]) * w
            np.add.at(cov, nb, 1)
    d1 = int(cov[inS].sum()) // 2
    d = len(s) - B
    # Flaechen: freie Koordinaten {i, j}; Schluessel = Code ohne die Stellen i, j
    allx = np.arange(N, dtype=np.int64)
    xdig = [(allx // w) % q for w in weights]
    blocking = True
    sum_mm1 = 0       # Summe m_F (m_F - 1)
    sum_m1sq = 0      # Summe (m_F - 1)^2
    sum_m1 = 0        # Summe (m_F - 1)
    max_m = 0
    PKR = 0
    lokal_ok = True
    lokal_min_slack = None
    heavy = 0         # Flaechen mit m_F > (q+1)/2
    heavy_cov3 = 0    # davon mit einem Punkt cov >= 3 in F \ S
    if Krows is not None:
        k = encode(Krows, q)
        inK = np.zeros(N, dtype=bool)
        inK[k] = True
    nflats = q ** (n - 2)
    for i, j in combinations(range(n), 2):
        key_s = s - digits[i] * weights[i] - digits[j] * weights[j]
        # Schluessel kompakt nummerieren: Stellen ausser i, j
        others = [t for t in range(n) if t not in (i, j)]
        def compact(dig):
            v = np.zeros_like(dig[0])
            for t_idx, t in enumerate(others):
                v = v + dig[t] * (q ** t_idx)
            return v
        fs = compact(digits)
        m = np.bincount(fs, minlength=nflats)
        if m.min() < 1:
            blocking = False
        sum_mm1 += int((m * (m - 1)).sum())
        sum_m1sq += int(((m - 1) ** 2).sum())
        sum_m1 += int((m - 1).sum())
        max_m = max(max_m, int(m.max()))
        # lokale Flaechenidentitaet
        fx = compact(xdig)
        notS = ~inS
        covsum = np.bincount(fx[notS], weights=cov[notS], minlength=nflats).astype(np.int64)
        excess = np.bincount(fx[notS], weights=np.maximum(cov[notS] - 2, 0), minlength=nflats).astype(np.int64)
        has3 = np.bincount(fx[notS], weights=(cov[notS] >= 3), minlength=nflats) > 0
        # Summe der m_F' ueber die q(q-1) benachbarten parallelen Flaechen: Aenderung einer festen Stelle
        par = np.zeros(nflats, dtype=np.int64)
        fl = np.arange(nflats, dtype=np.int64)
        for t_idx in range(len(others)):
            wt = q ** t_idx
            dg = (fl // wt) % q
            for delta in range(1, q):
                par += m[fl + (((dg + delta) % q) - dg) * wt]
        if not np.array_equal(covsum, 2 * m * (q - 1) + par):
            lokal_ok = False
        slack = excess - q * (2 * m - q - 1)
        smin = int(slack.min())
        lokal_min_slack = smin if lokal_min_slack is None else min(lokal_min_slack, smin)
        hv = 2 * m > q + 1
        heavy += int(hv.sum())
        heavy_cov3 += int((hv & has3).sum())
        if Krows is not None:
            fk = compact([(k // w) % q for w in weights])
            mk = np.bincount(fk, minlength=nflats)
            if mk.max() > 1:
                print(f"{name}: K hat zwei Woerter in einer Flaeche (Abstand <= 2)")
            PKR += int((mk * (m - mk)).sum())
    notS = ~inS
    cv = cov[notS]
    H0 = int((cv == 0).sum())
    L3 = int((cv >= 3).sum())
    c1 = cv[cv >= 1]
    L = H0 + int(((c1 - 1) * (c1 - 2) // 2).sum())
    ident = (sum_mm1 == (q - 1) * B + (q * q + q - 1) * d + L)
    flaechenform = (2 * sum_m1sq == 2 * (q - 1) * B + (q * q - q - 4) * d + 2 * L)
    n14 = (int((cv - 1).sum()) == (q - 1) * B + (q * q + q - 1) * d)
    sumF = (sum_m1 == J * d) if blocking else None
    c = Fr(d, Q)
    status = "geradeneinfach" if d1 == 0 else f"NICHT geradeneinfach ({d1} Paare im Abstand 1)"
    status += ", blockierend" if blocking else ", NICHT blockierend"
    print(f"{name}: q={q} |S|={len(s)} B={B} d={d} c=d/Q={float(c):.4g} | {status}")
    if d1 != 0 or not blocking:
        print("    (nicht im Geltungsbereich von Satz S2; nicht ausgewertet)")
        return None
    mu = Fr(sum_m1sq, sum_m1) if sum_m1 else Fr(0)
    print(f"    H0={H0} Lambda3={L3} L={L} | L/B={L / B:.4f} L/d={L / d:.4f} (|S|-B=d) | 2P2={sum_mm1}"
          f" | Verlustidentitaet {'ok' if ident else 'FEHLER'} | Flaechenform {'ok' if flaechenform else 'FEHLER'}"
          f" | N14 {'ok' if n14 else 'FEHLER'} | Summe_F (m_F-1) = J d {'ok' if sumF else 'FEHLER'}")
    print(f"    max m_F={max_m} ((q+1)/2={Fr(q + 1, 2)}) | mu=Summe(m-1)^2/Summe(m-1)={float(mu):.4f}"
          f" gegen 2(q-1)/c={float(2 * (q - 1) / c):.4f} | Flaechen mit m_F>(q+1)/2: {heavy}, davon mit cov>=3 in F: {heavy_cov3}"
          f" | lokale Identitaet {'ok' if lokal_ok else 'FEHLER'}, min Schlupf in Summe(cov-2)_+ >= q(2m-q-1): {lokal_min_slack}")
    out = dict(name=name, key=hash(tuple(sorted(s.tolist()))), q=q, d=d, L=L, H0=H0, L3=L3, B=B, ok=ident and flaechenform and n14 and lokal_ok and sumF
               and lokal_min_slack >= 0 and heavy == heavy_cov3)
    if Krows is not None:
        k_in_S = bool(inS[k].all())
        Ksz = len(set(k.tolist()))
        U = B - Ksz
        gKK = Fr(Ksz * (q * (q + 1) * U - 2 * (q - 1) * B), B)
        gSS = 2 * L + (q * q - q) * d - Fr(q * (q + 1) * d * d, B)
        gKS = 2 * PKR - 2 * (q - 1) * Ksz - Fr(q * (q + 1) * Ksz * d, B)
        # dieselben Groessen direkt: <1_K, M0 1_K> usw. ueber Nachbarschaften
        cs = gKS * gKS <= gKK * gSS
        if gKK * gSS > 0:
            s2txt = f"g_KS^2/(g_KK g_SS)={float(gKS * gKS / (gKK * gSS)):.4f}"
        else:
            s2txt = f"g_KK={gKK}, g_SS={float(gSS):.4g}, g_KS={gKS} (Gleichheit in S1)"
        print(f"    K: |K|={Ksz} K in S: {k_in_S} | eps=U/B={U / B:.4f} | P_KR={PKR} (J d={J * d})"
              f" | S2: {s2txt} {'(Cauchy-Schwarz ok)' if cs else 'VERLETZT'}")
        out["ok"] = out["ok"] and k_in_S and cs
    return out


def main():
    MOD = FZ / "kriterium_b_naben" / "modelle"
    inputs = [
        ("CA(33;3,5,3) s1", 3, MOD / "CA_33_3_5_3_s1.txt", None),
        ("CA(34;3,5,3) s1", 3, MOD / "CA_34_3_5_3_s1.txt", None),
        ("CA(36;3,5,3) s1", 3, MOD / "CA_36_3_5_3_s1.txt", None),
        ("CA(40;3,5,3) s1", 3, MOD / "CA_40_3_5_3_s1.txt", None),
        ("CA(35;3,5,3) Dot", 3, FZ / "streifen_reparatur_dot" / "CA35.txt", None),
        ("CA(45;3,5,3)+ Dot", 3, FZ / "streifen_reparatur_dot" / "CA45-plus.txt", None),
        ("CA(45;3,5,3)- Dot", 3, FZ / "streifen_reparatur_dot" / "CA45-minus.txt", None),
        ("CA(33) hint", 3, FZ / "lemma_z_kd" / "hint" / "q3_N33_S.txt", None),
        ("CA(328;4,6,4) nachopt", 4, FZ / "nachopt464" / "out" / "CA_328_4_6_4_start_c0.txt", None),
        ("CA(380;4,6,4) s1", 4, MOD / "CA_380_4_6_4_s1.txt", None),
        ("CA(380;4,6,4) z4", 4, FZ / "bahnsuche" / "out" / "CA_380_4_6_4_z4.txt", None),
        ("CA(420;4,6,4) s1", 4, MOD / "CA_420_4_6_4_s1.txt", None),
        ("CA(362) hint", 4, FZ / "lemma_z_kd" / "hint" / "q4_N362_S.txt", None),
        ("CA(4250;5,7,5)", 5, ROOT / "results" / "phase7" / "CA_4250_5_7_5.txt", None),
        ("CA(4550;5,7,5) z5tc", 5, FZ / "bahnsuche" / "out" / "CA_4550_5_7_5_z5tc.txt", None),
    ]
    WF = FZ / "lemma_z_fc0" / "witness"
    for tag, q in (("q3_Q4", 3), ("q3_Q5", 3), ("q3_Q7", 3), ("q4_Q5", 4), ("q4_Q7", 4)):
        K = load(WF / f"{tag}_K.txt")
        for art in ("einfach", "beliebig"):
            R = load(WF / f"{tag}_R_{art}.txt")
            inputs.append((f"FC0 {tag} K+R_{art}", q, K + R, K))
    WK = FZ / "lemma_z_kd" / "witness"
    for f in sorted(WK.glob("*_S.txt")):
        q = int(f.name[1])
        inputs.append((f"KD {f.name[:-6]}", q, f, f.with_name(f.name.replace("_S.txt", "_K.txt"))))
    print("Ueberdeckungsverlust L(S) an vorhandenen Mengen (Satz S2, Nachtrag 250)")
    res = []
    for name, q, S, K in inputs:
        Srows = load(S) if isinstance(S, Path) else S
        Krows = load(K) if isinstance(K, Path) else K
        r = analyse(name, q, Srows, Krows)
        if r is not None:
            res.append(r)
    print("Zusammenfassung (nur geradeneinfache blockierende Mengen, gleiche Mengen S einmal gezaehlt):")
    seen, uniq = set(), []
    for r in res:
        if r["key"] not in seen:
            seen.add(r["key"])
            uniq.append(r)
    for r in uniq:
        print(f"    {r['name']}: q={r['q']} d={r['d']} c={float(Fr(r['d'], r['q'] ** (r['q'] - 2))):.4g} H0={r['H0']}"
              f" Lambda3={r['L3']} L={r['L']} L/B={r['L'] / r['B']:.4f} L/d={r['L'] / r['d']:.4f}")
    for q in (3, 4, 5):
        rq = [r for r in uniq if r["q"] == q]
        if not rq:
            continue
        lb = [r["L"] / r["B"] for r in rq]
        ld = [r["L"] / r["d"] for r in rq]
        print(f"    q={q}: {len(rq)} verschiedene Mengen, L/B von {min(lb):.4f} bis {max(lb):.4f}, L/d von {min(ld):.4f} bis {max(ld):.4f},"
              f" Lambda3>0 in {sum(1 for r in rq if r['L3'] > 0)}, H0>0 in {sum(1 for r in rq if r['H0'] > 0)}")
    bad = [r["name"] for r in res if not r["ok"]]
    print(f"ausgewertete Mengen: {len(res)}, Kontrollen fehlgeschlagen: {len(bad)} {bad if bad else ''}")


if __name__ == "__main__":
    main()
