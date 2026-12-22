"""Lemma Z, Stapelhoehe der Streuner: die Kugel vom Radius 3 als CNF.

Modell (Bericht LEMMA_Z_STAPELHOEHE_OPUS.md, Abschnitt 2):
  Zeilen von CA(N; q, q+2, q) sind Woerter in [q]^n, n = q+2. Die feste Zeile ist
  s = 0 (Wertepermutation je Spalte). Variable x_p fuer jeden Punkt p mit
  dist(p, s) <= 3 ("p ist Zeile"). x_s = 1.
  (D) Deckung: jede Flaeche (2 freie Richtungen), deren Restwort Abstand <= 1
      von s hat, liegt ganz in der Kugel und traegt >= 1 Zeile.
  (E) geradeneinfach: jede Gerade mit >= 2 Punkten in der Kugel traegt <= 1 Zeile.
  (T) t_w <= T fuer Aussenpunkte w: dist(w,s) <= 2 alle n Achsen, dist 3 nur die
      drei Achsen in der Kugel (untere Schranke fuer t_w). Nur wenn T angegeben.
  (M) m_F <= (q+1)/2 fuer Flaechen ganz in der Kugel (Satz 4, Klasse t_w <= 2).
      Nur mit --mbound.
  (W) fuer jeden Wuerfel C der Liste (3 freie Richtungen, Restwort = s):
      C traegt das Grenzprofil (Satz 4.1): in jeder der drei Parallelklassen hat
      genau eine Ebene h = (q+1)/2 Zeilen, alle anderen genau 1; s liegt auf
      keiner der drei schweren Ebenen (s ist Streuner).
      Mit --heavy g1,g2,..: schwere Ebenen haben eine der Groessen g (in allen drei
      Klassen dieselbe, k_C = g - 1); Fables eta > 0 entspricht g < (q+1)/2.
  (N) mit --nabe: s ist die einzige Zeile auf allen C(n,2) Flaechen durch s.
  --radius R (Standard 3): Kugel vom Radius R; Geraden mit Basisabstand <= R-1,
      Flaechen mit Restwortabstand <= R-2, (T) volle Achsen bis Abstand R-1.
  (A) mit --closure: jeder weitere Wuerfel ganz in der Kugel (Restwortabstand
      <= R-3) ist lateinisch (k_C = 0) oder traegt das Grenzprofil (eine schwere
      Ebene je Klasse mit Groesse aus --heavy, alle anderen Ebenen genau 1).
Ausgabe: DIMACS auf stdout, Kommentarzeilen "c var <id> <punkt>" fuer die x_p.
Nur Standardbibliothek. Deterministisch.
"""
import argparse
import sys
from itertools import combinations, product


def ball_points(q, n, r):
    pts = []
    for k in range(r + 1):
        for supp in combinations(range(n), k):
            for vals in product(range(1, q), repeat=k):
                p = [0] * n
                for c, v in zip(supp, vals):
                    p[c] = v
                pts.append(tuple(p))
    return pts


class CNF:
    def __init__(self):
        self.nv = 0
        self.cl = []

    def new(self):
        self.nv += 1
        return self.nv

    def add(self, c):
        self.cl.append(list(c))

    def totalizer(self, lits, K):
        """Unaere Ausgaben r[1..L], L = min(len, K): r[j] <=> sum(lits) >= j (fuer j <= L)."""
        if len(lits) == 0:
            return []
        if len(lits) == 1:
            return [lits[0]]
        mid = len(lits) // 2
        a = self.totalizer(lits[:mid], K)
        b = self.totalizer(lits[mid:], K)
        L = min(len(a) + len(b), K)
        r = [self.new() for _ in range(L)]
        A, Bn = len(a), len(b)
        for i in range(A + 1):
            for j in range(Bn + 1):
                k = i + j
                if 1 <= k:  # a_i & b_j -> r_min(k,L)
                    c = []
                    if i:
                        c.append(-a[i - 1])
                    if j:
                        c.append(-b[j - 1])
                    c.append(r[min(k, L) - 1])
                    self.add(c)
                k1 = i + j + 1  # r_k1 -> a_{i+1} | b_{j+1}
                if k1 <= L:
                    c = [-r[k1 - 1]]
                    if i + 1 <= A:
                        c.append(a[i])
                    if j + 1 <= Bn:
                        c.append(b[j])
                    self.add(c)
        return r

    def amo(self, lits):
        for a, b in combinations(lits, 2):
            self.add([-a, -b])


def stack_cubes(n, k):
    return [(0, 1, l) for l in range(2, 2 + k)]


def all_cubes(n):
    return list(combinations(range(n), 3))


