#!/usr/bin/env python3
"""Kontrollen zu docs/fernziel/P11_FOLGEN_OPUS.md (nur Standardbibliothek).

Teil A: Bedingungen von Satz 3 (Nr. 333) fuer p = 11, 13 und t = 4..p-2.
Teil B: Fixstruktur aller Kollineationen der Ordnung p einer p-Sylowgruppe von
        PGL(3, p), p = 5, 7, 11: Elation (p+1 Fixpunkte auf einer Geraden) oder
        genau eine Fixfahne.
Teil C: Lemma E an einem Beispiel: In PG(2, p) ist jedes 3-Netz aus drei
        Punkten einer Geraden zu Z_p isotop; Gegenprobe: Gruppentest erkennt
        nichtgruppenisotope Quadrate.
Teil D: Kopplung in t+1 Spalten ist leer: reduzible (t)-aere Quasigruppen der
        Ordnung p = 7, 11 (t = 4, 5), deren saemtliche Zweierschnitt-Tripel
        nicht gruppenisotop sind.
"""
import itertools
import random
import sys


# ---------------------------------------------------------------- Gruppentest
def is_group_isotopic(L):
    """L: n x n Liste, L[r][c] Symbol. Wahr genau dann, wenn L zu einer
    Gruppentafel isotop ist (Albert: ein Loop-Isotop ist dann eine Gruppe,
    und jedes Loop-Isotop ist isomorph; es genuegt also eines zu pruefen)."""
    n = len(L)
    # Loop-Isotop mit Hauptelement (Zeile 0, Spalte 0):
    # x o y = L[R(x)][C(y)], R(x) = Zeile mit L[R(x)][0] = x, C(y) = Spalte mit L[0][C(y)] = y
    R = [0] * n
    C = [0] * n
    for r in range(n):
        R[L[r][0]] = r
    for c in range(n):
        C[L[0][c]] = c
    op = [[L[R[x]][C[y]] for y in range(n)] for x in range(n)]
    for a in range(n):
        for b in range(n):
            ab = op[a][b]
            for c in range(n):
                if op[ab][c] != op[a][op[b][c]]:
                    return False
    return True


def is_latin(L):
    n = len(L)
    S = set(range(n))
    return all(set(row) == S for row in L) and all(set(L[r][c] for r in range(n)) == S for c in range(n))


def random_latin(n, rng, steps=None):
    """Jacobson-Matthews-Markovkette, Start Z_n."""
    if steps is None:
        steps = 50 * n ** 3
    # Inzidenzwuerfel als Mengen-Darstellung: proper/improper
    M = [[[0] * n for _ in range(n)] for _ in range(n)]
    for r in range(n):
        for c in range(n):
            M[r][c][(r + c) % n] = 1
    improper = None
    for _ in range(steps):
        if improper is None:
            while True:
                r, c, s = rng.randrange(n), rng.randrange(n), rng.randrange(n)
                if M[r][c][s] == 0:
                    break
            r2 = next(x for x in range(n) if M[x][c][s] == 1)
            c2 = next(x for x in range(n) if M[r][x][s] == 1)
            s2 = next(x for x in range(n) if M[r][c][x] == 1)
        else:
            r, c, s = improper
            r2 = rng.choice([x for x in range(n) if M[x][c][s] == 1])
            c2 = rng.choice([x for x in range(n) if M[r][x][s] == 1])
            s2 = rng.choice([x for x in range(n) if M[r][c][x] == 1])
        M[r][c][s] += 1
        M[r][c2][s2] += 1
        M[r2][c][s2] += 1
        M[r2][c2][s] += 1
        M[r][c][s2] -= 1
        M[r][c2][s] -= 1
        M[r2][c][s] -= 1
        M[r2][c2][s2] -= 1
        improper = (r2, c2, s2) if M[r2][c2][s2] < 0 else None
    while improper is not None:  # zu Ende laufen lassen
        r, c, s = improper
        r2 = rng.choice([x for x in range(n) if M[x][c][s] == 1])
        c2 = rng.choice([x for x in range(n) if M[r][x][s] == 1])
        s2 = rng.choice([x for x in range(n) if M[r][c][x] == 1])
        for (a, b, d, e) in ((r, c, s, 1), (r, c2, s2, 1), (r2, c, s2, 1), (r2, c2, s, 1),
                             (r, c, s2, -1), (r, c2, s, -1), (r2, c, s, -1), (r2, c2, s2, -1)):
            M[a][b][d] += e
        improper = (r2, c2, s2) if M[r2][c2][s2] < 0 else None
    L = [[next(s for s in range(n) if M[r][c][s] == 1) for c in range(n)] for r in range(n)]
    assert is_latin(L)
    return L


