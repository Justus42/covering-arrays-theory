#!/usr/bin/env python3
"""Begleitrechnung zu docs/fernziel/R3_TQ_GEGENLESE_256_264_OPUS.md.

Nur Zaehlkerne, kleine Modelle und Konstanten. Keine Suche, keine Asymptotik.

T1  Nr. 256: lineares Modell ueber F_p^2 (q = p^2, b = h = p).
    p = 3 vollstaendig (59049 Punkte): Geradeneinfachheit, Flaechengroessen
    je Typ, K exakt, Faser je (B,x,i) genau bD, je z genau b, Kollisionen
    nur in derselben Blattklasse, R_X exakt, (4) und (5), rechte Seite
    S_RHS von Nr. 257 (= 2K im Modell), Identitaet Nr. 261.
    p = 5, 7 lokal an Zufallspunkten: Faser und Kollisionsmuster.
T2  Nr. 257/258: Parameterungleichungen (2whD <= wq/4, D < h ab h >= sqrt q,
    D >= (1+eta/2)h im Bereich von Nr. 258 (3), sobald h >= 2/eta).
T3  Nr. 259/260: Cauchy-Kern von Behauptung 2 (1) an Zufallsmengen;
    Zerlegung S_H + S_notH an Spielzeugdaten.
T4  Nr. 262: Pruefsummen-Beispiel. p = 2 vollstaendig, p = 3 ueber P
    vollstaendig und S_0 stichprobenweise; K exakt; Pfeilwahrscheinlichkeit
    D/(r-1) exakt; Identitaet Nr. 261.
T5  Nr. 263: Konstantenkette, Ungleichung d(d-1)/(r-1) >= d^2/r - d/(r-1),
    Cauchy-Kette fuer E Z an Zufallsdaten, Faecherzahl (q-1)(q+1) < q^2.
T6  Nr. 264: leere Schnittgerade, q-2h gemeinsame l-Werte, verschiedene
    Punkte, an Zufallsflaechen.
NEG=1: Negativkontrolle, muss mit Exit 1 enden.
"""
import itertools, math, os, random, sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr

NEG = os.environ.get("NEG") == "1"
random.seed(20261216)
nerr = 0
PART = "T1"
perpart = Counter()


def chk(c, msg):
    global nerr
    if not c:
        nerr += 1
        perpart[PART] += 1
        if nerr <= 30:
            print("FEHLER:", PART, msg)