def build(q, cubes, T=None, mbound=False, heavy=None, nabe=False, radius=3, closure=False):
    n = q + 2
    h = (q + 1) // 2
    assert q % 2 == 1 and q >= 3
    heavy = sorted(heavy or [h])
    assert all(2 <= hh <= q for hh in heavy)
    R = radius
    pts = ball_points(q, n, R)
    var = {}
    f = CNF()
    for p in pts:
        var[p] = f.new()
    s = (0,) * n
    f.add([var[s]])
    dist = lambda p: sum(1 for v in p if v)
    # (E) Geraden
    for i in range(n):
        for base in ball_points(q, n - 1, R - 1):
            L = [base[:i] + (v,) + base[i:] for v in range(q)]
            f.amo([var[p] for p in L])
    # (D), (M) Flaechen mit Restwort-Abstand <= 1
    for i, j in combinations(range(n), 2):
        for rest in ball_points(q, n - 2, R - 2):
            F = []
            for a in range(q):
                for b in range(q):
                    p = list(rest)
                    p.insert(i, a)
                    p.insert(j, b)
                    F.append(var[tuple(p)])
            f.add(F)
            if mbound:
                r = f.totalizer(F, h + 1)
                f.add([-r[h]])
    # (T)
    if T is not None:
        for w in pts:
            if w == s:
                continue
            dw = dist(w)
            nb = []
            for i in range(n):
                if dw == R and w[i] == 0:
                    continue
                for v in range(q):
                    if v != w[i]:
                        nb.append(var[w[:i] + (v,) + w[i + 1:]])
            if len(nb) > T:
                r = f.totalizer(nb, T + 1)
                f.add([-r[T]])
    # (N) Nabe: alle Flaechen durch s tragen nur s
    if nabe:
        for p in pts:
            if p != s and dist(p) <= 2:
                f.add([-var[p]])
    # (W) Wuerfel
    for D in cubes:
        cube = [p for p in pts if all(p[c] == 0 for c in range(n) if c not in D)]
        assert len(cube) == q ** 3 and D in all_cubes(n)
        # Groesse der schweren Ebenen, gleich in allen drei Klassen (k_C = groesse - 1)
        gs = [f.new() for _ in heavy]
        f.add(gs)
        f.amo(gs)
        for c in D:
            # s-Ebene: nur s
            for p in cube:
                if p[c] == 0 and p != s:
                    f.add([-var[p]])
            ys = [f.new() for _ in range(1, q)]
            f.add(ys)
            f.amo(ys)
            for v, y in zip(range(1, q), ys):
                P = [var[p] for p in cube if p[c] == v]
                r = f.totalizer(P, max(heavy) + 1)
                f.add([r[0]])                 # >= 1
                f.add([y, -r[1]])             # nicht schwer -> genau 1
                for g, hh in zip(gs, heavy):  # schwer -> genau hh
                    f.add([-y, -g, r[hh - 1]])
                    f.add([-y, -g, -r[hh]])
    # (A) Abschluss: jeder Wuerfel ganz in der Kugel (Restwort-Abstand <= R-3), der nicht
    # in der Liste steht, ist lateinisch (k_C = 0) oder traegt das Grenzprofil mit einer
    # Groesse aus heavy (s darf dort auf einer schweren Ebene liegen).
    if closure:
        listed = set(cubes)
        for D in all_cubes(n):
            others = [c for c in range(n) if c not in D]
            for rest in ball_points(q, n - 3, R - 3):
                if D in listed and not any(rest):
                    continue
                cube = []
                for a in range(q):
                    for b in range(q):
                        for c3 in range(q):
                            p = [0] * n
                            for c, v in zip(others, rest):
                                p[c] = v
                            p[D[0]], p[D[1]], p[D[2]] = a, b, c3
                            cube.append(tuple(p))
                z0 = f.new()  # lateinisch
                gs = [f.new() for _ in heavy]
                f.add([z0] + gs)
                f.amo([z0] + gs)
                for c in D:
                    ys = [f.new() for _ in range(q)]
                    f.add(ys)
                    f.amo(ys)
                    for v, y in zip(range(q), ys):
                        P = [var[p] for p in cube if p[c] == v]
                        r = f.totalizer(P, max(heavy) + 1)
                        f.add([r[0]])
                        f.add([y, -r[1]])
                        f.add([-z0, -r[1]])
                        for g, hh in zip(gs, heavy):
                            f.add([-y, -g, r[hh - 1]])
                            f.add([-y, -g, -r[hh]])
    return f, var


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("--stack", type=int, help="k Wuerfel {0,1,l}, l = 2..k+1 (gemeinsame Flaeche {0,1})")
    ap.add_argument("--ball", action="store_true", help="alle C(n,3) Wuerfel durch s")
    ap.add_argument("--T", type=int, default=None)
    ap.add_argument("--mbound", action="store_true")
    ap.add_argument("--heavy", default=None, help="zulaessige Groessen der schweren Ebenen, z. B. 2,3 (Standard (q+1)/2)")
    ap.add_argument("--nabe", action="store_true", help="alle Flaechen durch s einfach belegt")
    ap.add_argument("--radius", type=int, default=3)
    ap.add_argument("--closure", action="store_true", help="alle Wuerfel der Kugel lateinisch oder Grenzprofil")
    a = ap.parse_args()
    n = a.q + 2
    cubes = all_cubes(n) if a.ball else stack_cubes(n, a.stack or 0)
    heavy = [int(x) for x in a.heavy.split(',')] if a.heavy else None
    f, var = build(a.q, cubes, a.T, a.mbound, heavy, a.nabe, a.radius, a.closure)
    out = sys.stdout
    out.write(f"c lemma_z_stapelhoehe q={a.q} cubes={cubes} T={a.T} mbound={a.mbound} heavy={heavy} nabe={a.nabe} radius={a.radius} closure={a.closure}\n")
    for p, v in var.items():
        out.write(f"c var {v} {''.join(map(str, p))}\n")
    out.write(f"p cnf {f.nv} {len(f.cl)}\n")
    for c in f.cl:
        out.write(" ".join(map(str, c)) + " 0\n")


if __name__ == "__main__":
    main()
