#!/usr/bin/env python3
"""Stufe 4: Kugelbild der Schubfach-Hierarchie.

Huelle L = {x in F_q^r : x_1 + ... + x_r = 0} (lineare Huelle, r-Flach).
Fuer a in F_q^r \\ L sei B(a) die Menge der r Punkte von L im Hamming-Abstand 1
von a (in jeder Koordinate genau einer).  Fuer S ⊆ L sei k(a) = |B(a) ∩ S|.

Kugelbild (Bericht §1):  (p, m) mit p in L \\ S ist genau dann bedient, wenn
auf der Achsengerade durch p in Richtung m ein a != p mit k(a) >= 2 liegt.

Dieses Modul zaehlt alles ohne Loeser.  Es ist unabhaengig von
scripts/fernziel/schubfach2/flach.py geschrieben; satz5_check.py vergleicht
beide Zaehler.  Nur Standardbibliothek.
"""
from itertools import combinations, product


# ------------------------------------------------------------------ Koerper
def koerper(q):
    """Additions- und Multiplikationstafel von F_q fuer q in {prim, 4, 8, 9}."""
    prim = all(q % d for d in range(2, q)) and q > 1
    if prim:
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        return add, mul
    if q in (4, 8):
        h = 2 if q == 4 else 3
        mod = 0b111 if q == 4 else 0b1011  # x^2+x+1, x^3+x+1

        def m(a, b):
            r = 0
            for i in range(h):
                if (b >> i) & 1:
                    r ^= a << i
            for i in range(2 * h - 2, h - 1, -1):
                if (r >> i) & 1:
                    r ^= mod << (i - h)
            return r
        add = [[a ^ b for b in range(q)] for a in range(q)]
        mul = [[m(a, b) for b in range(q)] for a in range(q)]
        return add, mul
    if q == 9:  # F_3[i], i^2 = -1; Element a0 + 3*a1
        def sp(a):
            return a % 3, a // 3

        def ad(a, b):
            (a0, a1), (b0, b1) = sp(a), sp(b)
            return (a0 + b0) % 3 + 3 * ((a1 + b1) % 3)

        def m(a, b):
            (a0, a1), (b0, b1) = sp(a), sp(b)
            return (a0 * b0 - a1 * b1) % 3 + 3 * ((a0 * b1 + a1 * b0) % 3)
        add = [[ad(a, b) for b in range(q)] for a in range(q)]
        mul = [[m(a, b) for b in range(q)] for a in range(q)]
        return add, mul
    raise ValueError(q)


class Huelle:
    """Lineare Huelle {sum x_i = 0} in F_q^r mit allen Inzidenzen."""

    def __init__(self, q, r):
        self.q, self.r = q, r
        self.add, self.mul = koerper(q)
        add = self.add
        self.neg = [next(b for b in range(q) if add[a][b] == 0)
                    for a in range(q)]
        self.inv = [0] + [next(b for b in range(q) if self.mul[a][b] == 1)
                          for a in range(1, q)]
        L, A = [], []
        for x in product(range(q), repeat=r):
            t = 0
            for c in x:
                t = add[t][c]
            (L if t == 0 else A).append(x)
        self.L, self.A = L, A
        self.idx = {x: i for i, x in enumerate(L)}
        self.aidx = {a: i for i, a in enumerate(A)}
        assert len(L) == q ** (r - 1) and len(A) == q ** (r - 1) * (q - 1)
        # nb[a][i] = Index des L-Punkts, der sich von a nur in Koordinate i
        # unterscheidet
        self.nb = []
        for a in A:
            t = 0
            for c in a:
                t = add[t][c]
            row = []
            for i in range(r):
                # neuer Wert y_i mit t - a_i + y_i = 0
                y = add[a[i]][self.neg[t]]
                row.append(self.idx[a[:i] + (y,) + a[i + 1:]])
            self.nb.append(row)
        # adj[x] = Liste (a-Index, Koordinate)
        self.adj = [[] for _ in L]
        for ai, row in enumerate(self.nb):
            for i, xi in enumerate(row):
                self.adj[xi].append((ai, i))
        assert all(len(v) == r * (q - 1) for v in self.adj)
        # Achsengeraden: achse[(p, m)] = a-Indizes auf der Gerade durch p in
        # Richtung m (ohne p)
        self.achse = {}
        for pi, p in enumerate(L):
            for m in range(r):
                self.achse[(pi, m)] = [
                    self.aidx[p[:m] + (c,) + p[m + 1:]]
                    for c in range(q) if c != p[m]]
        # 2-Flaechen
        self.flaechen = {}
        for o in combinations(range(r), 2):
            for i, x in enumerate(L):
                key = (o, tuple(c for t, c in enumerate(x) if t not in o))
                self.flaechen.setdefault(key, []).append(i)
        assert all(len(v) == q for v in self.flaechen.values())
        self.fl_von = [[] for _ in L]  # Flaechenschluessel je Punkt
        for key, v in self.flaechen.items():
            for i in v:
                self.fl_von[i].append(key)

    # -------------------------------------------------------- Hilfsmengen
    def linearform(self, g):
        """Indizes der x in L mit sum g_i x_i = 0."""
        mul, add = self.mul, self.add
        out = []
        for i, x in enumerate(self.L):
            t = 0
            for gi, xi in zip(g, x):
                t = add[t][mul[gi][xi]]
            if t == 0:
                out.append(i)
        return out

    def mds(self):
        """Eine lineare Transversale (e = 0): g mit paarweise verschiedenen
        Koordinaten; verlangt r <= q."""
        assert self.r <= self.q
        S0 = self.linearform(list(range(self.r)))
        assert len(S0) == self.q ** (self.r - 2)
        return S0

    def trifft_alle(self, S):
        S = set(S)
        return all(any(i in S for i in v) for v in self.flaechen.values())

    def u(self, S):
        S = set(S)
        return {k: sum(1 for i in v if i in S)
                for k, v in self.flaechen.items()}

    # ------------------------------------------------------------ Zaehler
    def kvec(self, S):
        S = set(S)
        return [sum(1 for xi in row if xi in S) for row in self.nb]

    def auswertung(self, S):
        """Liefert e, sigma (bedient), Histogramm N_k, die Schranke
        sum_{k>=2} (r-k) N_k, Paare sum C(u_F,2) und max k."""
        q, r = self.q, self.r
        S = set(S)
        uu = self.u(S)
        assert min(uu.values()) >= 1, "S trifft nicht jede 2-Flaeche"
        k = self.kvec(S)
        N = {}
        for v in k:
            N[v] = N.get(v, 0) + 1
        sigma = 0
        for (pi, m), aa in self.achse.items():
            if pi in S:
                continue
            if any(k[ai] >= 2 for ai in aa):
                sigma += 1
        e = len(S) - q ** (r - 2)
        paare = sum(v * (v - 1) // 2 for v in uu.values())
        schranke = sum((r - kk) * n for kk, n in N.items() if kk >= 2)
        return dict(e=e, sigma=sigma, N=dict(sorted(N.items())),
                    schranke=schranke, paare=paare, kmax=max(k),
                    umax=max(uu.values()))
