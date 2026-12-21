#!/usr/bin/env python3
"""Kontrollen zu docs/fernziel/R4_MDS_PRIM_FABLE.md. Nur Standardbibliothek.

Teil 1: Zweitprogramm zur Bueschel-Reinheit (unabhaengig von pencil.c), kleine Faelle.
Teil 2: Bogenbahnen unter der Gruppe der Zentralkollineationen mit Zentrum V.
Teil 3: Gram-Matrix der Charakterfunktionen (Beweis von Satz 2, Diagonaldominanz).
Teil 4: Nichtdesarguessche Netze von Primzahlordnung mit (p+1)/2 Klassen
        (quadratische Orthomorphismen), Richtungszahl (p+3)/2.
Teil 5: Starrheitslemma und Hebungslemma an Zufallsbeispielen.
"""
import cmath
import itertools
import random
import sys


# ---------------------------------------------------------------- Teil 1
def arcs_through(q, P, x1, x2):
    """Alle k: P -> F_q mit k(x1) = k(x2) = 0, sonst != 0, Graph ohne drei kollineare Punkte."""
    rest = [x for x in P if x not in (x1, x2)]
    out = []

    def rec(pts, j):
        if j == len(rest):
            out.append(tuple(y for (_, y) in pts[2:]))
            return
        x = rest[j]
        for y in range(1, q):
            ok = True
            for (a, b) in itertools.combinations(pts, 2):
                if ((b[1] - a[1]) * (x - a[0]) - (y - a[1]) * (b[0] - a[0])) % q == 0:
                    ok = False
                    break
            if ok:
                rec(pts + [(x, y)], j + 1)

    rec([(x1, 0), (x2, 0)], 0)
    return rest, out


def tilings(q, rest, arcs):
    """Zahl der Auswahlen von q-1 Boegen, die jeden Punkt (x, y), y != 0, genau einmal treffen."""
    n = len(rest)
    by_point = {}
    for a in arcs:
        for j, y in enumerate(a):
            by_point.setdefault((j, y), []).append(a)
    count = 0

    def rec(used, chosen):
        nonlocal count
        if len(chosen) == q - 1:
            count += 1
            return
        # freier Punkt mit den wenigsten Kandidaten
        best = None
        for j in range(n):
            for y in range(1, q):
                if (j, y) in used:
                    continue
                cand = [a for a in by_point.get((j, y), ())
                        if all((i, a[i]) not in used for i in range(n))]
                if best is None or len(cand) < len(best):
                    best = cand
                    if not cand:
                        return
        for a in best:
            add = {(i, a[i]) for i in range(n)}
            rec(used | add, chosen + [a])

    rec(frozenset(), [])
    return count


def teil1():
    print("Teil 1: Bueschel-Reinheit, Zweitprogramm")
    for q, Z, pairs in [(7, [0], [(1, 2), (1, 3), (1, 6)]),
                        (7, [0, 1], [(2, 3), (2, 4), (3, 5)]),
                        (11, [0], [(1, 2), (1, 10)]),
                        (11, [0, 1], [(2, 3), (2, 4), (2, 6), (2, 8), (3, 4), (3, 5), (3, 7), (3, 9)])]:
        P = [x for x in range(q) if x not in Z]
        for (x1, x2) in pairs:
            rest, arcs = arcs_through(q, P, x1, x2)
            pure = len(arcs) // (q - 1)
            til = tilings(q, rest, arcs)
            print(f"  q={q} Z={Z} Paar=({x1},{x2}): Boegen {len(arcs)}, rein {pure}, "
                  f"Ueberdeckungen {til} -> {'rein' if til == pure else 'UNREIN'}")


# ---------------------------------------------------------------- Teil 2
def all_graph_arcs(q, P):
    out = []

    def rec(pts, j):
        if j == len(P):
            out.append(tuple(y for (_, y) in pts))
            return
        x = P[j]
        for y in range(q):
            if all(((b[1] - a[1]) * (x - a[0]) - (y - a[1]) * (b[0] - a[0])) % q
                   for (a, b) in itertools.combinations(pts, 2)):
                rec(pts + [(x, y)], j + 1)

    rec([], 0)
    return out


