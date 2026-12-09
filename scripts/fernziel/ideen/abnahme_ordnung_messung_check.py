"""Abnahme ORDNUNG-MESSUNG (Claude Code, PR #300) -- eigener Pruefcode, Claude 09.12.2026.

Unabhaengig vom Liefercode. Rechnet an CA(340;4,6,4) und CA(4250;5,7,5) (ca-tools @ 0030f9b):
  M1  s* (H und H'), Sum z_v h_v, Anteil h_v >= 3
  M2  W/L/E-Tripel (eps = 1/2), s_eps, Anteil des Ueberschusses in effizienten Flaechen (eps = 1/4, 1/2)
  M3  Astras Ungleichung je Flaeche m_F >= 3, Verhaeltnis und Vielfachheit der Zahlerzellen
  M4  maximale 3-AP-freie Mengen in Z_9, Z_11 und rho der Behrend-Schnitte
Aufruf: python3 abnahme_ordnung_messung_check.py <ca-tools/table/arrays>
"""
import sys, os, itertools
from fractions import Fraction as Fr
from collections import Counter, defaultdict

def load(path):
    S = {tuple(int(x) for x in line.split()) for line in open(path) if line.strip()}
    return S

def faces(S, n):
    """Flaechen mit m >= 1: key (i, j, rest) -> list of (x_i, x_j)."""
    F = defaultdict(list)
    for p in S:
        for i, j in itertools.combinations(range(n), 2):
            rest = tuple(p[k] for k in range(n) if k not in (i, j))
            F[(i, j, rest)].append((p[i], p[j]))
    return F

def key_of(p, i, j, n):
    if i > j: i, j = j, i
    return (i, j, tuple(p[k] for k in range(n) if k not in (i, j)))

def run(q, path):
    S = load(path); n = q + 2; B = q ** q; d = len(S) - B; J = n * (n - 1) // 2
    F = faces(S, n)
    assert len(F) == J * q ** q, "nicht jede 2-Flaeche getroffen"
    prof = {}
    for key, pts in F.items():
        m = len(pts); a = len({x for x, _ in pts}); b = len({y for _, y in pts})
        prof[key] = (m, a, b)
    assert sum(m - 1 for m, a, b in prof.values()) == J * d
    isZ = lambda K: prof[K][0] == 2
    isH = lambda K: 4 * min(prof[K][1:]) >= 3 * q
    isH2 = lambda K: prof[K][0] >= 3
    out = {"q": q, "N": len(S), "d": d, "Jd": J * d}
    # M1
    for name, Hp in (("H", isH), ("H'", isH2)):
        smax = 0; tot = 0; big = 0
        for p in S:
            for v in range(n):
                z = h = 0
                for w in range(n):
                    if w == v: continue
                    K = key_of(p, v, w, n)
                    if isZ(K): z += 1
                    if Hp(K): h += 1
                smax = max(smax, h); tot += z * h
                if h >= 3: big += z * h
        out[f"M1 {name}: s*, Sum zh, Anteil h>=3"] = (smax, tot, str(Fr(big, tot)) if tot else "-")
    # M2
    def eff(K, eps):
        m, a, b = prof[K]
        return m >= 2 and a * b - m >= eps * q * (m - 1)
    for eps in (Fr(1, 4), Fr(1, 2)):
        share = Fr(sum(m - 1 for K, (m, a, b) in prof.items() if eff(K, eps)), J * d)
        out[f"M2 eps={eps}: Anteil eff. Ueberschuss"] = str(share)
    eps = Fr(1, 2); roles = Counter(); sε = 0
    for p in S:
        for v in range(n):
            sε = max(sε, sum(1 for w in range(n) if w != v and eff(key_of(p, v, w, n), eps)))
        for a_, b_ in itertools.combinations(range(n), 2):
            K = key_of(p, a_, b_, n)
            if prof[K][0] < 3: continue
            for c in range(n):
                if c in (a_, b_): continue
                X1, X2 = key_of(p, a_, c, n), key_of(p, b_, c, n)
                if eff(X1, eps) or eff(X2, eps): roles["E"] += 1
                elif prof[X1][0] >= 2 or prof[X2][0] >= 2: roles["L"] += 1
                else: roles["W"] += 1
    out["M2 eps=1/2: W/L/E, s_eps"] = (roles["W"], roles["L"], roles["E"], sε)
    # M3
    proj = [Counter(tuple(p[k] for k in range(n) if k != r) for p in S) for r in range(n)]
    def line_count(p, r): return proj[r][tuple(p[k] for k in range(n) if k != r)]
    def t(p): return sum(1 for r in range(n) if line_count(p, r) > 0)
    viol = 0; rhs_sum = 0; mult = Counter(); tcache = {}
    for (i, j, rest), pts in F.items():
        m = len(pts)
        if m < 3: continue
        A = {x for x, _ in pts}; Bp = {y for _, y in pts}; a, b = len(A), len(Bp)
        fixed = [k for k in range(n) if k not in (i, j)]
        def full(xi, xj):
            pt = [0] * n
            for k, val in zip(fixed, rest): pt[k] = val
            pt[i] = xi; pt[j] = xj; return tuple(pt)
        V = [(x, y) for x in range(q) if x not in A for y in range(q) if y not in Bp]
        Vset = set(V)
        W = 0
        for idx in range(len(fixed)):
            for val in range(q):
                if val == rest[idx]: continue
                r2 = list(rest); r2[idx] = val
                W += sum(1 for xy in F.get((i, j, tuple(r2)), []) if xy not in Vset)
        D = 0; Tsum = 0
        for xy in V:
            p = full(*xy)
            D += sum(max(line_count(p, r) - 1, 0) for r in range(n) if r not in (i, j))
            tp = tcache.get(p)
            if tp is None: tp = tcache[p] = t(p)
            Tsum += max(tp - 1, 0)
            if tp >= 2: mult[p] += 1
        rhs = q * (q - 1) - (q - a) * (q - b); rhs_sum += rhs
        if W + D + Tsum < rhs: viol += 1
    cells = sum(max(tcache[p] - 1, 0) for p in tcache)
    out["M3: Verletzungen, Sum rechte Seite, Verhaeltnis, Vielfachheiten"] = (
        viol, rhs_sum, str(Fr(rhs_sum, cells)) if cells else "-", dict(Counter(mult.values())))
    return out

def behrend(q):
    best = 0; sets = []
    for r in range(1, q + 1):
        found = []
        for A in itertools.combinations(range(q), r):
            As = set(A)
            if any((2 * a3 - a1) % q in As and (2 * a3 - a1) % q != a1
                   for a1 in A for a3 in A if a3 != a1):
                continue
            found.append(A)
        if not found: break
        best, sets = r, found
    A = sets[0]
    rho = 3 - Fr(3 * best, q)
    return best, len(sets), str(rho)

if __name__ == "__main__":
    base = sys.argv[1]
    for q, fn in ((4, "CA_340_4_6_4.txt"), (5, "CA_4250_5_7_5.txt")):
        for k, v in run(q, os.path.join(base, fn)).items(): print(k, ":", v)
        print()
    for q in (9, 11): print("M4 q =", q, "max|A|, Anzahl, rho:", behrend(q))
