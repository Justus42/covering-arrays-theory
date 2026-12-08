"""Abnahme Auftraege M (Q2 Fall b mit Rest) und N (D3'/D4') -- eigener Pruefcode, Claude 09.12.2026.

Unabhaengig von den Lieferungen geschrieben. Prueft an konkreten lochfreien 3-Schnitten:
  M: M1 (6k - nzh = D + L + zh), M2a je Ebene, M2b ((q-1) nzh <= 3qk + Z_C), Zeuge C_* (nzh = 6k).
  N: N1b (exakt), N1c, N1d, N1e, N1f stets; N1g (sigma=0, 3/4) und N1h unter ihren Voraussetzungen;
     bei q >= 4592: D3' (rho >= 1 - 12/q) und fuer gute Schnitte D4' (i)-(iii) samt N3d, N4a/b/c.
  Konstanten: M (geschlossene Form, float) und N (Simpson, float) gegen die gelieferten Tabellen;
  dazu eine ungepruefte Vorschau der Kombination M+N.
"""
import math, random
from fractions import Fraction as Fr
from itertools import combinations
from collections import defaultdict

def analyse(q, S):
    S = set(S)
    k = len(S) - q
    m = defaultdict(int)
    nb = defaultdict(set)              # Nachbarn im tripartiten Graphen, Knoten = (Klasse, Wert)
    for p in S:
        nodes = [(i, p[i]) for i in range(3)]
        for v in nodes:
            m[v] += 1
        for v, w in combinations(nodes, 2):
            nb[v].add(w); nb[w].add(v)
    assert len(m) == 3 * q, "nicht lochfrei"
    deg = {}
    for v in m:
        o = [j for j in range(3) if j != v[0]]
        deg[v] = tuple(sum(1 for w in nb[v] if w[0] == j) for j in o)
    X = sum(a * b - m[v] for v, (a, b) in deg.items())
    # T: Aussenpunkte, deren drei Projektionen alle belegt sind
    tri = 0
    Zy = {y: {w[1] for w in nb[(1, y)] if w[0] == 2} for y in range(q)}
    for x in range(q):
        vx = (0, x)
        ys = [w[1] for w in nb[vx] if w[0] == 1]
        zx = {w[1] for w in nb[vx] if w[0] == 2}
        for y in ys:
            zy = Zy[y]
            tri += len(zx & zy) if len(zx) < len(zy) else len(zy & zx)
    T = tri - len(S)
    assert T >= 0
    rho = Fr(3 * q * k - X, q * k) + Fr(3 * T, (q + 2) * k) if k else None
    return dict(q=q, S=S, k=k, m=m, nb=nb, deg=deg, X=X, T=T, rho=rho, s=len(S))

def cherries(d, Hpred):
    m, q = d["m"], d["q"]
    zh = nzh = 0; Lc = 0
    for p in d["S"]:
        act = [(i, p[i]) for i in range(3) if m[(i, p[i])] >= 2]
        j = len(act)
        if j in (1, 2): Lc += 1
        for v, w in combinations(act, 2):
            if (m[v] == 2 and Hpred(w)) or (m[w] == 2 and Hpred(v)): zh += 1
            else: nzh += 1
    return zh, nzh, Lc

def check_M(d):
    q, k, m, deg, X = d["q"], d["k"], d["m"], d["deg"], d["X"]
    if k == 0: return None
    Hq = lambda v: 4 * min(deg[v]) >= 3 * q
    zh, nzh, Lc = cherries(d, Hq)
    D = sum(m[v] - 2 for v in m if m[v] >= 2)
    assert 6 * k - nzh == D + Lc + zh, "M1"
    for v in m:
        if m[v] >= 2:
            a, b = deg[v]
            assert a * b - m[v] <= (q + 1) * (m[v] - 2) + 2, "M2a"
    Z = 3 * q * k - X
    assert (q - 1) * nzh <= 3 * q * k + Z, "M2b"
    R = max(Fr(0), Fr(Z - (q - 4) * k, q - 1))
    assert nzh <= 4 * k + R and nzh <= 6 * k
    return zh, nzh, Z, R