def on_conic(q, P, f):
    """Liegt der Graph mit V = (0:1:0) auf einem Kegelschnitt y*(b x + e) = a x^2 + d x + c?"""
    # lineares System in (a, d, c, b, e): a x^2 + d x + c - y b x - y e = 0, Rang < 5 noetig
    rows = [[x * x % q, x, 1, (-y * x) % q, (-y) % q] for x, y in zip(P, f)]
    rank = 0
    rows = [r[:] for r in rows]
    for col in range(5):
        piv = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][col], q - 2, q)
        rows[rank] = [v * inv % q for v in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                c = rows[i][col]
                rows[i] = [(v - c * w) % q for v, w in zip(rows[i], rows[rank])]
        rank += 1
    return rank < 5


def teil2():
    print("Teil 2: Graphboegen ueber P und ihre Bahnen unter Gamma_V (Ordnung (q-1) q^2)")
    for q, Z in [(7, []), (7, [0]), (11, []), (11, [0]), (11, [0, 1])]:
        P = [x for x in range(q) if x not in Z]
        arcs = all_graph_arcs(q, P)
        con = sum(on_conic(q, P, f) for f in arcs)
        size = (q - 1) * q * q
        print(f"  q={q} |P|={len(P)}: Boegen {len(arcs)} = {len(arcs) / size:g} Bahnen, "
              f"davon auf Kegelschnitten {con} = {con / size:g} Bahnen, "
              f"freie Geraden durch V: {q + 1 - len(P)}")


# ---------------------------------------------------------------- Teil 3
def teil3():
    print("Teil 3: Gram-Matrix der Funktionen chi^-1(L(x)) auf P' (Diagonaldominanz fuer r^2 + 1 < q)")
    random.seed(1)
    for q in (11, 13, 17, 19, 23, 29):
        g = next(a for a in range(2, q) if len({pow(a, e, q) for e in range(q - 1)}) == q - 1)
        log = {pow(g, e, q): e for e in range(q - 1)}
        r = 2
        while (r + 1) ** 2 + 1 < q:
            r += 1
        worst = None
        for _ in range(20):
            Z = random.sample(range(q), r - 1)
            P = [x for x in range(q) if x not in Z]
            x1, x2 = random.sample(P, 2)
            Pp = [x for x in P if x not in (x1, x2)]
            for j in range(1, q - 1):
                def phi(z, x):
                    if z is None:
                        return 1.0
                    return cmath.exp(-2j * cmath.pi * j * log[(x - z) % q] / (q - 1))
                Ls = [None] + Z
                diag = len(Pp)
                for a in Ls:
                    off = sum(abs(sum(phi(a, x) * phi(b, x).conjugate() for x in Pp)) for b in Ls if b != a)
                    if worst is None or diag - off < worst:
                        worst = diag - off
        print(f"  q={q}, r={r} (r^2+1={r * r + 1}): kleinster Wert Diagonale - Zeilensumme = {worst:.3f} "
              f"(Schranke q-1-r-r(r-1) = {q - 1 - r * r}) -> {'ok' if worst > 0 else 'VERLETZT'}")


# ---------------------------------------------------------------- Teil 4
def teil4():
    print("Teil 4: nichtdesarguessche Netze der Ordnung p mit (p+1)/2 Klassen")
    for p in (7, 11, 13, 17, 19, 23):
        sq = {x * x % p for x in range(1, p)}
        A, B = next((a, b) for a in range(2, p) for b in range(a + 1, p)
                    if a * b % p in sq and (a - 1) * (b - 1) % p in sq)
        theta = [(A if x in sq else B) * x % p for x in range(p)]
        Cs = [c for c in range(2, p) if c not in (A, B) and (A - c) * (B - c) % p in sq]
        fams = [list(range(p)), theta] + [[c * x % p for x in range(p)] for c in Cs]
        # Klassen: x = c; y = c; y = phi(x) + c fuer phi in fams
        lines = [[frozenset((c, y) for y in range(p)) for c in range(p)],
                 [frozenset((x, c) for x in range(p)) for c in range(p)]]
        for phi in fams:
            lines.append([frozenset((x, (phi[x] + c) % p) for x in range(p)) for c in range(p)])
        ok = all(len(l1 & l2) == 1 for i in range(len(lines)) for j in range(i + 1, len(lines))
                 for l1 in lines[i] for l2 in lines[j])
        dirs = {(theta[x] - theta[y]) * pow(x - y, p - 2, p) % p for x in range(p) for y in range(p) if x != y}
        missing = sorted(set(range(p)) - dirs)
        print(f"  p={p}: [A,B]=[{A},{B}], lineare Klassen C={Cs}, Grad {len(lines)} (soll {(p + 1) // 2}), "
              f"Netzaxiom {'ok' if ok else 'VERLETZT'}; theta bestimmt {len(dirs)} Richtungen "
              f"(soll {(p + 3) // 2}), frei: {missing} und unendlich")


# ---------------------------------------------------------------- Teil 5
def rand_mds(p, n, k, rng):
    """Erzeugermatrix eines GRS-Codes [n, k] ueber F_p (n <= p), systematisch nicht noetig."""
    xs = rng.sample(range(p), n)
    mult = [rng.randrange(1, p) for _ in range(n)]
    return [[mult[j] * pow(xs[j], i, p) % p for j in range(n)] for i in range(k)]


def words(G, p):
    k, n = len(G), len(G[0])
    return {tuple(sum(m[i] * G[i][j] for i in range(k)) % p for j in range(n))
            for m in itertools.product(range(p), repeat=k)}


def teil5():
    print("Teil 5: Starrheitslemma (Symbolpermutationen zwischen linearen MDS-Codes sind affin)")
    rng = random.Random(5)
    for p, n, k in [(5, 4, 2), (5, 5, 3), (7, 4, 2), (7, 5, 2)]:
        G = rand_mds(p, n, k, rng)
        W = words(G, p)
        affine = other = 0
        # alle Symbolpermutationen der Form: Spalte 0 beliebig mit sigma(0) = 0, sigma(1) = 1,
        # uebrige Spalten so, dass das Bild wieder ein linearer Code sein kann, sind zu viele;
        # daher Stichprobe: zufaellige Permutationen je Spalte, Test auf Linearitaet des Bildes.
        trials = 20000
        for _ in range(trials):
            perms = []
            for j in range(n):
                if rng.random() < 0.5:
                    a, b = rng.randrange(1, p), rng.randrange(p)
                    perms.append([(a * x + b) % p for x in range(p)])
                else:
                    s = list(range(p))
                    rng.shuffle(s)
                    perms.append(s)
            img = {tuple(perms[j][w[j]] for j in range(n)) for w in W}
            z = next(iter(img))
            shifted = {tuple((a - b) % p for a, b in zip(w, z)) for w in img}
            lin = all(tuple((a + b) % p for a, b in zip(u, v)) in shifted
                      for u in itertools.islice(shifted, 12) for v in itertools.islice(shifted, 12))
            if lin:
                lin = all(tuple((a + b) % p for a, b in zip(u, v)) in shifted for u in shifted for v in shifted)
            is_aff = all(all((s[x] - s[0]) % p == (s[1] - s[0]) * x % p for x in range(p)) for s in perms)
            if lin and is_aff:
                affine += 1
            elif lin:
                other += 1
        print(f"  [{n},{k}]_{p}: {trials} Stichproben, Bild affin-linear bei affinen Permutationen: {affine}, "
              f"bei nicht affinen: {other} (soll 0)")


if __name__ == "__main__":
    teil1()
    teil2()
    teil3()
    teil4()
    teil5()
    sys.stdout.flush()
