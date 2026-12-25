#!/usr/bin/env python3
"""Kontrollen zu STAERKE5_DESARGUES_OPUS.md (nur Standardbibliothek, kein Zufall ausser festem Seed).

Teil A  PG(2,q), q = 5, 7, 9, 11, 13: alle Boegen der Form einer Lage (V, {a, b}) per Tiefensuche,
        ohne Segre. Geprueft: N_Form = 2 q^2 (q-1); jeder Bogen hat genau einen Ergaenzungspunkt
        auf a oder b; je Klasse q^2 (q-1) Boegen; jedes nicht kollineare Tripel tau liegt in genau
        zwei Boegen (eine je Klasse), jedes kollineare in keinem.
Teil B  Lagenunabhaengigkeit: q = 5 alle 465 Lagen, q = 7 alle 1596 Lagen, q = 9 dreissig
        zufaellige Lagen (Seed 20261225): N_Form, Klassen und das Histogramm der Bogenzahl je tau
        sind in jeder Lage gleich.
Teil D  Negativkontrolle: Hall-Ebene der Ordnung 9 (Bau aus ../staerke5_ohne_e/ebenen.py, nur gelesen),
        alle 45 Lagen am Punkt 0: Dasselbe Zaehlprogramm findet Tripel mit drei Boegen der Form
        (Befund 9b, Nr. 363). Die Zahl 2 aus Teil A ist also eine Eigenschaft von PG(2,q).
Laufzeiten gehen nach stderr; stdout ist deterministisch (output.txt).
Teil C  Positivkontrolle auf der Codeseite: RS-Code [q+1, 5]_q (Laenge q+1, also eine Spalte
        weniger als der hypothetische Code), q = 7, 11, 13 (q = 5 entartet: drei sichtbare
        Geraden). Ein Dreierschnitt gibt ein Netz auf
        q-2 Spalten; die drei Aussenfamilien A_f werden in Koordinaten von PG(2,q) gelesen.
        Geprueft: Z sind Geraden, jede Familie besteht aus q^2 (q-1) Boegen, deren Kegelschnitt-
        ergaenzung die Tangente in V auf der zu f gehoerenden verborgenen Geraden hat; die drei
        Familien belegen genau die 3 q^2 (q-1) nicht vollstaendigen Boegen der Form der Lage mit drei
        verborgenen Geraden (vollstaendige (q-1)-Boegen gibt es fuer q = 7, 11, 13 zusaetzlich);
        jedes nicht kollineare tau liegt in genau drei Boegen, einer je Familie, paarweiser
        Schnitt genau tau. Das ist der Gleichheitsfall der Abzaehlung; mit nur zwei verborgenen
        Geraden (Laenge q+2) fehlt genau eine Tangentenrichtung.
"""
import itertools
import random
import sys
import time