def check_N1(d, h):
    q, k, m, nb, deg, X, s = d["q"], d["k"], d["m"], d["nb"], d["deg"], d["X"], d["s"]
    assert all(max(ab) <= h for ab in deg.values())
    A = {v for v in m if 8 * min(deg[v]) >= h}
    H = {v for v in m if 4 * min(deg[v]) >= 3 * h}
    M = A - H; B = set(m) - A
    rA = max([sum(1 for v in A if v[0] == i) for i in range(3)])
    rH = max([sum(1 for v in H if v[0] == i) for i in range(3)])
    cnt = defaultdict(int)
    for p in d["S"]:
        cnt[sum(1 for i in range(3) if (i, p[i]) in A)] += 1
    edges = {(v, w) for v in m for w in nb[v] if v < w}
    EAA = sum(1 for v, w in edges if v in A and w in A)
    EHH = sum(1 for v, w in edges if v in H and w in H)
    EAB = sum(1 for v, w in edges if (v in A) != (w in A))
    R = 2 * (cnt[1] + cnt[2]) - EAB
    assert R >= 0
    assert sum(sum(deg[v]) for v in A) == 2 * (cnt[1] + cnt[2]) - R + 2 * EAA, "N1b"
    DM = sum(sum(deg[v]) for v in M)
    FH = sum(Fr(h, 2) * sum(deg[v]) - deg[v][0] * deg[v][1] for v in H)
    FM = sum(Fr(h, 2) * sum(deg[v]) - deg[v][0] * deg[v][1] for v in M)
    BA = sum(len(nb[v] & A) ** 2 for v in B)
    BH = sum(len(nb[v] & H) ** 2 for v in B)
    assert sum(deg[v][0] * deg[v][1] for v in B) <= BA + Fr(h, 8) * (6 * cnt[0] + R), "N1c"
    assert FM >= Fr(h, 14) * DM, "F_M"
    assert BA <= BH + (2 * rA + 2 * rH) * DM, "B_A"
    assert h * (EAA - EHH) <= 8 * rA * DM, "N1d"
    assert BH <= 4 * rH * s and EHH <= 3 * rH * rH, "N1e"
    rest = Fr(h, 4) * cnt[0] + Fr(3 * h, 8) * R + h * cnt[3]
    assert X <= h * s + h * EAA + BA - 3 * s - FH - FM - rest, "N1f"
    CA = 10 * rA + 2 * rH
    used = []
    for sig in (Fr(0), Fr(3, 4)):
        if h >= 14 * CA / (1 - sig):
            L = FH + sig * FM + rest
            assert X <= h * s + h * EHH + BH - 3 * s - L, "N1g"
            used.append(str(sig))
    if h >= 56 * CA:
        L = FH + Fr(3, 4) * FM + rest
        PH = sum(deg[v][0] * deg[v][1] for v in H)
        assert X <= PH + BH - 3 * s + Fr(28, 3) * L, "N1h"
        used.append("h")
    return dict(H=H, rA=rA, rH=rH, used=used)

