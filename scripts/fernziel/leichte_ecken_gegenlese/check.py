#!/usr/bin/env python3
"""Begleitrechnung zu R3_TQ_GEGENLESE_LEICHTE_ECKEN_OPUS.md (nur Zaehlkerne und
Konstanten, keine Suche, keine Asymptotik).

Teil 1: Schritt 1 (Astra) -- je Punkt nur die b groessten Grade behalten;
        gestrichene Tripel <= min(s^2/(2b), aJ) <= s*sqrt(aJ/(2b)); J <= q^2 ab q = 4.
Teil 2: Schritte 2-3 an Spielzeugmengen: geradeneinfache S in [q]^n, Gruppen
        Y(G,k) mit hoechstens b Mittelpunkten je Endpunkt, zyklische Pfeile vom
        Grad D. Geprueft: Ein-/Ausgrad = D, verschiedene Endniveaus je Flaeche,
        x_i != y_i, z_j != y_j, x,z in derselben ij-Flaeche, Faser <= b*D,
        K <= b*D*2*sum_{m_B>=2} m_B, Untergrenze (4), sum d' <= 2*sum_{m>=2} m.
Teil 3: Schritt 4 -- (6) mit exakten Aufrundungen gegen 14 t; Sternfall gegen
        8 sqrt(h/q).
Teil 4: Injektion (P,k,l) -> (F,F',k,l) in D_2 an Zufallslagen.
NEG=1: Negativkontrolle, muss mit Exit 1 enden."""
import itertools, math, os, random, sys
from fractions import Fraction

NEG = os.environ.get("NEG") == "1"
random.seed(20261216)
ok = True
nerr = 0
PART = "T1"
perpart = {}


def chk(c, msg):
    global ok, nerr
    if not c:
        ok = False
        nerr += 1
        perpart[PART] = perpart.get(PART, 0) + 1
        if nerr <= 40:
            print("FEHLER:", msg)