# ---------------------------------------------------------------- Koerper
class GF:
    """GF(p) oder GF(p^2) mit festem irreduziblem Polynom x^2 - nr (nr Nichtquadrat)."""

    def __init__(self, q):
        self.q = q
        p = None
        for cand in range(2, q + 1):
            if q % cand == 0:
                p = cand
                break
        n, t = 0, q
        while t > 1:
            assert t % p == 0
            t //= p
            n += 1
        assert n in (1, 2), "nur Primzahlen und Primzahlquadrate"
        self.p, self.n = p, n
        if n == 1:
            self.add = [[(a + b) % p for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        else:
            nr = next(c for c in range(1, p) if pow(c, (p - 1) // 2, p) == p - 1)
            # Element a0 + a1*i, kodiert a0 + p*a1, i^2 = nr
            def dec(x):
                return x % p, x // p
            def enc(a0, a1):
                return (a0 % p) + p * (a1 % p)
            self.add = [[enc(dec(a)[0] + dec(b)[0], dec(a)[1] + dec(b)[1]) for b in range(q)] for a in range(q)]
            self.mul = [[0] * q for _ in range(q)]
            for a in range(q):
                a0, a1 = dec(a)
                for b in range(q):
                    b0, b1 = dec(b)
                    self.mul[a][b] = enc(a0 * b0 + nr * a1 * b1, a0 * b1 + a1 * b0)
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        # Koerperaxiome kurz pruefen
        for a in range(q):
            for b in range(q):
                for c in (0, 1, q - 1):
                    assert self.mul[a][self.add[b][c]] == self.add[self.mul[a][b]][self.mul[a][c]]
        nz = [self.mul[a][b] for a in range(1, q) for b in range(1, q)]
        assert 0 not in nz

    def sub(self, a, b):
        return self.add[a][self.neg[b]]


# ---------------------------------------------------------------- Ebene PG(2,q)
class PG2:
    def __init__(self, F):
        self.F = F
        q = F.q
        pts = []
        for x in range(q):
            for y in range(q):
                pts.append((x, y, 1))
        for x in range(q):
            pts.append((x, 1, 0))
        pts.append((1, 0, 0))
        self.pts = pts
        self.pidx = {p: i for i, p in enumerate(pts)}
        self.lines = pts[:]  # Koordinaten der Geraden: gleiche Normalform
        mul, add = F.mul, F.add
        self.on = []  # Punktmengen je Gerade
        for L in self.lines:
            s = []
            for i, P in enumerate(pts):
                v = add[add[mul[L[0]][P[0]]][mul[L[1]][P[1]]]][mul[L[2]][P[2]]]
                if v == 0:
                    s.append(i)
            assert len(s) == q + 1
            self.on.append(s)
        n = len(pts)
        assert n == q * q + q + 1
        self.lines_of = [[] for _ in range(n)]
        for li, s in enumerate(self.on):
            for i in s:
                self.lines_of[i].append(li)
        # Verbindungsgerade
        self.join = [[-1] * n for _ in range(n)]
        for li, s in enumerate(self.on):
            for i in s:
                for j in s:
                    if i != j:
                        self.join[i][j] = li
        for i in range(n):
            for j in range(n):
                if i != j:
                    assert self.join[i][j] >= 0

    def norm(self, P):
        F = self.F
        x, y, z = P
        if z:
            iz = F.inv[z]
            return (F.mul[x][iz], F.mul[y][iz], 1)
        if y:
            iy = F.inv[y]
            return (F.mul[x][iy], 1, 0)
        return (1, 0, 0)

    def meet(self, l1, l2):
        s = set(self.on[l1]) & set(self.on[l2])
        assert len(s) == 1
        return next(iter(s))


# ---------------------------------------------------------------- Boegen der Form in einer Lage
def arcs_of_form(G, V, a, b):
    """Alle Boegen der Form der Lage (V, {a, b}): je ein Punkt != V auf jeder sichtbaren Geraden,
    keine drei kollinear. Rueckgabe: Liste von Tupeln von Punktindizes (nach sichtbarer Geraden)."""
    vis = [l for l in G.lines_of[V] if l not in (a, b)]
    q = G.F.q
    assert len(vis) == q - 1
    vpts = [[p for p in G.on[l] if p != V] for l in vis]  # je q Punkte
    pos = {}
    for i, lst in enumerate(vpts):
        for k, p in enumerate(lst):
            pos[p] = (i, k)
    m = len(vis)
    # mt[l][j] = Position des Schnittpunkts der Geraden l mit vis[j] (oder -1, falls l durch V)
    mt = []
    for l in range(len(G.lines)):
        row = [-1] * m
        if V not in G.on[l]:
            for p in G.on[l]:
                if p in pos:
                    i, k = pos[p]
                    row[i] = k
        mt.append(row)
    res = []
    chosen = []
    full = (1 << q) - 1

    def rec(i, forb):
        if i == m:
            res.append(tuple(chosen))
            return
        avail = full & ~forb[i]
        while avail:
            low = avail & -avail
            k = low.bit_length() - 1
            avail ^= low
            p = vpts[i][k]
            nf = forb[:]
            for r in chosen:
                row = mt[G.join[p][r]]
                for j in range(i + 1, m):
                    nf[j] |= 1 << row[j]
            chosen.append(p)
            rec(i + 1, nf)
            chosen.pop()

    rec(0, [0] * m)
    return vis, res


def completion_points(G, K, V, lines):
    """Punkte != V auf den gegebenen Geraden durch V, die K u {V} zu einem (|K|+2)-Bogen ergaenzen
    (keine Sekante von K trifft den Punkt)."""
    cand = set()
    for l in lines:
        for p in G.on[l]:
            if p != V:
                cand.add(p)
    for r, s in itertools.combinations(K, 2):
        for p in G.on[G.join[r][s]]:
            cand.discard(p)
    return cand


def analyse_lage(G, V, a, b, full_tau=True):
    q = G.F.q
    vis, arcs = arcs_of_form(G, V, a, b)
    N = len(arcs)
    cls = {"a": 0, "b": 0, "v": 0, "mehr": 0}
    arc_cls = []
    for K in arcs:
        ca = completion_points(G, K, V, [a])
        cb = completion_points(G, K, V, [b])
        tot = len(ca) + len(cb)
        if tot == 0:
            c = "v"
        elif tot > 1:
            c = "mehr"
        else:
            c = "a" if ca else "b"
        cls[c] += 1
        arc_cls.append(c)
    out = {"N": N, "cls": cls}
    if full_tau:
        cnt = {}
        for K, c in zip(arcs, arc_cls):
            for t in itertools.combinations(sorted(K), 3):
                e = cnt.get(t)
                if e is None:
                    cnt[t] = [1, c]
                else:
                    e[0] += 1
                    e.append(c)
        # alle Tripel auf drei verschiedenen sichtbaren Geraden
        vpts = [[p for p in G.on[l] if p != V] for l in vis]
        n_noncol = n_col = 0
        hist = {}
        bad_mix = 0
        col_hit = 0
        for i, j, k in itertools.combinations(range(len(vis)), 3):
            for p1 in vpts[i]:
                for p2 in vpts[j]:
                    l12 = G.join[p1][p2]
                    for p3 in vpts[k]:
                        t = tuple(sorted((p1, p2, p3)))
                        e = cnt.get(t)
                        c0 = e[0] if e else 0
                        if p3 in G.on[l12]:
                            n_col += 1
                            col_hit += c0
                        else:
                            n_noncol += 1
                            hist[c0] = hist.get(c0, 0) + 1
                            if c0 == 2 and sorted(e[1:]) != ["a", "b"]:
                                bad_mix += 1
        out.update(n_noncol=n_noncol, n_col=n_col, hist=hist, bad_mix=bad_mix, col_hit=col_hit)
    return out


def binom(n, k):
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


def teil_a(qs):
    print("== Teil A: PG(2,q), Standardlage V=(0:1:0), a=[x=0], b=Ferngerade ==")
    ok_all = True
    for q in qs:
        t0 = time.time()
        F = GF(q)
        G = PG2(F)
        V = G.pidx[(0, 1, 0)]
        a = G.pidx[(1, 0, 0)]   # Gerade X = 0
        b = G.pidx[(0, 0, 1)]   # Gerade Z = 0
        assert V in G.on[a] and V in G.on[b]
        r = analyse_lage(G, V, a, b, full_tau=True)
        exp_N = 2 * q * q * (q - 1)
        exp_noncol = binom(q - 1, 3) * (q ** 3 - q ** 2)
        ok = (r["N"] == exp_N and r["cls"] == {"a": q * q * (q - 1), "b": q * q * (q - 1), "v": 0, "mehr": 0}
              and r["n_noncol"] == exp_noncol and r["hist"] == {2: exp_noncol}
              and r["bad_mix"] == 0 and r["col_hit"] == 0)
        ok_all &= ok
        print(f"q={q:2d}: N_Form={r['N']} (2q^2(q-1)={exp_N}), Klassen a/b/v/mehrdeutig="
              f"{r['cls']['a']}/{r['cls']['b']}/{r['cls']['v']}/{r['cls']['mehr']}; "
              f"tau nicht kollinear={r['n_noncol']} (soll {exp_noncol}), Bogenzahl je tau: {r['hist']}, "
              f"Klassenpaar != (a,b): {r['bad_mix']}, kollineare tau mit Bogen: {r['col_hit']} -> "
              f"{'OK' if ok else 'FEHLER'}")
        print(f"  Laufzeit q={q}: {time.time() - t0:.1f} s", file=sys.stderr)
    return ok_all


def teil_b(qs_all, q_sample, nsample, seed):
    print("== Teil B: Lagenunabhaengigkeit ==")
    ok_all = True
    for q in qs_all + [q_sample]:
        t0 = time.time()
        F = GF(q)
        G = PG2(F)
        lagen = []
        for V in range(len(G.pts)):
            for a, b in itertools.combinations(G.lines_of[V], 2):
                lagen.append((V, a, b))
        if q == q_sample and q not in qs_all:
            rng = random.Random(seed)
            lagen = rng.sample(lagen, nsample)
        seen = set()
        for (V, a, b) in lagen:
            r = analyse_lage(G, V, a, b, full_tau=True)
            key = (r["N"], tuple(sorted(r["cls"].items())), tuple(sorted(r["hist"].items())), r["bad_mix"], r["col_hit"])
            seen.add(key)
        exp_N = 2 * q * q * (q - 1)
        ok = len(seen) == 1 and next(iter(seen))[0] == exp_N
        ok_all &= ok
        print(f"q={q}: {len(lagen)} Lagen, verschiedene Kennzeilen: {len(seen)}, Kennzeile: {sorted(seen)[0]} -> "
              f"{'OK' if ok else 'FEHLER'}")
        print(f"  Laufzeit q={q}: {time.time() - t0:.1f} s", file=sys.stderr)
    return ok_all


# ---------------------------------------------------------------- Teil C: RS-Positivkontrolle
def teil_c(qs):
    print("== Teil C: RS-Code [q+1,5]_q, Dreierschnitt, drei Familien in PG(2,q) ==")
    ok_all = True
    for q in qs:
        t0 = time.time()
        F = GF(q)
        assert F.n == 1
        p = q
        cols = list(range(q)) + ["inf"]   # Auswertungspunkte F_q u {inf}
        # alle Codewoerter: f = c0 + c1 x + ... + c4 x^4; Spalte inf = c4
        pw = [[pow(x, e, p) for e in range(5)] for x in range(q)]
        x1, x2, x3 = 0, 1, 2
        X, Y, W = 1, 3, 4 % p
        fam = {"x": [], "y": [], "w": []}
        Z = []
        nwords = 0
        for c in itertools.product(range(q), repeat=5):
            nwords += 1
            w = [sum(ci * pw[x][e] for e, ci in enumerate(c)) % p for x in range(q)] + [c[4]]
            hx, hy, hw = w[x1] == X, w[x2] == Y, w[x3] == W
            s = hx + hy + hw
            if s == 3:
                Z.append(w)
            elif s == 2:
                fam["x" if not hx else ("y" if not hy else "w")].append(w)
        assert nwords == q ** 5
        J = [x for x in cols if x not in (x1, x2, x3)]   # q-2 sichtbare Spalten
        assert len(J) == q - 2
        # Koordinaten: L = Interpolation vom Grad <= 2 durch (x1,X),(x2,Y),(x3,W); c(x) = (x-x1)(x-x2)(x-x3)
        def lag(x):
            tot = 0
            for (xi, yi) in ((x1, X), (x2, Y), (x3, W)):
                num, den = 1, 1
                for (xj, _) in ((x1, X), (x2, Y), (x3, W)):
                    if xj != xi:
                        num = num * (x - xj) % p
                        den = den * (xi - xj) % p
                tot = (tot + yi * num * pow(den, p - 2, p)) % p
            return tot
        Lx = {x: lag(x) for x in range(q)}
        cx = {x: (x - x1) * (x - x2) * (x - x3) % p for x in range(q)}
        G = PG2(F)
        V = G.pidx[(0, 1, 0)]

        def pt(col, sym):
            if col == "inf":
                return G.pidx[G.norm((1, sym, 0))]      # Fernpunkt der Steigung sym
            y = (sym - Lx[col]) * pow(cx[col], p - 2, p) % p
            return G.pidx[(col, y, 1)]

        def as_pts(w):
            return tuple(pt(col, w[col if col != "inf" else q]) for col in J)

        # (i) Woerter von Z sind Geraden ausserhalb von V
        okZ = True
        for w in Z:
            P = as_pts(w)
            l = G.join[P[0]][P[1]]
            okZ &= all(x in G.on[l] for x in P) and V not in G.on[l]
        # sichtbare Geraden und verborgene Geraden durch V
        vis_lines = set(G.join[V][pt(col, 0)] for col in J)
        hidden = [l for l in G.lines_of[V] if l not in vis_lines]
        assert len(vis_lines) == q - 2 and len(hidden) == 3
        hid_of = {G.pidx[(xh, 0, 1)]: xh for xh in (x1, x2, x3)}
        hid_name = {}
        for l in hidden:
            for pp, xh in hid_of.items():
                if pp in G.on[l]:
                    hid_name[l] = xh
        assert len(hid_name) == 3
        fname = {"x": x1, "y": x2, "w": x3}
        all_arcs = {}
        okF = True
        tangent_stats = {}
        for f, words in fam.items():
            okF &= len(words) == q * q * (q - 1)
            for w in words:
                K = as_pts(w)
                # Bogen: keine drei kollinear (V dazu: je sichtbare Gerade ein Punkt)
                for r, s, t in itertools.combinations(K, 3):
                    if t in G.on[G.join[r][s]]:
                        okF = False
                # Ergaenzung zu einem Oval mit Punkten auf zwei verborgenen Geraden; dritte = Tangente in V
                tangents = []
                for h1, h2 in itertools.combinations(hidden, 2):
                    c1 = completion_points(G, K, V, [h1])
                    c2 = completion_points(G, K, V, [h2])
                    for P1 in c1:
                        for P2 in c2:
                            if P2 not in G.on[G.join[P1][V]] and all(
                                    P2 not in G.on[G.join[P1][r]] for r in K):
                                tangents.append([h for h in hidden if h not in (h1, h2)][0])
                tangent_stats.setdefault(f, {})
                key = tuple(sorted(hid_name[h] for h in tangents))
                tangent_stats[f][key] = tangent_stats[f].get(key, 0) + 1
                okF &= tangents == [hl for hl in hidden if hid_name[hl] == fname[f]]
                all_arcs.setdefault(tuple(sorted(K)), []).append(f)
        distinct = len(all_arcs) == 3 * q * q * (q - 1)
        # alle Boegen der Form der Lage mit drei verborgenen Geraden (Tiefensuche wie Teil A)
        vis_sorted = sorted(vis_lines)
        vpts = [[pp for pp in G.on[l] if pp != V] for l in vis_sorted]
        # direkte Tiefensuche auf q-2 Geraden
        m = len(vis_sorted)
        res = []
        chosen = []
        def rec(i):
            if i == m:
                res.append(tuple(sorted(chosen)))
                return
            for pp in vpts[i]:
                good = True
                for r, s in itertools.combinations(chosen, 2):
                    if pp in G.on[G.join[r][s]]:
                        good = False
                        break
                if good:
                    chosen.append(pp)
                    rec(i + 1)
                    chosen.pop()
        rec(0)
        incomplete = set(K for K in res if any(completion_points(G, K, V, [h]) for h in hidden))
        complete_count = len(res) - len(incomplete)
        same = incomplete == set(all_arcs)
        # Tripel: je nicht kollinearem tau genau drei Boegen, einer je Familie, paarweiser Schnitt tau
        cnt = {}
        for K, fs in all_arcs.items():
            for t in itertools.combinations(K, 3):
                cnt.setdefault(t, []).extend(fs)
        hist = {}
        bad = 0
        for t, fs in cnt.items():
            hist[len(fs)] = hist.get(len(fs), 0) + 1
            if sorted(fs) != ["w", "x", "y"]:
                bad += 1
        n_noncol = binom(q - 2, 3) * (q ** 3 - q ** 2)
        ok = okZ and okF and distinct and same and hist == {3: n_noncol} and bad == 0
        ok_all &= ok
        print(f"q={q}: |Z|={len(Z)}, |A_x|,|A_y|,|A_w|={len(fam['x'])},{len(fam['y'])},{len(fam['w'])}; "
              f"Z Geraden: {okZ}; Boegen und Tangente = verborgene Gerade der Familie: {okF} "
              f"(Tangentenstatistik {dict((f, tangent_stats[f]) for f in sorted(tangent_stats))}); "
              f"3q^2(q-1)={3*q*q*(q-1)} verschieden: {distinct}; Boegen der Form der Lage: {len(res)}, "
              f"davon vollstaendig {complete_count}, nicht vollstaendige = Vereinigung der Familien: {same}; "
              f"tau: {hist} (soll {{3: {n_noncol}}}), Familienmuster != (w,x,y): {bad} -> "
              f"{'OK' if ok else 'FEHLER'}")
        print(f"  Laufzeit q={q}: {time.time() - t0:.1f} s", file=sys.stderr)
    return ok_all


# ---------------------------------------------------------------- Teil D: Negativkontrolle Hall(9)
class PlaneFromLines:
    """Ebene aus einer Geradenliste (Punktmengen), etwa aus scripts/fernziel/staerke5_ohne_e/ebenen.py."""

    def __init__(self, geraden, q):
        class _F:
            pass
        self.F = _F()
        self.F.q = q
        self.on = [list(g) for g in geraden]
        n = q * q + q + 1
        assert len(self.on) == n and all(len(g) == q + 1 for g in self.on)
        self.lines_of = [[] for _ in range(n)]
        for li, g in enumerate(self.on):
            for p in g:
                self.lines_of[p].append(li)
        self.join = [[-1] * n for _ in range(n)]
        for li, g in enumerate(self.on):
            for i in g:
                for j in g:
                    if i != j:
                        assert self.join[i][j] == -1
                        self.join[i][j] = li
        self.lines = self.on


def teil_d():
    print("== Teil D: Negativkontrolle, Hall-Ebene der Ordnung 9 (Bau aus staerke5_ohne_e/ebenen.py) ==")
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, "..", "staerke5_ohne_e"))
    import ebenen
    t0 = time.time()
    geraden, q = ebenen.ebene("hall9")
    G = PlaneFromLines(geraden, q)
    V = 0
    rows = {}
    s2_lagen = 0
    for a, b in itertools.combinations(G.lines_of[V], 2):
        vis, arcs = arcs_of_form(G, V, a, b)
        per = {}
        for K in arcs:
            sK = frozenset(K)
            for t in itertools.combinations(sorted(K), 3):
                per.setdefault(t, []).append(sK)
        mx = max((len(v) for v in per.values()), default=0)
        # (S2): drei Boegen durch tau, paarweiser Schnitt genau tau
        n_s2 = n_dreier = 0
        for t, lst in per.items():
            if len(lst) < 3:
                continue
            ts = set(t)
            d = sum(1 for A, B, C in itertools.combinations(lst, 3)
                    if A & B == ts and A & C == ts and B & C == ts)
            n_dreier += d
            n_s2 += d > 0
        if n_s2:
            s2_lagen += 1
        key = (len(arcs), mx, n_s2, n_dreier)
        rows[key] = rows.get(key, 0) + 1
    ok = s2_lagen > 0
    print(f"q=9, Punkt V=0, alle 45 Lagen (V,{{a,b}}): (N_Form, groesste Bogenzahl je tau, Zahl der tau mit drei "
          f"Boegen paarweise genau in tau, Zahl solcher Dreier) -> Anzahl Lagen: {dict(sorted(rows.items()))}; "
          f"Lagen mit (S2)-Tripel: {s2_lagen} -> {'OK' if ok else 'FEHLER'}")
    print(f"  Laufzeit Hall(9): {time.time() - t0:.1f} s", file=sys.stderr)
    return ok


def main():
    t0 = time.time()
    okA = teil_a([5, 7, 9, 11, 13])
    okB = teil_b([5, 7], 9, 30, 20261225)
    okC = teil_c([7, 11, 13])
    okD = teil_d()
    print(f"== Gesamt: Teil A {'OK' if okA else 'FEHLER'}, Teil B {'OK' if okB else 'FEHLER'}, "
          f"Teil C {'OK' if okC else 'FEHLER'}, Teil D {'OK' if okD else 'FEHLER'} ==")
    print(f"Laufzeit gesamt {time.time() - t0:.0f} s", file=sys.stderr)
    return 0 if (okA and okB and okC and okD) else 1


if __name__ == "__main__":
    sys.exit(main())