def check_D4p(d):
    """D3' und D4' bei q >= 4592; fuer gute Schnitte (u <= 1/27) die Rollenaussagen und N4."""
    q, k, m, deg, rho = d["q"], d["k"], d["m"], d["deg"], d["rho"]
    U = Fr(1, 27)
    assert rho >= 1 - Fr(12, q), "D3'"
    eps = max(rho - 1, Fr(1, q * q))
    u = eps + Fr(16, q)
    if u > U: return "nicht gut"
    x = Fr(k, q)
    assert 1 - u <= x <= 1 / (1 - u), "N3a"
    info = check_N1(d, q)
    H = sorted(info["H"])
    assert len(H) == 2 and H[0][0] != H[1][0], "zwei H"
    f = 1 - x + u * x
    Dst = sum(2 * q - sum(deg[v]) for v in H)
    assert Dst <= Fr(9, 4) * f * q - 2, "N3d"
    cl = {v[0] for v in H}; Lc = ({0, 1, 2} - cl).pop()
    rest = [sum(m[w] - 1 for w in m if w[0] == v[0] and w != v) for v in H]
    assert max(rest) <= q * u * (Fr(7, 2) - Fr(9, 4) * u), "beta2"
    vX, vY = H
    pts = defaultdict(list)
    for p in d["S"]: pts[p[Lc]].append(p)
    strc = 0
    for z, P in pts.items():
        if len(P) != 2: continue
        inX = [p[vX[0]] == vX[1] for p in P]; inY = [p[vY[0]] == vY[1] for p in P]
        if (inX[0] and not inY[0] and inY[1] and not inX[1]) or (inX[1] and not inY[1] and inY[0] and not inX[0]):
            strc += 1
    assert strc >= q * (1 - u * (6 - Fr(9, 2) * u)), "beta3"
    Hq = lambda v: 4 * min(deg[v]) >= 3 * q
    zh, nzh, _ = cherries(d, Hq)
    assert zh - nzh >= q * (2 - 54 * u + Fr(81, 2) * u * u) - 2, "N4b"
    th = Fr(27, 2) - Fr(81, 2) * u - Fr(23, 2) / (1 - u)
    assert zh - nzh >= th * k - 2, "N4c"
    return (str(rho), max(rest), strc, zh, nzh)

rng = random.Random(9122026)
def rand_holefree(q, extra):
    P = [list(range(q)) for _ in range(3)]
    for p in P: rng.shuffle(p)
    S = {(P[0][a], P[1][a], P[2][a]) for a in range(q)}
    while len(S) < q + extra:
        S.add(tuple(rng.randrange(q) for _ in range(3)))
    return S

def S2(q): return {(0, b, b) for b in range(1, q)} | {(a, 0, (a + 1) % q) for a in range(1, q)}
def S3(q): return {(0, b, b) for b in range(q)} | {(a, 0, a) for a in range(1, q)}
def K2(q): return {(a, b, (-a - b) % q) for a in range(q) for b in range(q)}
def Cst(q): return {(a, a, a) for a in range(q)} | {(a, (a + 1) % q, (a + 2) % q) for a in range(q)}

print("== Klein: M und N1 (h = min(q,k+1) und h = q) ==")
nM = nN = 0; witness = []
for q in range(3, 10):
    fam = [("S2", S2(q)), ("S3", S3(q)), ("K2", K2(q)), ("C*", Cst(q))]
    for _ in range(60):
        fam.append(("zuf", rand_holefree(q, rng.randrange(0, q * q))))
    for name, S in fam:
        d = analyse(q, S)
        r = check_M(d)
        if r is None: continue
        nM += 1
        if name == "C*":
            assert r[1] == 6 * d["k"]; witness.append((q, r[1], 6 * d["k"], str(r[3])))
        if name == "K2" and q == 4: witness.append(("K2 q=4", r[1], 4 * d["k"], str(r[3])))
        for h in {min(q, d["k"] + 1), q}:
            check_N1(d, h); nN += 1
print("M-Pruefungen:", nM, " N1-Pruefungen:", nN)
print("Zeugen (q, nzh, Schranke, R):", witness)