# ---------- Teil 1: Schritt 1 ----------
viol = 0
trials = 20000
for _ in range(trials):
    nk = random.randint(1, 12)
    d = [random.randint(0, 10) for _ in range(nk)]
    b = random.randint(1, 6)
    a = random.randint(1, 5)
    J = random.randint(1, 40)
    s = sum(d)
    # NEG: die b kleinsten statt der b groessten Grade behalten (falsche Auswahl)
    srt = sorted(d, reverse=not NEG)
    kept, gone = srt[:b], srt[b:]
    # gestrichene Tripel: hoechstens C(d,2) je gestrichenem Mittelpunkt,
    # zugleich hoechstens a*J an y insgesamt (r <= a je (P,y), J Flaechen)
    lost = min(sum(x * (x - 1) // 2 for x in gone), a * J)
    bound_sq = Fraction(s * s, 2 * b)
    if gone:
        chk(max(gone) * (b + 1) <= s, "gestrichener Grad > s/(b+1)")
    chk(lost <= bound_sq, f"Schritt 1: {lost} > s^2/(2b) = {bound_sq}")
    # Minimum <= geometrisches Mittel
    chk(lost * lost <= Fraction(s * s * a * J, 2 * b),
        "Minimum > geometrisches Mittel s*sqrt(aJ/(2b))")
print(f"T1 Schritt 1: {trials} Zufallsfaelle geprueft")
for q in range(2, 12):
    J = (q + 2) * (q + 1) // 2
    print(f"   q={q}: J={J}, q^2={q*q}, J<=q^2: {J <= q*q}")
    if q >= 4:
        chk(J <= q * q, f"J > q^2 bei q={q}")

# ---------- Teil 2: Schritte 2-3 an Spielzeugmengen ----------
PART = "T2"


def line_simple_set(q, n, dens, simple=True):
    pts = list(itertools.product(range(q), repeat=n))
    random.shuffle(pts)
    S = []
    lines = set()
    for p in pts:
        if random.random() > dens:
            continue
        keys = [(c, p[:c] + p[c + 1:]) for c in range(n)]
        if simple and any(kk in lines for kk in keys):
            continue
        S.append(p)
        for kk in keys:
            lines.add(kk)
    return S


def flat_key(p, a, b):
    # 2-Flaeche mit freien Richtungen a<b durch p
    return (a, b, tuple(p[c] for c in range(len(p)) if c not in (a, b)))


def run_toy(q, n, b, D, dens, simple=True, cheat_b=False):
    S = line_simple_set(q, n, dens, simple)
    Sset = set(S)
    flats = {}
    for p in S:
        for a, c in itertools.combinations(range(n), 2):
            flats.setdefault(flat_key(p, a, c), []).append(p)
    # Mittelpunkte je Punkt: hoechstens b (Schritt 1); cheat_b verletzt das
    cent = {}
    for p in S:
        nb = n if cheat_b else b
        cent[p] = set(random.sample(range(n), min(nb, n)))
    # Gruppen (G,k): G || {i,k}, Y = Punkte von G mit k in cent und Muenzwurf
    groups = {}
    for key, P in flats.items():
        a, c, _ = key
        for k in (a, c):
            Y = [p for p in P if k in cent[p] and random.random() < 0.85]
            if len(Y) >= D + 1:
                random.shuffle(Y)
                groups[(key, k)] = Y
    # Pfeile
    out = {}  # (y,k) -> list of (x, i)
    indeg = {}
    outdeg = {}
    for (key, k), Y in groups.items():
        a, c, _ = key
        i = c if k == a else a
        m = len(Y)
        for idx, y in enumerate(Y):
            for t in range(1, D + 1):
                x = Y[(idx + t) % m]
                out.setdefault((y, k), []).append((x, i))
                outdeg[(key, k, y)] = outdeg.get((key, k, y), 0) + 1
                indeg[(key, k, x)] = indeg.get((key, k, x), 0) + 1
    for (key, k), Y in groups.items():
        for y in Y:
            chk(outdeg[(key, k, y)] == D and indeg[(key, k, y)] == D,
                "Ein-/Ausgrad != D")
    # d' und Summe
    dprime = {}
    for (key, k), Y in groups.items():
        for y in Y:
            dprime[(y, k)] = dprime.get((y, k), 0) + 1
    sum_d = sum(dprime.values())
    sum_d2 = sum(v * v for v in dprime.values())
    sum_m2 = sum(len(P) for P in flats.values() if len(P) >= 2)
    chk(sum_d <= 2 * sum_m2, "sum d' > 2 sum m")
    R = sum(len(P) - 1 for P in flats.values())  # nur Flaechen mit Punkten
    # Schritt 3
    K = 0
    fiber = {}
    level_ok = True
    for (y, k), arrows in out.items():
        # Endniveaus je Gruppe verschieden
        bygrp = {}
        for (x, i) in arrows:
            bygrp.setdefault(i, []).append(x[k])
            if x[k] == y[k] or x[i] == y[i]:
                level_ok = False
        for i, lv in bygrp.items():
            if len(set(lv)) != len(lv):
                level_ok = False
        for (x, i), (z, j) in itertools.permutations(arrows, 2):
            if x[k] != z[k]:
                continue
            K += 1
            chk(i != j, "gleiches Niveau in derselben Gruppe")
            chk(z[j] != y[j] and x[j] == y[j] and z[i] == y[i],
                "z_j != y_j verletzt")
            a, c = min(i, j), max(i, j)
            chk(flat_key(x, a, c) == flat_key(z, a, c) and x != z,
                "x,z nicht in derselben ij-Flaeche")
            fk = (flat_key(x, a, c), x, i)
            fiber[fk] = fiber.get(fk, 0) + 1
    chk(level_ok, "Endniveaus nicht verschieden / x_i == y_i")
    maxfib = max(fiber.values()) if fiber else 0
    chk(maxfib <= b * D, f"Faser {maxfib} > bD = {b*D}")
    chk(K <= b * D * 2 * sum_m2, f"K = {K} > bD*2*sum m = {b*D*2*sum_m2}")
    lower = Fraction(D * D, q - 1) * sum_d2 - D * sum_d
    chk(K >= lower, f"(4) verletzt: K = {K} < {lower}")
    return len(S), len(groups), K, maxfib, b * D, R


cfgs = [(5, 4, 1, 1), (5, 4, 2, 1), (5, 4, 2, 2), (5, 5, 1, 2),
        (7, 4, 2, 2), (7, 4, 3, 3), (6, 5, 2, 3), (4, 5, 3, 1)]
for (q, n, b, D) in cfgs:
    for rep in range(3):
        if NEG:
            # Negativkontrolle: b-Kappe verletzt (alle Richtungen als Mittelpunkt)
            res = run_toy(q, n, b, D, 0.9, simple=True, cheat_b=True)
        else:
            res = run_toy(q, n, b, D, 0.9)
        print(f"T2 q={q} n={n} b={b} D={D} rep={rep}: |S|={res[0]} Gruppen={res[1]} "
              f"K={res[2]} Faser max={res[3]} (<= bD={res[4]})")
if NEG:
    # Negativkontrolle 2: ohne Geradeneinfachheit
    PART = "T2-ohne-Geradeneinfachheit"
    run_toy(5, 4, 2, 2, 0.5, simple=False)

# ---------- Teil 3: Schritt 4, Konstante ----------
PART = "T3"
worst = 0.0
worst_at = None
for a in list(range(1, 60)) + [100, 1000, 10**4, 10**6]:
    for e in range(1, 401):
        t = e / 400.0  # t in (0,1]
        hq = t ** 4 / a  # h/q
        b = math.ceil(a / t ** 2)
        Dd = math.ceil((1 + b) / t)
        w = 1.0  # Lieferung: w <= 1; mit w <= 1/3 + o(1) sinkt der Wert
        f = 4 * math.sqrt(a / b) + 2 * w * hq * Dd + 2 * (1 + b) / Dd
        chk(Dd <= 4 * a / t ** 3 + 1e-9, f"D > 4a/t^3 bei a={a}, t={t}")
        r = f / t
        if r > worst:
            worst, worst_at = r, (a, t)
const = 8.0 if NEG else 14.0
chk(worst <= const, f"(6)/t = {worst:.4f} > {const}")
print(f"T3 (6)/t max = {worst:.4f} bei a={worst_at[0]}, t={worst_at[1]} "
      f"(Schranke 14; w = 1)")
# Sternfall b = 1, D = ceil(sqrt(q/h))
worst_s = 0.0
for e in range(1, 4001):
    hq = (e / 4000.0)  # h/q in (0,1]
    Dd = math.ceil(math.sqrt(1 / hq))
    f = 2 * 1.0 * hq * Dd + 4 / Dd
    worst_s = max(worst_s, f / math.sqrt(hq))
chk(worst_s <= 8.0, f"Sternfall {worst_s} > 8")
print(f"T3 Stern: max f/sqrt(h/q) = {worst_s:.4f} (Schranke 8; w = 1)")

# ---------- Teil 4: Injektion A_alpha <= |D_2| ----------
PART = "T4"
for rep in range(200):
    q, m = random.choice([(3, 3), (4, 3), (3, 4), (5, 3)])
    V = set(p for p in itertools.product(range(q), repeat=m)
            if random.random() < 0.25)
    images = set()
    D2 = set()
    for F in V:
        for G in V:
            diff = [c for c in range(m) if F[c] != G[c]]
            if len(diff) == 2:
                k, l = diff
                D2.add((F, G, k, l))
                D2.add((F, G, l, k))
    cnt = 0
    for P in itertools.product(range(q), repeat=m):
        # V-Nachbarn von P: (F, k) mit F in V, F weicht genau in k ab
        nb = []
        for k in range(m):
            for v in range(q):
                if v != P[k]:
                    F = P[:k] + (v,) + P[k + 1:]
                    if F in V:
                        nb.append((F, k))
        for (F, k), (G, l) in itertools.permutations(nb, 2):
            if k == l and not NEG:
                continue  # Paare derselben Aussenrichtung (Gemini K5)
            img = (F, G, k, l)
            chk(img in D2, "Bild nicht in D_2")
            # Rueckweg: P aus F durch Ersetzen des k-Wertes durch den von G
            back = F[:k] + (G[k],) + F[k + 1:]
            chk(back == P, "Rueckweg liefert nicht P")
            chk(img not in images, "Injektion verletzt")
            images.add(img)
            cnt += 1
    chk(cnt == len(D2), f"Abstand-2-Teil: {cnt} != |D_2| = {len(D2)}")
print("T4 Injektion: 200 Zufallslagen, Bild = D_2 exakt (Bijektion auf Abstand 2)")

print("FEHLERZAHL:", nerr, "je Teil:", sorted(perpart.items()))
if ok:
    print("ALL CHECKS PASSED")
    sys.exit(0)
print("CHECKS FAILED")
sys.exit(1)
