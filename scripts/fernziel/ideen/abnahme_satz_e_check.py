"""Abnahme Fable Satz E (Weg C) -- eigener Pruefcode, Claude 09.12.2026.

An CA(340;4,6,4), CA(4250;5,7,5) und K2 (q = 3, 4):
  (I)  Sum_{x not in S} (t-1)_+ = (q-1)B - (q+1)d + n0 + q P1
  v_bar = Sum_F v(F) / (J d) mit v(F) = Sum_{x in G_F \\ S} 2/t(x); K3' exakt
  T'   mit D = alle Nichtsingletons: (Sum_W (t-1))^2 / (2X) <= |U \\ S|
  Verteilung v(F)/(m_F - 1) der schweren Flaechen (m_F >= 3), harmonischer Typ der schweren Gitter
Aufruf: python3 abnahme_satz_e_check.py <ca-tools/table/arrays>
"""
import sys, os, itertools
from fractions import Fraction as Fr
from collections import Counter, defaultdict
from math import comb

def analyse(q, S, label):
    n = q + 2; B = q ** q; d = len(S) - B; J = comb(n, 2)
    proj = [Counter(tuple(p[k] for k in range(n) if k != r) for p in S) for r in range(n)]
    L = sum(len(c) for c in proj); P1 = L - n * B
    def t(x): return sum(1 for r in range(n) if proj[r][tuple(x[k] for k in range(n) if k != r)] > 0)
    tval = {}; n0 = 0; sumtm1 = 0; X = 0
    for x in itertools.product(range(q), repeat=n):
        if x in S: continue
        tx = t(x); tval[x] = tx
        if tx == 0: n0 += 1
        sumtm1 += max(tx - 1, 0); X += comb(tx, 2)
    I_ok = sumtm1 == (q - 1) * B - (q + 1) * d + n0 + q * P1
    F = defaultdict(list)
    for p in S:
        for i, j in itertools.combinations(range(n), 2):
            F[(i, j, tuple(p[k] for k in range(n) if k not in (i, j)))].append((p[i], p[j]))
    vsum = Fr(0); U = set(); heavy = []; htype_num = 0; htype_den = Fr(0)
    for (i, j, rest), pts in F.items():
        m = len(pts)
        if m < 2: continue
        A = sorted({a for a, _ in pts}); Bp = sorted({b for _, b in pts}); ptset = set(pts)
        v = Fr(0); cells = 0
        for a in A:
            for b in Bp:
                if (a, b) in ptset: continue
                x = [0] * n
                for k, val in zip([k for k in range(n) if k not in (i, j)], rest): x[k] = val
                x[i] = a; x[j] = b; x = tuple(x)
                U.add(x); v += Fr(2, tval[x]); cells += 1
                if m >= 3: htype_num += 1; htype_den += Fr(1, tval[x])
        vsum += v
        if m >= 3: heavy.append(v / (m - 1))
    assert sum(comb(tv, 2) for tv in tval.values()) == X
    vbar = vsum / (J * d)
    K3p = Fr((q - 1) * B + n0 + q * P1) / (q + 1 + J * vbar)
    Tlhs = Fr(sumtm1 ** 2, 2 * X)
    hm = Fr(htype_num) / htype_den if htype_den else None
    mean_heavy = sum(heavy) / len(heavy) if heavy else None
    print(f"{label}: d = {d}, (I) gilt: {I_ok}, Sum(t-1)_+ = {sumtm1}, X = {X}, n0 = {n0}, qP1 = {q*P1}")
    print(f"  v_bar = {vbar} = {float(vbar):.4f}, K3' exakt -> d = {K3p} (soll {d})")
    print(f"  T' (D = alle): {float(Tlhs):.1f} <= |U\\S| = {len(U)}: {Tlhs <= len(U)}")
    if heavy:
        print(f"  schwere Flaechen: {len(heavy)}, mittleres v/(m-1) = {float(mean_heavy):.3f} = {float(mean_heavy)/q:.3f} q, "
              f"Min {float(min(heavy)):.3f}, Max {float(max(heavy)):.3f}, harmonischer Gittertyp = {float(hm):.3f}")

base = sys.argv[1]
for q, fn in ((4, "CA_340_4_6_4.txt"), (5, "CA_4250_5_7_5.txt")):
    S = {tuple(int(x) for x in l.split()) for l in open(os.path.join(base, fn)) if l.strip()}
    analyse(q, S, f"CA q={q}")
for q in (3, 4):
    K2 = {p for p in itertools.product(range(q), repeat=q + 2) if sum(p) % q == 0}
    analyse(q, K2, f"K2 q={q}")