print("\n== Gross: D3', D4', N1g/N1h, N4 (q >= 4592) ==")
for q in (4592, 5003, 7919):
    base = {"S2": S2(q), "S3": S3(q)}
    for name, S in list(base.items()):
        for r in (1, q // 300, q // 60):
            base[f"{name}+{r}zuf"] = S | {tuple(rng.randrange(q) for _ in range(3)) for _ in range(r)}
        # Zusatzpunkte konzentriert: in der starken Ebene x=0 und auf der Geraden x=0,y=0
        base[f"{name}+Ebene"] = S | {(0, rng.randrange(q), rng.randrange(q)) for _ in range(q // 100)}
        base[f"{name}+Gerade"] = S | {(0, 0, rng.randrange(q)) for _ in range(q // 100)}
    for name, S in base.items():
        d = analyse(q, S)
        check_M(d)
        if q // 2 <= d["k"] <= 13 * q // 4:
            check_N1(d, min(q, d["k"] + 1))
        res = check_D4p(d)
        print(q, name, "k", d["k"], "rho", float(d["rho"]), "->", res if res == "nicht gut" else res[1:])

print("\n== Konstanten ==")
def simpson(fn, a, b, n=200000):
    hh = (b - a) / n; t = fn(a) + fn(b)
    for i in range(1, n): t += (4 if i % 2 else 2) * fn(a + i * hh)
    return t * hh / 3
def cQ(a, Q): return (1 - 1 / Q) / (1 / 3 - a / 6 + 3 / Q)
def cEx(a, Q): return (1 - 1 / Q) / ((1 / 3 - a / 6) * (1 + 3 / Q + 2 / Q ** 2) + (Q + 1) / Q ** 3)
def trunc(x, n=6): return math.floor(x * 10 ** n) / 10 ** n

# M: theta alt, Faktor 4 mit Restabsorption
thM = lambda u: (2 - 84 * u) / (1 + 2 * u)
def aM(Q):
    U = 0.01
    if Q is None: dl = e = H = 0.0; al = 1.0
    else:
        dl = 20 / math.isqrt(int(Q)) + 300 / Q; e = 10 / math.isqrt(int(Q)) + 250 / Q
        H = 4 / (Q - 1) + (6 + 200 / 99) / Q; al = Q / (Q - 1)
    I = simpson(lambda u: thM(u) / (4 + thM(u)), dl, U)
    A = simpson(lambda u: 1 / (4 + thM(u)), dl, U)
    return (I - H * A) / (1 + al * A) - e
print("M:", [(Q, trunc(cQ(aM(Q), Q) if Q else 1 / (1 / 3 - aM(None) / 6))) for Q in (34_500_000, 10 ** 8, 10 ** 9, 10 ** 10, None)])
print("M: c(34 000 000) > 3 ?", cQ(aM(34_000_000), 34_000_000) > 3)

# N: theta neu, Faktor 6
U = 1 / 27
thN = lambda u: 27 / 2 - 81 * u / 2 - 23 / (2 * (1 - u))
IN = simpson(lambda u: thN(u) / (6 + thN(u)), 0, U)
print("N: Int_0^{1/27} g =", IN, " (geliefert I_- = 0.005229991895, muss darunter liegen)")
aN = lambda Q: IN - (16 + 27 * U / 20) / Q
print("N:", [(Q, trunc(cQ(aN(Q), Q)), trunc(cEx(aN(Q), Q))) for Q in (10 ** 4, 10 ** 5, 10 ** 6, 10 ** 8)], "Grenze", trunc(1 / (1 / 3 - IN / 6)))
print("N: kleinste Schwelle c>3: grob", next(Q for Q in range(4592, 10 ** 5) if cQ(aN(Q), Q) > 3),
      " exakter Nenner", next(Q for Q in range(4592, 10 ** 5) if cEx(aN(Q), Q) > 3))

# Vorschau (UNGEPRUEFT): M-Restabsorption mit N-Koeffizient und D3'/D4'
def aMN(Q):
    if Q is None: dl = e = H = 0.0; al = 1.0
    else:
        dl = 16 / Q; e = 12 / Q; al = Q / (Q - 1)
        H = 4 / (Q - 1) + (6 + 2 / (1 - U)) / Q
    I = simpson(lambda u: thN(u) / (4 + thN(u)), dl, U)
    A = simpson(lambda u: 1 / (4 + thN(u)), dl, U)
    return (I - H * A) / (1 + al * A) - e
print("Vorschau M+N:", [(Q, trunc(cEx(aMN(Q), Q))) for Q in (10 ** 4, 10 ** 5, 10 ** 6)], "Grenze", trunc(1 / (1 / 3 - aMN(None) / 6)))
