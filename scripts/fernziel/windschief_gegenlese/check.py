#!/usr/bin/env python3
"""Gegenlese Nr. 244-246 (R3_TQ_WINDSCHIEF_CHATGPT.md): nur Zaehlkerne und
Konstanten, keine Suche, keine Grenzwerte.

Teil 1: Konstanten und Umformungen exakt (Brueche): (2a), m^2-Schranke,
        M_Q, (W4)->(W1), (W5), (W6), Q-gap-Beispiel, (W8), (W9),
        Vergleich (W9) mit Lemma O.
Teil 2: Geometrie erschoepfend (ohne Array): F' liegt in F+L_k+L_l,
        Rekonstruktion von G aus (gamma, F'), Injektivitaet d -> (gamma, F'),
        genau vier Gruppen je (W, F).
Teil 3: Endliche Zaehlungen an gepflanzten Mengen: P = Summe p_d,
        p_d <= m_G, #d je G <= (n-2)(n-3), (W2) endlich, D <= Summe b_gamma,
        <= q-1 Zeugenpaare je gamma, (W4) endlich, (W8)-Kette, (W9)-Ladung.
NEG=1: Negativkontrolle, muss mit Exit 1 enden.
"""
import os
import sys
from collections import defaultdict, Counter
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import comb, isqrt
from random import Random

NEG = os.environ.get("NEG") == "1"
ok = True
fehler = Counter()


def chk(c, msg):
    global ok
    if not c:
        ok = False
        if not fehler[msg]:
            print("FEHLER:", msg)
        fehler[msg] += 1