# ---------------------------------------------------------------- Teil A
def teil_a():
    print("== Teil A: Satz 3 (Nr. 333) fuer (p+2, p^t, p+3-t), Zweierschnitt mit p+4-t Klassen")
    # Belegstand R(p, m) laut R4_MDS_PRIM_FABLE.md §2.5/2.6 (Segre: m >= p; gerechnet darunter)
    R = {11: {12: "Segre", 11: "Segre", 10: "B-r, zwei Programme", 9: "B-r, ein Programm",
              8: "offen (nicht gelaufen)"},
         13: {14: "Segre", 13: "Segre", 12: "B-r, zwei Programme", 11: "B-r, ein Programm",
              10: "offen (nicht gelaufen)"}}
    # Schwelle "zyklisches Tripel => desarguessch": p = 11 ab 7 Klassen (Nr. 348 + 343);
    # p = 13: nur Nr. 343 (zwei zyklische Tripel mit gemeinsamem Paar, ab 9 Klassen)
    for p in (11, 13):
        for t in range(4, p - 1):
            k = p + 4 - t
            d = p + 3 - t
            m = d + 2
            lemma_d = (p + 1 - d) < (p + 3) / 2
            rstat = R[p].get(m, "offen")
            if p == 11:
                zyk = "ja (Nr. 348)" if k >= 7 else ("nein: Nr. 347-Netze" if k == 6 else "nein")
            else:
                zyk = "nur zwei Tripel mit Paar (Nr. 343)" if k >= 9 else "nein"
            folg = lemma_d and d >= 4 and not rstat.startswith("offen")
            print(f"p={p:2d} t={t:2d} Klassen={k:2d} d={d:2d} m=d+2={m:2d} "
                  f"Lemma-D-Bedingung={'ja' if lemma_d else 'nein'} R(p,m)={rstat:26s} "
                  f"desarg.ZS=>Widerspruch={'ja' if folg else 'nein'}  zykl.Tripel=>desarg.: {zyk}")
    print()


# ---------------------------------------------------------------- Teil B
def proj_points(p):
    pts = []
    for x in range(p):
        for y in range(p):
            pts.append((x, y, 1))
    for x in range(p):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    return pts


def normalize(v, p):
    for i in (2, 1, 0):
        if v[i] % p:
            inv = pow(v[i], p - 2, p)
            return tuple((a * inv) % p for a in v)
    raise ValueError


def teil_b():
    print("== Teil B: Fixstruktur der Elemente der Ordnung p in PGL(3,p) (obere Unitriangularmatrizen = p-Sylow)")
    for p in (5, 7, 11):
        pts = proj_points(p)
        idx = {P: i for i, P in enumerate(pts)}
        lines = pts  # dual: Gerade [a,b,c] mit a x + b y + c z = 0
        typen = {}
        for a, b, c in itertools.product(range(p), repeat=3):
            if (a, b, c) == (0, 0, 0):
                continue
            # Matrix [[1,a,b],[0,1,c],[0,0,1]] wirkt auf Spaltenvektoren
            def img(P):
                x, y, z = P
                return normalize(((x + a * y + b * z) % p, (y + c * z) % p, z % p), p)
            fixp = [P for P in pts if img(P) == P]
            # Fixgeraden: Bild einer Geraden l ist l * M^{-1}; Fixgerade gdw. alle Punkte auf l -> l
            fixl = []
            for l in lines:
                on = [P for P in pts if (l[0] * P[0] + l[1] * P[1] + l[2] * P[2]) % p == 0]
                if all(((l[0] * Q[0] + l[1] * Q[1] + l[2] * Q[2]) % p == 0) for Q in map(img, on)):
                    fixl.append(l)
            nf, nl = len(fixp), len(fixl)
            if nf == p + 1:
                # Elation: Fixpunkte kollinear, Fixgeraden kopunktal, Zentrum auf Achse
                typ = "Elation"
                ok = any(all((l[0] * P[0] + l[1] * P[1] + l[2] * P[2]) % p == 0 for P in fixp) for l in fixl)
                assert ok and nl == p + 1
            elif nf == 1:
                typ = "eine Fixfahne"
                assert nl == 1
                l, P = fixl[0], fixp[0]
                assert (l[0] * P[0] + l[1] * P[1] + l[2] * P[2]) % p == 0
            else:
                typ = f"anders ({nf},{nl})"
            typen[typ] = typen.get(typ, 0) + 1
        print(f"p={p:2d}: {sum(typen.values())} Elemente der Ordnung p: {typen}")
    print()


