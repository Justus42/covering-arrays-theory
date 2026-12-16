#!/usr/bin/env python3
"""Rechenkontrolle zu R3_TQ_EINKARTE_FABLE.md (nur Zaehlkerne, keine Suche).
Teil 1: Lemma G2 (Schnittstruktur) erschoepfend fuer n = 4, 5, 6 Richtungen.
Teil 2: Ungleichung M1 (Hoelder) an Zufallsdaten, exakt in Bruechen/Ganzzahlen.
Teil 3: Abbildung (y, y') -> (F, F', k, l) aus Satz E1 an gepflanzten Mengen.
Teil 4: Abschlusslemma E3 erschoepfend fuer kleine Hamming-Graphen.
NEG=1: Negativkontrolle, muss mit Exit 1 enden."""
import itertools, os, random, sys
from fractions import Fraction
NEG = os.environ.get("NEG") == "1"
random.seed(20261216)
ok = True
def chk(c, msg):
    global ok
    if not c:
        ok = False
        print("FEHLER:", msg)

# ---------- Teil 1: Lemma G2 ----------
def bip_spanning(n, E):
    # vollstaendig bipartit auf allen n Ecken, beide Seiten nicht leer
    if not E: return False
    a, c = min(E)
    A = {v for v in range(n) if (min(v, c), max(v, c)) in E}
    B = set(range(n)) - A
    if not A or not B: return False
    want = {(min(u, v), max(u, v)) for u in A for v in B}
    return want == E
for n in (4, 5, 6):
    pairs = list(itertools.combinations(range(n), 2))
    trip = list(itertools.combinations(range(n), 3))
    eq = bad = 0
    for mask in range(1 << len(pairs)):
        E = {p for b, p in enumerate(pairs) if mask >> b & 1}
        # groesstes Tripelsystem: ein Tripel je 3-Menge mit mindestens 2 Kanten
        T = sum(1 for (a, b, c) in trip
                if ((a, b) in E) + ((a, c) in E) + ((b, c) in E) >= 2)
        lhs, rhs = 2 * T, (n - 2) * len(E)
        if NEG: rhs -= 1 if E else 0
        if lhs > rhs: bad += 1
        if lhs == rhs and E:
            eq += 1
            chk(bip_spanning(n, E), f"G2 Gleichheit ohne Schnitt n={n} E={sorted(E)}")
        if E and bip_spanning(n, E):
            chk(lhs == (n - 2) * len(E), f"G2 Schnitt ohne Gleichheit n={n}")
    chk(bad == 0, f"G2 verletzt n={n}: {bad}")
    print(f"T1 n={n} Graphen={1 << len(pairs)} Verletzungen={bad} Gleichheitsfaelle={eq} (= Schnitte {2 ** (n - 1) - 1})")
    chk(eq == 2 ** (n - 1) - 1, "Zahl der Schnitte")