# ---------------------------------------------------------------- Teil 1
def teil1():
    # (2a): n_i + n_k <= q  =>  n_i(n_i-1) + n_k(n_k-1) <= q(q-1)
    worst = 0
    for q in range(1, 201):
        for a in range(q+1):
            for b in range(q+1-a):
                v = a*(a-1) + b*(b-1)
                chk(v <= q*(q-1), f"(2a) q={q} a={a} b={b}")
                if q == 200:
                    worst = max(worst, v)
    chk(worst == 200*199, "(2a) Gleichheit bei a=q, b=0")
    # m^2 <= (1+1/L) m(m-1) fuer m >= L+1
    for L in range(1, 61):
        for m in range(L+1, L+201):
            chk(m*m <= (1+Fr(1, L))*m*(m-1), f"m^2 L={L} m={m}")
    # M_Q = 2|V| q (q-1): je Flaeche 2*q*(q-1) Tupel (k,i,l) bei q+2 Richtungen
    for q in range(2, 13):
        n = q+2
        cnt = sum(1 for i in (0, 1) for k in range(2, n) for l in range(2, n)
                  if k != l)
        soll = (q*(q-1) if NEG else 2*q*(q-1))
        chk(cnt == soll, f"M_Q je Flaeche q={q}: {cnt} != {soll}")
    # (W4) -> (W1): mit M_Q = 2wR(q-1), b0 = alpha q/T_Q
    # erster Term / (q^2 R) = 2w(1-1/q)^2 tau, zweiter Term^2/(q^2R)^2
    # = (1-1/q)^2 2 w alpha (1+1/L)
    for q, L, w, al, tau, TQ, R in ((50, 3, Fr(1, 4), Fr(1, 7), Fr(2, 9), Fr(13, 2), 1000),
                                    (101, 5, Fr(1, 3), Fr(3, 11), Fr(1, 2), Fr(40), 77),
                                    (7, 1, Fr(1, 8), Fr(5, 3), Fr(0), Fr(3), 5)):
        MQ = 2*w*R*(q-1)
        t1 = (q-1)*MQ*tau/(q*q*R)
        chk(t1 == 2*w*(1-Fr(1, q))**2*tau, "W1 erster Term")
        b0 = al*q/TQ
        inner = MQ*b0*q*(q-1)*(1+Fr(1, L))*TQ*R
        chk(inner/(q*q*R)**2 == (1-Fr(1, q))**2*2*w*al*(1+Fr(1, L)),
            "W1 zweiter Term")
    # (W3), (3b): Konstanten
    for num in range(1, 34):
        w = Fr(num, 100)
        Pc = 2*w**2/(1-w)
        chk(Pc**2 == 4*w**4/(1-w)**2, "W3")
        chk((4*w**4/(1-w)**2)/(2*w) == 2*w**3/(1-w)**2, "3b")
        # (W5): (2w^2/(1-w)) / (2w) = w/(1-w); sqrt(2w a)/(2w) = sqrt(a/(2w))
        chk(Pc/(2*w) == w/(1-w), "W5 erster Term")
        for al in (Fr(1, 10), Fr(2, 3)):
            chk((2*w*al)/(2*w)**2 == al/(2*w), "W5 Wurzel")
        # (W6): alpha* = w p^2/2  =>  alpha*/(2w) = (p/2)^2, also Rest p/2
        p = w/(1-w)
        a_ = w*p*p/2
        chk(a_/(2*w) == (p/2)**2, "W6")
        # (W9): leitende Konstante 8 * (1/2) * w = 4w und Umformung
        chk(Pc/(4*w) == w/(2*(1-w)), "W9 Quotient")
        mu = 2*(1-w)/(2-3*w)
        chk(1-1/mu == w/(2*(1-w)), "W9 Umformung")
        for mu2 in (mu - Fr(1, 1000), mu + Fr(1, 1000)):
            chk((1-1/mu2 >= w/(2*(1-w))) == (mu2 >= mu), "W9 Richtung")
        # Vergleich mit Lemma O (r = 4): mu_4(V) >= 6w
        s = 9*w*w - 7*w + 1  # 6w - mu hat das Vorzeichen von -(9w^2-7w+1)
        chk((6*w > mu) == (s < 0), f"Vergleich Lemma O w={w}")
        # (W8): 2N^2/(h|V|q) mit N = wqR, |V| = wR/q ist 2wq^2R/h
        for q, h, R in ((100, 7, 9), (64, 3, 1)):
            N = w*q*R
            V = w*R/q
            chk(2*N*N/(h*V*q) == 2*w*q*q*R/h, "W8")
    # Kreuzungspunkt (7 - sqrt 13)/18 liegt in (0.188, 0.189)
    for x, sgn in ((Fr(188, 1000), 1), (Fr(189, 1000), -1)):
        chk((9*x*x - 7*x + 1 > 0) == (sgn > 0), "Kreuzung")
    # Q-gap-Beispiel: alpha = 3A^2/32, eta = 3A/8 => (2/3)eta = A/4,
    # 2alpha/3 = (A/4)^2; und Wahl von eps fuer delta = A/4
    rows = []
    for C in (6, 8, 12, 20, 100):
        w0 = Fr(2, C)
        A0 = 2*w0*w0/(1-w0)
        al, eta = 3*A0*A0/32, 3*A0/8
        chk(Fr(2, 3)*eta == A0/4 and 2*al/3 == (A0/4)**2, f"Q-gap C={C}")
        delta = A0/4
        eps = w0
        while not (2*(w0-eps)**2/(1-w0+eps) > A0-delta):
            eps /= 2
        chk(eps > 0 and eps < w0, "eps")
        rows.append((C, str(A0), str(eps)))
    print("Teil 1 ok" if ok else "Teil 1 FEHLER", "Q-gap (C, A0, eps):", rows)


# ---------------------------------------------------------------- Teil 2
def face(base, free):
    return tuple(None if a in free else v for a, v in enumerate(base))


def inside(F, W):
    return all(w is None or w == f for f, w in zip(F, W))


def teil2(q, n):
    seen = {}
    count = 0
    for i, k in permutations(range(n), 2):
        rest = [a for a in range(n) if a not in (i, k)]
        for vals in product(range(q), repeat=n-2):
            base = [0]*n
            for a, v in zip(rest, vals):
                base[a] = v
            G = face(base, (i, k))
            for j, l in permutations(rest, 2):
                for a_, b_ in permutations(range(q), 2):
                    x = list(base); x[k] = a_
                    F = face(x, (i, j))            # in G + L_j
                    x = list(base); x[k] = b_
                    F2 = face(x, (i, l))           # in G + L_l
                    W = face(F, (k, l))
                    chk(inside(F2, W), "F' nicht in F+L_k+L_l")
                    # Rekonstruktion: j-Wert von F', l-Wert von F
                    z = list(F)
                    z[j] = F2[j]
                    z[l] = F2[l] if NEG else F[l]
                    z[k] = None
                    chk(tuple(z) == G, "Rekonstruktion von G")
                    key = (F, k, i, l, F2)
                    chk(key not in seen, "nicht injektiv")
                    seen[key] = (G, i, j, l)
                    count += 1
    # Gruppen je (W, F): F in W, k,l = Richtungen von W ausserhalb F, i in F
    groups = 0
    for dirs in combinations(range(n), 4):
        for i, j in combinations(dirs, 2):
            kl = [a for a in dirs if a not in (i, j)]
            g = sum(1 for _ in permutations(kl, 2) for _ in (i, j))
            chk(g == 4, "vier Gruppen")
            groups += 1
    print(f"Teil 2 q={q} n={n}: Paare d={count}, injektiv, F' in W,"
          f" (W,F)-Typen={groups} je 4 Gruppen")