# ---------------------------------------------------------------- Teil C
def teil_c(rng):
    print("== Teil C: Gruppentest-Kalibrierung und Lemma E in PG(2,p)")
    for p in (7, 11):
        # 3-Netze aus drei Punkten der Ferngeraden von AG(2,p): Steigungen m1,m2,m3 (inkl. inf)
        slopes = list(range(p)) + ["inf"]
        cnt = 0
        allg = True
        for trip in itertools.combinations(slopes, 3):
            # Punkte (x,y); Linie der Klasse m: y - m x (m endlich) bzw. x (m = inf)
            def lab(m, x, y):
                return x if m == "inf" else (y - m * x) % p
            m1, m2, m3 = trip
            L = [[None] * p for _ in range(p)]
            for x in range(p):
                for y in range(p):
                    L[lab(m1, x, y)][lab(m2, x, y)] = lab(m3, x, y)
            assert is_latin(L)
            allg &= is_group_isotopic(L)
            cnt += 1
        rnd = [random_latin(p, rng) for _ in range(20)]
        ng = sum(1 for L in rnd if not is_group_isotopic(L))
        print(f"p={p:2d}: {cnt} Tripel von Richtungen in AG(2,p), alle zu Z_p isotop: {allg}; "
              f"Zufallsquadrate (Jacobson-Matthews) nicht gruppenisotop: {ng}/20")
    print()


# ---------------------------------------------------------------- Teil D
def teil_d(rng):
    print("== Teil D: Kopplung in t+1 Spalten erzwingt nichts (reduzible Quasigruppen)")
    for p in (7, 11):
        while True:
            Ls = [random_latin(p, rng) for _ in range(4)]
            if not any(is_group_isotopic(L) for L in Ls):
                break
        for t in (4, 5):
            # F(x_1..x_t) = L_{t-1}( ... L_2(L_1(x_1,x_2),x_3) ..., x_t), Ausgabespalte x_{t+1}
            def F(xs):
                v = Ls[0][xs[0]][xs[1]]
                for j in range(2, t):
                    v = Ls[j - 1][v][xs[j]]
                return v
            ncols = t + 1
            words = []
            for xs in itertools.product(range(p), repeat=t):
                words.append(xs + (F(xs),))
            # OA-Pruefung: jede t-Menge von Spalten bijektiv
            for S in itertools.combinations(range(ncols), t):
                assert len({tuple(w[i] for i in S) for w in words}) == p ** t
            # alle Zweierschnitt-Tripel: t-2 Spalten fest, 3 frei
            tests = 0
            schlecht = 0
            for fix in itertools.combinations(range(ncols), t - 2):
                free = [i for i in range(ncols) if i not in fix]
                buckets = {}
                for w in words:
                    buckets.setdefault(tuple(w[i] for i in fix), []).append(w)
                for key, ws in buckets.items():
                    assert len(ws) == p * p
                    a, b, c = free
                    L = [[None] * p for _ in range(p)]
                    for w in ws:
                        L[w[a]][w[b]] = w[c]
                    assert is_latin(L)
                    tests += 1
                    if is_group_isotopic(L):
                        schlecht += 1
            print(f"p={p:2d} t={t}: Code ({ncols}, {p}^{t}, 2), {tests} Zweierschnitt-Tripel, "
                  f"davon zu Z_p isotop: {schlecht}")
    print()


def main():
    seed = 20261221
    rng = random.Random(seed)
    print(f"seed {seed}")
    teil_a()
    teil_b()
    teil_c(rng)
    teil_d(rng)
    print("fertig")


if __name__ == "__main__":
    main()