# ------------------------------------------------------------------
# Koerper F_{p^2} als Paare (a,b) = a + b*th
# ------------------------------------------------------------------
def make_fq(p):
    if p == 2:
        def mul(x, y):  # th^2 = th + 1
            a, b = x; c, d = y
            return ((a * c + b * d) % 2, (a * d + b * c + b * d) % 2)
    else:
        n = next(r for r in range(2, p) if pow(r, (p - 1) // 2, p) == p - 1)
        def mul(x, y):  # th^2 = n
            a, b = x; c, d = y
            return ((a * c + n * b * d) % p, (a * d + b * c) % p)
    els = [(a, b) for a in range(p) for b in range(p)]
    add = lambda x, y: ((x[0] + y[0]) % p, (x[1] + y[1]) % p)
    sub = lambda x, y: ((x[0] - y[0]) % p, (x[1] - y[1]) % p)
    return els, add, sub, mul


# ==================================================================
# T1  Nr. 256
# ==================================================================
PART = "T1"


def model256(p, neg=False):
    """Koordinaten: 0..p-1 Mittelpunkte (Werte in F_p^2 als Paar),
    dann p-1 Klassen zu je p Blaettern (Werte a in F_p), dann 2 Konstanten.
    Rueckgabe: Liste der Punkte als Tupel, Typinfo."""
    gens = [(1, m) for m in range(p)] + [(0, 1)]
    cls_gen = gens[: p - 1]
    if neg:
        cls_gen[1] = cls_gen[0]  # zwei Klassen mit gleicher Geraden
    mids = list(range(p))
    leaves = []  # (coord, class)
    c = p
    for cl in range(p - 1):
        for _ in range(p):
            leaves.append((c, cl))
            c += 1
    consts = [c, c + 1]
    n = c + 2
    return gens, cls_gen, mids, leaves, consts, n


def enum256(p, neg=False):
    gens, cls_gen, mids, leaves, consts, n = model256(p, neg)
    pts = []
    leafvals = list(itertools.product(range(p), repeat=len(leaves)))
    midvals = list(itertools.product(range(p * p), repeat=p - 1))
    for lv in leafvals:
        s0 = s1 = 0
        for (cc, cl), a in zip(leaves, lv):
            v = cls_gen[cl]
            s0 += a * v[0]; s1 += a * v[1]
        for mv in midvals:
            t0, t1 = s0, s1
            for u in mv:
                t0 += u // p; t1 += u % p
            last = ((-t0) % p) * p + ((-t1) % p)
            pt = [0] * n
            for k, u in zip(mids, list(mv) + [last]):
                pt[k] = u
            for (cc, cl), a in zip(leaves, lv):
                pt[cc] = a
            pts.append(tuple(pt))
    return pts, (gens, cls_gen, mids, leaves, consts, n)


def run256_full(p, Ds, neg=False):
    pts, (gens, cls_gen, mids, leaves, consts, n) = enum256(p, neg)
    q = p * p
    b = p
    N = len(pts)
    idx = {x: t for t, x in enumerate(pts)}
    leafcls = {cc: cl for cc, cl in leaves}
    chk(N == q ** p * p ** (p * (p - 1)) // q, f"p={p}: |X|={N}")
    # Geradeneinfachheit
    for c in range(n):
        cnt = Counter(x[:c] + x[c + 1:] for x in pts)
        chk(max(cnt.values()) == 1, f"p={p}: Gerade in Richtung {c} mehrfach belegt")
    # Flaechen
    faces = {}
    RX = Fr(0)
    sum_m_ge2 = 0
    typ_ok = True
    for a, bb in itertools.combinations(range(n), 2):
        d = defaultdict(list)
        for t, x in enumerate(pts):
            d[x[:a] + x[a + 1:bb] + x[bb + 1:]].append(t)
        faces[(a, bb)] = d
        ta = "m" if a in mids else ("l" if a in leafcls else "c")
        tb = "m" if bb in mids else ("l" if bb in leafcls else "c")
        if ta == "m" and tb == "m":
            exp = q
        elif {ta, tb} == {"m", "l"}:
            exp = p
        elif ta == "l" and tb == "l" and leafcls[a] == leafcls[bb]:
            exp = p
        else:
            exp = 1
        for lst in d.values():
            if len(lst) != exp:
                typ_ok = False
            RX += len(lst) - 1
            if len(lst) >= 2:
                sum_m_ge2 += len(lst)
    chk(typ_ok, f"p={p}: Flaechengroessen weichen von p, q, 1 ab")
    br = (Fr(1) - Fr(1, p)) * (b * (p - 1) * p + (p - 1) * math.comb(p, 2)) \
        + Fr(math.comb(b, 2)) * (1 - Fr(1, q))
    chk(RX == N * br, f"p={p}: R_X = {RX}, erwartet {N * br}")
    chk(RX <= N * (b * (p - 1) * p + (p - 1) * math.comb(p, 2) + math.comb(b, 2)),
        "R_X-Schranke")
    out = {}
    for D in Ds:
        K = 0
        fib = Counter()   # (x, i, j) -> Zahl der Urbilder
        fibz = Counter()  # (x, i, j, z) -> Zahl der Urbilder
        wrongcls = 0
        cornerI = Counter()  # (e, k) -> |I(e,k)|
        for y in pts:
            for k in mids:
                lv = defaultdict(list)
                for (i, cl) in leaves:
                    v = cls_gen[cl]
                    for t in range(1, D + 1):
                        x = list(y)
                        x[i] = (y[i] + t) % p
                        u = y[k]
                        x[k] = ((u // p - t * v[0]) % p) * p + ((u % p - t * v[1]) % p)
                        x = tuple(x)
                        chk(x in idx, "Pfeilende nicht in X")
                        lv[x[k]].append((i, x))
                        e = list(y); e[k] = x[k]
                        cornerI[(tuple(e), k)] += 1
                for lev, lst in lv.items():
                    m = len(lst)
                    K += m * (m - 1)
                    for (i, x), (j, z) in itertools.permutations(lst, 2):
                        if leafcls[i] != leafcls[j]:
                            wrongcls += 1
                        fib[(x, i, j)] += 1
                        fibz[(x, i, j, z)] += 1
        Kf = N * b * D * (p - 1) * p * (p - 1)
        chk(K == Kf, f"p={p} D={D}: K={K}, Formel {Kf}")
        chk(wrongcls == 0, f"p={p} D={D}: {wrongcls} Kollisionen zwischen Klassen")
        chk(set(fib.values()) == {b * D}, f"p={p} D={D}: Fasern {set(fib.values())}")
        chk(set(fibz.values()) == {b}, f"p={p} D={D}: z-Fasern {set(fibz.values())}")
        # Zahl der Inzidenzen (B,x,i) mit B gleicher Klasse
        chk(len(fib) == N * (p - 1) * p * (p - 1), "Zahl der belasteten Inzidenzen")
        # Identitaet Nr. 261
        K261 = sum(m * (m - 1) for m in cornerI.values())
        chk(K261 == K, f"Nr. 261 Identitaet im Modell: {K261} vs {K}")
        chk(all(e not in idx for (e, k) in cornerI), "Ecke e liegt in S")
        # (4) und (5)
        dprime = p * (p - 1)
        low4 = Fr(D * D, q - 1) * N * p * dprime ** 2 - D * N * p * dprime
        chk(K >= low4, "(4) verletzt")
        chk(K <= b * D * 2 * sum_m_ge2, "(5) verletzt")
        # S_RHS von Nr. 257: Gruppen = alle (Blatt i, Mittelpunkt k)-Flaechen
        S = 0
        for t, x in enumerate(pts):
            for (i, cl) in leaves:
                Jall = {}
                for k in mids:
                    a_, b_ = min(i, k), max(i, k)
                    key = x[:a_] + x[a_ + 1:b_] + x[b_ + 1:]
                    Jall[k] = {pts[s][i] for s in faces[(a_, b_)][key] if s != t}
                for j in range(n):
                    if j == i:
                        continue
                    a_, b_ = min(i, j), max(i, j)
                    key = x[:a_] + x[a_ + 1:b_] + x[b_ + 1:]
                    I = {pts[s][i] for s in faces[(a_, b_)][key] if s != t}
                    if not I:
                        continue
                    for k in mids:
                        if k == j:
                            continue
                        S += min(D, len(I & Jall[k]))
        chk(K <= S, "Nr. 257 obere Schranke verletzt")
        chk(S == 2 * K, f"S_RHS = {S}, erwartet 2K = {2 * K}")
        out[D] = (K, RX, S, Fr(K) / (b * D * RX))
    return N, RX, out


def run256_local(p, D, trials, neg=False):
    gens, cls_gen, mids, leaves, consts, n = model256(p, neg)
    q = p * p
    b = p
    leafcls = {cc: cl for cc, cl in leaves}
    for _ in range(trials):
        # zufaelliger Punkt: Blaetter frei, Mittelpunkte bis auf den letzten frei
        y = [0] * n
        s0 = s1 = 0
        for cc, cl in leaves:
            a = random.randrange(p); y[cc] = a
            s0 += a * cls_gen[cl][0]; s1 += a * cls_gen[cl][1]
        for k in mids[:-1]:
            u = random.randrange(q); y[k] = u
            s0 += u // p; s1 += u % p
        y[mids[-1]] = ((-s0) % p) * p + ((-s1) % p)
        # Kollisionen ab y
        for k in mids:
            lv = defaultdict(list)
            for (i, cl) in leaves:
                v = cls_gen[cl]
                for t in range(1, D + 1):
                    u = y[k]
                    lv[((u // p - t * v[0]) % p, (u % p - t * v[1]) % p)].append((i, t))
            for lst in lv.values():
                for (i, t), (j, s) in itertools.permutations(lst, 2):
                    chk(leafcls[i] == leafcls[j] and t == s,
                        f"p={p}: Kollision zwischen Klassen oder Schritten")
        # Faser an x = y fuer (B,x,i), B gleicher Klasse: Urbilder (k,t)
        cl = random.randrange(p - 1)
        same = [cc for cc, c2 in leaves if c2 == cl]
        i, j = random.sample(same, 2)
        pre = 0
        for k in mids:
            for t in range(1, D + 1):
                v = cls_gen[cl]
                yy = list(y); yy[i] = (y[i] - t) % p
                u = y[k]
                yy[k] = ((u // p + t * v[0]) % p) * p + ((u % p + t * v[1]) % p)
                # Pfeil von yy in Gruppe (i,k) mit Schritt t endet in y,
                # Pfeil von yy in Gruppe (j,k) mit Schritt t endet auf gleichem Niveau
                z = list(yy); z[j] = (yy[j] + t) % p
                u2 = yy[k]
                z[k] = ((u2 // p - t * v[0]) % p) * p + ((u2 % p - t * v[1]) % p)
                chk(z[k] == y[k], "Endniveau stimmt nicht")
                diff = [c for c in range(n) if z[c] != y[c]]
                chk(sorted(diff) == sorted([i, j]), "z nicht in der ij-Flaeche von x")
                pre += 1
        chk(pre == b * D, "lokale Faser != bD")


print("== T1 (Nr. 256, lineares Modell) ==")
N3, RX3, out3 = run256_full(3, [1, 2], neg=NEG)
print(f"p=3: |X|={N3}, R_X={RX3}")
for D, (K, RX, S, ratio) in out3.items():
    print(f"  D={D}: K={K}, S_RHS={S} (=2K), K/(bD R_X)={ratio} ~ {float(ratio):.4f}")
for p in (5, 7):
    run256_local(p, p - 1, 40, neg=NEG)
    run256_local(p, 2, 40, neg=NEG)
print("p=5,7 lokal: 160 Zufallspunkte geprueft")
# asymptotischer Quotient K/(bD R_X)
for p in (3, 5, 7, 11, 101, 10007):
    b = p; q = p * p
    br = (Fr(1) - Fr(1, p)) * (b * (p - 1) * p + (p - 1) * math.comb(p, 2)) \
        + Fr(math.comb(b, 2)) * (1 - Fr(1, q))
    r = Fr(b * (p - 1) * p * (p - 1), b * br)
    print(f"  p={p}: K/(bD R_X) = {float(r):.5f}")
print("Fehler T1:", perpart["T1"])

# ==================================================================
# T2  Nr. 257, 258: Parameter
# ==================================================================
PART = "T2"
print("== T2 (Nr. 257/258, Parameter) ==")
bad257 = bad_dlt = bad258 = 0
cnt258 = 0
for q in list(range(16, 4000)) + [10 ** 5, 10 ** 6, 10 ** 7]:
    for h in range(1, int(math.isqrt(q)) * 3 + 2):
        D = q // (8 * h)
        if D < 1:
            continue
        if Fr(2 * h * D) > Fr(q, 4):
            bad257 += 1
        if h * h >= q and not D < h:
            bad_dlt += 1
        for eta in (Fr(1, 10), Fr(1, 2), Fr(1)):
            if h * h * 8 * (1 + eta) <= q and (NEG or h >= 2 / eta):
                cnt258 += 1
                if not (D >= (1 + eta / 2) * h and D + 1 - h >= eta / 2 * h):
                    bad258 += 1
chk(bad257 == 0, f"2hD <= q/4 verletzt ({bad257})")
chk(bad_dlt == 0, f"D < h ab h >= sqrt q verletzt ({bad_dlt})")
chk(bad258 == 0, f"D >= (1+eta/2)h im Bereich von Nr. 258 verletzt ({bad258} von {cnt258})")
print(f"2hD<=q/4: {bad257} Verletzungen; D<h ab h>=sqrt q: {bad_dlt}; "
      f"Nr. 258 (3) bei h>=2/eta: {bad258} von {cnt258}")
print("Fehler T2:", perpart["T2"])

# ==================================================================
# T3  Nr. 259 (1) Cauchy-Kern, Nr. 260 Zerlegung
# ==================================================================
PART = "T3"
print("== T3 (Nr. 259/260) ==")
for _ in range(3000):
    q = random.randint(4, 40)
    D = random.randint(1, q - 2)
    c = random.randint(1, 12)
    sets = [set(random.sample(range(q - 1), D)) for _ in range(c)]
    lhs = sum(len(sets[a] & sets[b2]) for a in range(c) for b2 in range(c) if a != b2)
    rhs = Fr(D * D * c * c, q - 1) - c * D
    if NEG:
        rhs = Fr(D * D * c * c, q - 1)  # ohne Abzug -c D
    chk(lhs >= rhs, f"Cauchy Nr. 259: {lhs} < {rhs}")
    # min{D,|I cap J|} >= |J'_ij cap J'_ik|, wenn J'_ij subset I
    I = set(sets[0]) | set(random.sample(range(q - 1), random.randint(0, q - 1)))
    for k in range(1, c):
        chk(min(D, len(I & sets[k])) >= len(sets[0] & sets[k]), "min-Schritt")
# Nr. 260 (Z2): sum_k min{D,|I cap J_k|} <= sum_{a in I} mu(a)
for _ in range(2000):
    q = random.randint(4, 30); D = random.randint(1, q - 1)
    c = random.randint(0, 10)
    J = [set(random.sample(range(q - 1), random.randint(1, q - 1))) for _ in range(c)]
    I = set(random.sample(range(q - 1), random.randint(0, q - 1)))
    mu = Counter(a for s in J for a in s)
    chk(sum(min(D, len(I & s)) for s in J) <= sum(mu[a] for a in I), "Z2-Schritt")
print("3000 + 2000 Zufallsfaelle")
print("Fehler T3:", perpart["T3"])

# ==================================================================
# T4  Nr. 262 Pruefsummen-Beispiel (+ Identitaet Nr. 261)
# ==================================================================
PART = "T4"
print("== T4 (Nr. 262) ==")


def model262(p, neg=False):
    els, add, sub, mul = make_fq(p)
    q = p * p
    a = list(els)  # paarweise verschieden
    if neg:
        a[1] = a[0]
    zero = (0, 0)

    def wsum(x):
        s = zero
        for ai, xi in zip(a, x):
            s = add(s, mul(ai, xi))
        return s

    def ssum(x):
        s = zero
        for xi in x:
            s = add(s, xi)
        return s
    return els, add, sub, mul, q, a, wsum, ssum


def arrowsK(P, q, p, D, sub):
    """Gruppen auf jeder ik-Flaeche durch P, Mittelpunkt k, Zyklus e_i - e_k."""
    K = 0
    corner = Counter()
    one = (1, 0)
    for y in P:
        for k in range(q):
            lv = Counter()
            for i in range(q):
                if i == k:
                    continue
                for t in range(1, D + 1):
                    lvl = sub(y[k], ((t % p), 0))
                    lv[lvl] += 1
                    e = list(y); e[k] = lvl
                    corner[(tuple(e), k)] += 1
            K += sum(m * (m - 1) for m in lv.values())
    return K, corner


# p = 2 vollstaendig
p = 2
els, add, sub, mul, q, a, wsum, ssum = model262(p, neg=NEG)
zero = (0, 0)
allpts = list(itertools.product(els, repeat=q))
S0 = {x for x in allpts if ssum(x) == zero and wsum(x) == zero}
P = {x for x in itertools.product([(0, 0), (1, 0)], repeat=q) if ssum(x) == zero}
S = S0 | P
chk(len(S0) == q ** (q - 2), f"|S_0|={len(S0)}")
chk(len(P) == p ** (q - 1), "|P|")
chk(len(P & S0) == p ** (q - 3), f"|P cap S_0|={len(P & S0)}")
for c in range(q):
    cnt = Counter(x[:c] + x[c + 1:] for x in S)
    chk(max(cnt.values()) == 1, "p=2: nicht geradeneinfach")
R0 = 0
for i, j in itertools.combinations(range(q), 2):
    cnt = Counter(x[:i] + x[i + 1:j] + x[j + 1:] for x in S)
    cnt0 = Counter(x[:i] + x[i + 1:j] + x[j + 1:] for x in S0)
    cntP = Counter(x[:i] + x[i + 1:j] + x[j + 1:] for x in P)
    chk(len(cnt0) == q ** (q - 2) and set(cnt0.values()) == {1}, "p=2: S_0 nicht genau 1 je Flaeche")
    chk(set(cntP.values()) <= {p}, "p=2: m_G auf P nicht in {0,p}")
    chk(max(cnt.values()) <= p + 1, "m_G > p+1")
    R0 += sum(m - 1 for m in cnt.values())
d0 = len(P - S0)
chk(R0 == math.comb(q, 2) * d0, f"R_0={R0} != C(q,2) d_0")
K, corner = arrowsK(sorted(P), q, p, 1, sub)
chk(K == q * 1 * (q - 1) * (q - 2) * len(P), f"p=2: K={K}")
chk(sum(m * (m - 1) for m in corner.values()) == K, "Nr. 261 im Beispiel p=2")
chk(all(e not in S for (e, k) in corner), "p=2: Ecke in S")
print(f"p=2: |S_0|={len(S0)}, |P|={len(P)}, d_0={d0}, R_0={R0}, K(D=1)={K}, "
      f"K/(D^2 R_0)={Fr(K, R0)} >= 2(q-2)/D = {2 * (q - 2)}")
chk(Fr(K, R0) >= 2 * (q - 2), "Quotient p=2")

# p = 3: P vollstaendig, S_0 stichprobenweise
p = 3
els, add, sub, mul, q, a, wsum, ssum = model262(p, neg=NEG)
Fp = [(t, 0) for t in range(p)]
P = [x for x in itertools.product(Fp, repeat=q) if ssum(x) == zero]
chk(len(P) == p ** (q - 1), "|P| p=3")
inter = sum(1 for x in P if wsum(x) == zero)
chk(inter == p ** (q - 3), f"|P cap S_0| p=3: {inter}")
for i, j in itertools.combinations(range(q), 2):
    cntP = Counter(x[:i] + x[i + 1:j] + x[j + 1:] for x in P)
    chk(set(cntP.values()) == {p}, "p=3: m_G auf P nicht p")
Pset = set(P)
# S_0: genau ein Punkt je Zufallsflaeche, hoechstens einer je Zufallsgerade (in S)
for _ in range(300):
    i, j = random.sample(range(q), 2)
    rest = [random.choice(els) for _ in range(q)]
    sols = 0
    for xi in els:
        for xj in els:
            x = list(rest); x[i] = xi; x[j] = xj
            if ssum(x) == zero and wsum(x) == zero:
                sols += 1
    chk(sols == 1, f"p=3: Flaeche mit {sols} Punkten aus S_0")
for _ in range(600):
    c = random.randrange(q)
    if random.random() < 0.5:
        base = list(random.choice(P))
    else:
        base = [random.choice(els) for _ in range(q)]
    on = 0
    for v in els:
        x = list(base); x[c] = v; x = tuple(x)
        if (ssum(x) == zero and wsum(x) == zero) or x in Pset:
            on += 1
    chk(on <= 1, "p=3: Gerade mit zwei Punkten")
for D in (1, 2):
    K, corner = arrowsK(P, q, p, D, sub)
    chk(K == q * D * (q - 1) * (q - 2) * len(P), f"p=3 D={D}: K={K}")
    chk(sum(m * (m - 1) for m in corner.values()) == K, "Nr. 261 p=3")
    d0 = len(P) - inter
    R0 = math.comb(q, 2) * d0
    print(f"p=3 D={D}: K={K}, d_0={d0}, R_0={R0}, K/(D^2 R_0)={float(Fr(K, D * D * R0)):.3f}"
          f" >= 2(q-2)/D = {2 * (q - 2) / D:.3f}; K/(4qD R_0)={float(Fr(K, 4 * q * D * R0)):.3f}")
    chk(Fr(K, D * D * R0) >= Fr(2 * (q - 2), D), "Quotient p=3")
# Pfeilwahrscheinlichkeit D/(r-1) exakt
for r in (3, 5, 7):
    for D in range(1, r):
        hit = tot = 0
        for perm in itertools.permutations(range(1, r)):
            order = (0,) + perm
            pos = {v: t for t, v in enumerate(order)}
            tot += 1
            if (pos[1] - pos[0]) % r <= D:
                hit += 1
        chk(Fr(hit, tot) == Fr(D, r - 1), "Pfeilwahrscheinlichkeit")
print("Pfeilwahrscheinlichkeit D/(r-1) fuer r = 3,5,7 exakt bestaetigt")
print("Fehler T4:", perpart["T4"])

# ==================================================================
# T5  Nr. 263 Konstanten und Ungleichungen
# ==================================================================
PART = "T5"
print("== T5 (Nr. 263) ==")
for wstar in (Fr(1, 100), Fr(1, 10), Fr(1, 3)):
    delta = wstar / 4
    a_ = delta ** 2 / 2
    eta = a_ / 8
    gamma = eta * a_ ** 2 / 32
    c2 = gamma / (4 if NEG else 8)
    c1 = gamma / 2
    chk(4 * eta == a_ / 2, "4 eta = a/2")
    chk(eta * a_ ** 2 / 16 == 2 * gamma, "eta a^2/16 = 2 gamma")
    chk(gamma - 4 * c2 == gamma / 2, "Rest nach Abzug 4 c2 ist gamma/2")
    chk(c1 == wstar ** 6 / 2 ** 24 and c2 * (2 if NEG else 1) == wstar ** 6 / 2 ** 26,
        "geschlossene Form c1, c2")
    print(f"w*={wstar}: a={a_}, eta={eta}, gamma={gamma}, c1={c1} (= w*^6/2^24), c2={c2}")
for r in range(2, 120):
    for d in range(0, r + 1):
        chk(Fr(d * (d - 1), r - 1) >= Fr(d * d, r) - Fr(d, r - 1), "d(d-1)/(r-1)-Ungleichung")
# Cauchy-Kette E Z >= D U^2/(sum r) - U  (sum r <= 4qR wird separat benutzt)
for _ in range(3000):
    D = random.randint(1, 6)
    groups = [random.randint(D + 1, D + 12) for _ in range(random.randint(1, 8))]
    terms = []
    for r in groups:
        for _F in range(random.randint(1, 5)):
            terms.append((r, random.randint(0, r)))
    EZ = sum(Fr(D * d * (d - 1), r - 1) for r, d in terms)
    U = sum(d for r, d in terms)
    SR = sum(r for r, d in terms)
    chk(EZ >= Fr(D * U * U, SR) - U, "Cauchy-Kette E Z")
for q in range(2, 2000):
    chk((q - 1) * (q + 1) < q * q, "Faecherzahl")
print("Faecher: (q-1)(q+1) < q^2 fuer q < 2000; Ungleichungen an Zufallsdaten")
print("Fehler T5:", perpart["T5"])

# ==================================================================
# T6  Nr. 264
# ==================================================================
PART = "T6"
print("== T6 (Nr. 264) ==")
minslack = None
for _ in range(4000):
    q = random.randint(5, 30)
    h = random.randint(1, q // 3)
    yi, yj = random.randrange(q), random.randrange(q)
    # F in (i, l)-Koordinaten: geradeneinfach, Zeile i = yi leer, m_F >= q-h
    def partial_perm(empty_row):
        rows = [r for r in range(q) if r != empty_row]
        m = random.randint(q - h, q - 1)
        rr = random.sample(rows, m)
        cols = random.sample(range(q), m)
        return dict(zip(cols, rr))  # l-Wert -> Zeilenwert
    F = partial_perm(yi)    # l -> i-Wert, nie yi
    Fp_ = partial_perm(yj)  # l -> j-Wert, nie yj
    if NEG:
        lval = random.choice(list(F))
        F[lval] = yi; Fp_[lval] = yj   # Schnittgerade belegt
    common = set(F) & set(Fp_)
    chk(len(common) >= q - 2 * h, "q-2h gemeinsame l-Werte")
    for c in common:
        pa = (F[c], yj)    # Punkt aus F: (i, j) = (a_i, y_j), k = u, l = c
        pb = (yi, Fp_[c])  # Punkt aus F': (y_i, a'_j)
        chk(pa != pb, "Punkte aus F und F' fallen zusammen")
    sl = len(common) - (q - 2 * h)
    minslack = sl if minslack is None else min(minslack, sl)
print(f"4000 Zufallsfaelle, kleinster Ueberschuss ueber q-2h: {minslack}")
print("Fehler T6:", perpart["T6"])

print("== Summe ==")
print("Fehler je Teil:", dict(sorted(perpart.items())))
print("Fehler gesamt:", nerr)
sys.exit(0 if nerr == 0 else 1)