# ---------------------------------------------------------------- Teil 3
def flat(x, *free):
    return tuple(None if a in free else v for a, v in enumerate(x))


def star_set(q, n, seed, stars, noise, multi=0):
    """Sterne: Punkt y, gemeinsame Richtung i, Aussenrichtung k, je j eine
    fast volle Teilpermutation F_j (ij, k-Wert a_j) mit Rechteck ueber y,
    kleine Querflaeche G (ik) durch y mit Zusatzpunkten."""
    rng = Random(seed)
    S = set()
    for _ in range(stars):
        i, k = rng.sample(range(n), 2)
        js = [a for a in range(n) if a not in (i, k)]
        shift = [rng.randrange(q) for _ in range(n)]
        avals = rng.sample(range(1, q-multi), min(len(js), q-2-multi))
        js = js[:len(avals)]
        pts = [(0,)*n]
        # weitere Punkte y auf anderen k-Schichten ueber derselben
        # Rechteckposition (nur Zaehlkern, nicht geradeneinfach)
        for c in range(q-multi, q):
            x = [0]*n
            x[k] = c
            pts.append(tuple(x))
        for j, aj in zip(js, avals):
            perm = rng.sample(range(1, q), q-1)
            for u in range(1, q):
                x = [0]*n
                x[i], x[j], x[k] = u, perm[u-1], aj
                pts.append(tuple(x))
        free_b = [b for b in range(1, q-multi) if b not in avals]
        us = rng.sample(range(1, q), len(free_b))
        for u, b in zip(us, free_b):
            x = [0]*n
            x[i], x[k] = u, b
            pts.append(tuple(x))
        for x in pts:
            S.add(tuple((v+s) % q for v, s in zip(x, shift)))
    for _ in range(noise):
        S.add(tuple(rng.randrange(q) for _ in range(n)))
    return S


def planted(q, n, perms, noise, seed):
    rng = Random(seed)
    S = set()
    for _ in range(perms):
        i, j = rng.sample(range(n), 2)
        base = [rng.randrange(q) for _ in range(n)]
        m = q - rng.randrange(0, 3)
        a = rng.sample(range(q), m)
        b = rng.sample(range(q), m)
        for u, v in zip(a, b):
            x = list(base)
            x[i], x[j] = u, v
            S.add(tuple(x))
    while len(S) < perms*(q-1) + noise:
        S.add(tuple(rng.randrange(q) for _ in range(n)))
    return S