# ---------- Teil 2: sum e*d >= 2 (sum e)^2 / sum d bei e <= C(d,2) ----------
viol = 0
for _ in range(20000):
    m = random.randint(1, 12)
    d = [random.randint(0, 40) for _ in range(m)]
    e = [random.randint(0, x * (x - 1) // 2) for x in d]
    if sum(d) == 0: continue
    lhs = sum(a * b for a, b in zip(e, d)) * sum(d)
    rhs = 2 * sum(e) ** 2
    if NEG: rhs *= 3
    if lhs < rhs: viol += 1
chk(viol == 0, f"M1-Ungleichung verletzt: {viol}")
print(f"T2 Stichproben=20000 Verletzungen={viol}")

# ---------- Teil 3: Zeugenabbildung von Satz E1 ----------
# Raum [q]^n, Richtungen i=0, j=1, k=2, l=3, Rest fest. Eine V-Flaeche wird nur
# ueber ihre Lage (Werte der Koordinaten ausser i, j) gefuehrt.
def planted(q, n, nflats, seed):
    rnd = random.Random(seed)
    base = [rnd.randrange(q) for _ in range(n)]
    k, l = 2, 3
    # Partielle Permutation von V-Lagen in der (k,l)-Ebene durch base
    ks = rnd.sample(range(q), nflats); ls = rnd.sample(range(q), nflats)
    V = [(ks[t], ls[t]) for t in range(nflats)]
    # gewaehlte Punkte: je Flaeche F_t und Schicht c != kappa_t ein Punkt ueber (alpha, beta)
    chosen = {}                      # (t, c) -> (alpha, beta)
    usedl = set()                    # (alpha, beta, c): geradeneinfach laengs l
    for t in range(nflats):
        used = set()
        for c in range(q):
            if c == V[t][0]: continue
            while True:
                ab = (rnd.randrange(q), rnd.randrange(q))
                if ab not in used and (NEG or ab + (c,) not in usedl): break
            used.add(ab); usedl.add(ab + (c,)); chosen[(t, c)] = ab   # used: geradeneinfach laengs k
    return V, chosen
tot = 0; maxfib = 0
for seed in range(1, 41):
    q = random.choice((5, 7, 8)); nfl = random.randint(2, q)
    V, chosen = planted(q, 6, nfl, seed)
    # kl-Flaechen: Punkte mit gleichem (alpha, beta); Koordinaten (c, lambda_t)
    byab = {}
    for (t, c), ab in chosen.items():
        byab.setdefault(ab, []).append((t, c))
    fib = {}
    for ab, pts in byab.items():
        for (t, c), (t2, c2) in itertools.permutations(pts, 2):
            # y = (ab, c, lam_t), y' = (ab, c2, lam_t2); beide Zentrum k, Paar ij
            dl = V[t2][1] - V[t][1]; dk = V[t2][0] - V[t][0]
            chk(dl != 0 and dk != 0, "E1: Differenz nicht in beiden Koordinaten")
            chk(c != c2, "E1: zwei Punkte auf einer l-Geraden")
            fib[(t, t2)] = fib.get((t, t2), 0) + 1
            tot += 1
    for key, f in fib.items():
        maxfib = max(maxfib, f)
        chk(f <= q - 1, f"E1: Faser {f} > q-1")
print(f"T3 Laeufe=40 Zeugenpaare={tot} groesste Faser={maxfib}")

# ---------- Teil 4: Abschlusslemma E3 ----------
# H(m, q): alle nichtleeren Codes mit Mindestabstand >= 2, bei denen jeder Nachbar
# der Menge auf jeder seiner m Geraden einen Codepunkt hat, haben q^(m-1) Punkte.
def closure_check(q, m):
    pts = list(itertools.product(range(q), repeat=m))
    idx = {p: a for a, p in enumerate(pts)}
    lines = []
    for p in pts:
        for d in range(m):
            if p[d] == 0:
                lines.append([idx[p[:d] + (x,) + p[d + 1:]] for x in range(q)])
    through = [[] for _ in pts]
    for li, L in enumerate(lines):
        for a in L: through[a].append(li)
    occ = [0] * len(lines); sel = []
    res = [0, 0]
    def leaf():
        if not sel: return
        res[0] += 1
        chosen = set(sel)
        for a in range(len(pts)):
            if a in chosen: continue
            o = [occ[li] for li in through[a]]
            if any(o) and not all(o): return
        res[1] += 1
        chk(len(sel) == q ** (m - 1) or NEG, f"E3: |V|={len(sel)} bei q={q}, m={m}")
        if NEG: chk(False, "Negativkontrolle E3")
    def rec(a):
        if a == len(pts): leaf(); return
        rec(a + 1)
        if all(occ[li] == 0 for li in through[a]):     # Mindestabstand >= 2
            for li in through[a]: occ[li] = 1
            sel.append(a); rec(a + 1); sel.pop()
            for li in through[a]: occ[li] = 0
    rec(0)
    return res[0], res[1]
for (q, m) in ((2, 3), (2, 4), (3, 2), (3, 3), (4, 2)):
    cnt, good = closure_check(q, m)
    print(f"T4 q={q} m={m} Codes mit Abstand>=2: {cnt}, davon abgeschlossen: {good} (alle mit q^(m-1) Punkten)")

print("ALL CHECKS PASSED" if ok else "CHECKS FAILED")
sys.exit(0 if ok else 1)
