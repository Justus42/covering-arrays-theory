#!/usr/bin/env python3
"""Schubfach zweiter Ordnung: lokales Modell auf einem r-Flach.

Ein r-Flach G = [q]^r, darin die lateinische Huelle L_G (q^(r-1) Punkte, jede
Achsengerade genau einmal).  S ⊆ L_G trifft jede 2-Flaeche von G,
e = |S| - q^(r-2).  Ein Paar (p, m) aus Loch p ∈ L_G \\ S und Koordinate m
heisst *bedient*, wenn es einen Wert c != p_m und j != j' (beide != m) gibt,
so dass die L-Punkte x ∈ F_mj(p), y ∈ F_mj'(p) mit x_m = y_m = c beide in S
liegen (Kollision mit Spitze m und Basis {j, j'}).

Dieses Modul baut die Huelle, das CP-SAT-Modell und einen unabhaengigen
Zaehler (bedient / Kollisionen) ohne Solver.  Nur Standardbibliothek + ortools.
"""
from itertools import combinations, product

from ortools.sat.python import cp_model


# ---------------------------------------------------------------- Huellen
def gruppe(name, q):
    """Additionstafel einer abelschen Gruppe der Ordnung q."""
    if name == "Z":
        return [[(a + b) % q for b in range(q)] for a in range(q)]
    if name == "E":  # elementar-abelsch, q = 2^h: XOR
        assert q & (q - 1) == 0
        return [[a ^ b for b in range(q)] for a in range(q)]
    raise ValueError(name)


def huelle_gruppe(name, q, r):
    """L = {x in G^r : x_1 + ... + x_r = 0}."""
    add = gruppe(name, q)
    neg = [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]
    L = []
    for x in product(range(q), repeat=r - 1):
        t = 0
        for a in x:
            t = add[t][a]
        L.append(x + (neg[t],))
    return L


def huelle_quadrat(tafel):
    """r = 3 aus einem lateinischen Quadrat: Zellen (a, b, tafel[a][b])."""
    q = len(tafel)
    return [(a, b, tafel[a][b]) for a in range(q) for b in range(q)]


class Flach:
    def __init__(self, L, q, r):
        self.L, self.q, self.r = L, q, r
        self.idx = {x: i for i, x in enumerate(L)}
        assert len(L) == q ** (r - 1)
        # Lateinisch: Streichen einer Koordinate ist injektiv
        self.ohne = []
        for j in range(r):
            d = {x[:j] + x[j + 1:]: i for i, x in enumerate(L)}
            assert len(d) == len(L)
            self.ohne.append(d)
        # 2-Flaechen
        self.flaechen = {}
        for o in combinations(range(r), 2):
            for i, x in enumerate(L):
                key = (o, tuple(a for t, a in enumerate(x) if t not in o))
                self.flaechen.setdefault(key, []).append(i)
        assert all(len(v) == q for v in self.flaechen.values())

    def nachbar(self, p, m, c, j):
        """L-Punkt in F_mj(p) mit m-Wert c (p als Tupel)."""
        z = list(p)
        z[m] = c
        key = tuple(a for t, a in enumerate(z) if t != j)
        return self.ohne[j][key]

    # ------------------------------------------------ Zaehler ohne Solver
    def auswertung(self, S):
        """S: Menge von Indizes.  Liefert dict mit e, bedient, Kollisionen,
        Paare (Summe C(u_F,2)), Loecher; prueft die Ueberdeckung."""
        q, r, L = self.q, self.r, self.L
        S = set(S)
        u = {k: sum(1 for i in v if i in S) for k, v in self.flaechen.items()}
        assert min(u.values()) >= 1, "S trifft nicht jede 2-Flaeche"
        e = len(S) - q ** (r - 2)
        bedient = koll = 0
        je_spitze = [0] * r
        for i, p in enumerate(L):
            if i in S:
                continue
            for m in range(r):
                k = 0
                for c in range(q):
                    if c == p[m]:
                        continue
                    a = sum(1 for j in range(r) if j != m
                            and self.nachbar(p, m, c, j) in S)
                    k += a * (a - 1) // 2
                koll += k
                if k:
                    bedient += 1
                    je_spitze[m] += 1
        paare = sum(v * (v - 1) // 2 for v in u.values())
        return dict(e=e, bedient=bedient, kollisionen=koll, paare=paare,
                    loecher=len(L) - len(S), je_spitze=je_spitze,
                    umax=max(u.values()))

    # ------------------------------------------------------------ Modell
    def modell(self, mit_bedient=True):
        q, r, L = self.q, self.r, self.L
        M = cp_model.CpModel()
        s = [M.NewBoolVar(f"s{i}") for i in range(len(L))]
        for v in self.flaechen.values():
            M.AddBoolOr([s[i] for i in v])
        bed = []
        if mit_bedient:
            for i, p in enumerate(L):
                for m in range(r):
                    ts = []
                    for c in range(q):
                        if c == p[m]:
                            continue
                        nb = [s[self.nachbar(p, m, c, j)]
                              for j in range(r) if j != m]
                        t = M.NewBoolVar("")
                        M.Add(2 * t <= sum(nb))
                        ts.append(t)
                    b = M.NewBoolVar("")
                    M.Add(b <= sum(ts))
                    M.AddImplication(b, s[i].Not())
                    bed.append(b)
        return M, s, bed


def loese(M, zeit=60.0, threads=4, seed=1):
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = zeit
    sol.parameters.num_search_workers = threads
    sol.parameters.random_seed = seed
    st = sol.Solve(M)
    return sol, sol.StatusName(st)