def teil3(q, n, S, h, s, L, label):
    axes = range(n)
    lines = Counter(flat(x, a) for x in S for a in axes)
    planes = defaultdict(list)
    for x in S:
        for a, b in combinations(axes, 2):
            planes[flat(x, a, b)].append(x)
    size = lambda F: len(planes.get(F, ()))

    def dirs(F):
        return [a for a in axes if F[a] is None]

    def heavy(F):
        return all(len({x[a] for x in planes.get(F, ())}) >= q-h
                   for a in dirs(F))

    V = {F for F in planes if heavy(F)}          # hier V = H
    mV = min((size(F) for F in V), default=q)

    def faces_in_cube(C):
        fr = dirs(C)
        out = []
        for a in fr:
            for v in range(q):
                out.append(C[:a]+(v,)+C[a+1:])
        return out

    def only_H(C):
        hs = [F for F in faces_in_cube(C) if F in V]
        return hs[0] if len(hs) == 1 else None

    # Tripel wie Auswahllemma (ohne Wert- und Freiheitsfilter), eine Wahl
    # je Schicht
    triples = set()
    for F in V:
        i, j = dirs(F)
        for k in axes:
            if k in (i, j):
                continue
            cube = flat(F, k)
            if only_H(cube) != F:
                continue
            for v in range(q):
                if v == F[k]:
                    continue
                layer = cube[:k]+(v,)+cube[k+1:]
                if size(layer) > s:
                    continue
                for y in sorted(planes.get(layer, ())):
                    x = y[:k]+(F[k],)+y[k+1:]
                    if any(flat(x, a) in lines for a in (i, j)):
                        continue
                    if not all(L < size(flat(y, a, k)) <= s for a in (i, j)):
                        continue
                    triples.add((F, k, y))
                    break
    # Zeugenpaare (Nr. 242): Gruppe (G, y, i), verschiedene k-Werte
    groups = defaultdict(list)
    for F, k, y in triples:
        for a in dirs(F):
            groups[flat(y, a, k), y, a].append((F, k))
    wit = []   # (G, c, F1, F2, k, y)
    for (G, y, c), us in groups.items():
        for (F1, k), (F2, _) in permutations(us, 2):
            if F1[k] != F2[k]:
                wit.append((G, c, F1, F2, k, y))
    P = len(wit)
    # potentielle Benutzungen und Familie D
    small = [G for G in planes if L < size(G) <= s]
    D = {}
    perG = Counter()
    for G in small:
        gi, gk = dirs(G)
        uses = defaultdict(list)       # gemeinsame Richtung -> Flaechen
        for j in axes:
            if j in (gi, gk):
                continue
            F = only_H(flat(G, j))
            if F is None:
                continue
            fd = set(dirs(F))
            if fd == {gi, j}:
                uses[gi].append(F)
            elif fd == {gk, j}:
                uses[gk].append(F)
        chk(sum(len(u) for u in uses.values()) <= n-2, "<= q Benutzungen")
        for c, Fs in uses.items():
            out = gk if c == gi else gi
            for F1, F2 in permutations(Fs, 2):
                if F1[out] != F2[out]:
                    D[G, c, F1, F2] = 0
                    perG[G] += 1
    for G, cnt in perG.items():
        chk(cnt <= (n-2)*(n-3), "(2a) endlich")
    for G, c, F1, F2, k, y in wit:
        key = (G, c, F1, F2)
        chk(key in D, "Zeugenpaar nicht in D")
        D[key] = D.get(key, 0) + 1
    chk(sum(D.values()) == P, "P = Summe p_d")
    for (G, c, F1, F2), p in D.items():
        chk(p <= size(G), "p_d <= m_G")
    m2 = sum(size(G)**2 for (G, _, _, _) in D)
    chk(P*P <= len(D)*m2, "(W2) endlich")
    # Gruppen gamma, b_gamma, Injektion d -> (gamma, F'), Kapazitaet
    def b_of(F, k, i, l):
        W = flat(F, k, l)
        return sum(1 for Fp in V if set(dirs(Fp)) == {i, l} and inside(Fp, W))
    img = set()
    gam_of_d = {}
    for (G, c, F1, F2) in D:
        k = [a for a in dirs(G) if a != c][0]
        (l,) = [a for a in dirs(F2) if a != c]
        W = flat(F1, k, l)
        chk(inside(F2, W), "F' in W (Teil 3)")
        key = ((F1, k, c, l), F2)
        chk(key not in img, "Injektion (Teil 3)")
        img.add(key)
        gam_of_d[G, c, F1, F2] = (F1, k, c, l)
    gams = {}
    for F in V:
        for i in dirs(F):
            for k, l in permutations([a for a in axes if a not in dirs(F)], 2):
                gams[F, k, i, l] = b_of(F, k, i, l)
    chk(len(gams) == 2*len(V)*(n-2)*(n-3), "M_Q endlich")
    chk(len(D) <= sum(gams.values()), "(3a) endlich")
    capw = Counter()
    for G, c, F1, F2, k, y in wit:
        (l,) = [a for a in dirs(F2) if a != c]
        capw[F1, k, c, l] += 1
    chk(all(v <= q-1 for v in capw.values()), "<= q-1 Zeugenpaare je gamma")
    # (W4) endlich fuer mehrere Schwellen b0
    for b0 in range(0, 4):
        hi = [g for g, b in gams.items() if b > b0]
        Phi = sum(capw[g] for g in hi)
        Dlow = [d for d in D if gams[gam_of_d[d]] <= b0]
        Plow = sum(D[d] for d in Dlow)
        chk(Phi + Plow == P, "Zerlegung P")
        chk(Phi <= (q-1)*len(hi), "(W4) hohe Gruppen")
        chk(len(Dlow) <= len(gams)*b0, "(W4) |D_low|")
        chk(Plow**2 <= len(Dlow)*sum(size(d[0])**2 for d in Dlow),
            "(W4) niedrige Gruppen")
    # (W8)-Kette
    per_Fk = defaultdict(lambda: defaultdict(int))
    occ = defaultdict(set)
    for F, k, y in triples:
        for a in dirs(F):
            G = flat(y, a, k)
            per_Fk[F, k][G] += 1
            occ[G].add((F, k))
    for (F, k), cnt in per_Fk.items():
        i, j = dirs(F)
        nn = sum(1 for (FF, kk, _) in triples if FF == F and kk == k)
        for a, b in ((i, j), (j, i)):
            Gs = {G: c for G, c in cnt.items() if set(dirs(G)) == {a, k}}
            miss = q - len({x[b] for x in planes[F]})
            chk(len(Gs) <= miss, "(W8) <= h Querflaechen")
            chk(sum(Gs.values()) == nn, "(W8) Summe")
            if Gs:
                chk(len(Gs)*sum(c*c for c in Gs.values()) >= nn*nn,
                    "(W8) Cauchy")
    for G, s_ in occ.items():
        chk(len(s_) <= n-2, "(W8) <= q Vorkommen")
        for Fk in s_:
            chk(per_Fk[Fk][G] <= size(G), "(W8) a <= m_G")
    # (W9)-Ladung
    Bo = defaultdict(Counter)
    for F in V:
        rest = [a for a in axes if a not in dirs(F)]
        for k, l in combinations(rest, 2):
            Bo[flat(F, k, l)][tuple(dirs(F))] += size(F)-1
    RV = sum(size(F)-1 for F in V)
    chk(sum(sum(c.values()) for c in Bo.values()) == comb(n-2, 2)*RV,
        "Summe B_o = C(q,2) R_V")
    ostar = {W: max(sorted(c), key=lambda o: c[o]) for W, c in Bo.items()}
    E = sum(sum(c.values()) - max(c.values()) for c in Bo.values())
    charge = Counter()
    for G, c, F1, F2, k, y in wit:
        (l,) = [a for a in dirs(F2) if a != c]
        W = flat(F1, k, l)
        o = ostar[W]
        chk(tuple(dirs(F1)) != o or tuple(dirs(F2)) != o, "beide in o*")
        tgt = F1 if tuple(dirs(F1)) != o else F2
        charge[W, tgt] += 1
    cap9 = (1 if NEG else 8)*(q-1)
    chk(all(v <= cap9 for v in charge.values()), "(W9) 8(q-1) je Flaeche")
    if mV > 1:
        chk(P*(mV-1) <= 8*(q-1)*E, "(W9) P <= 8(q-1)/(m-1) Summe E")
    print(f"{label} h={h} s={s} L={L}: |V|={len(V)} Tripel={len(triples)}"
          f" P={P} D={len(D)} Summe_b={sum(gams.values())}"
          f" max_Zeugen_je_gamma={max(capw.values(), default=0)}"
          f" max_Ladung={max(charge.values(), default=0)} SummeE={E}")


teil1()
teil2(3, 5)
teil2(3, 6)
teil2(4, 5)
for q, n, st, noise, seed, multi in ((7, 6, 3, 0, 1, 0), (7, 7, 4, 40, 2, 0),
                                     (9, 6, 5, 80, 3, 0), (11, 6, 4, 120, 4, 0),
                                     (9, 6, 2, 0, 5, 4), (11, 7, 3, 60, 6, 5)):
    S = star_set(q, n, seed, st, noise, multi)
    for h, s, L in ((1, q, 0), (2, q-2, 1), (1, 3, 0)):
        teil3(q, n, S, h, s, L, f"Stern q={q} n={n} seed={seed}")
for q, n, perms, noise, seed in ((7, 5, 40, 300, 1), (9, 5, 60, 500, 3)):
    S = planted(q, n, perms, noise, seed)
    for h, s, L in ((2, 3, 0), (3, 4, 1)):
        teil3(q, n, S, h, s, L, f"Pflanz q={q} n={n} seed={seed}")
if NEG:
    chk(False, "Negativkontrolle")
print("GESAMT", "ok" if ok else f"FEHLER ({sum(fehler.values())} Verletzungen)")
sys.exit(0 if ok else 1)
