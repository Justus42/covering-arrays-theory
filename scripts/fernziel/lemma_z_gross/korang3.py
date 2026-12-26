"""Korang-3-Lifts: Spaltenmengen K in PG(2,q), Sekanten, s(u), Z(K), W-Schichten in F_q^3.

Bezeichnungen wie in docs/fernziel/LEMMA_Z_GROSS_OPUS.md, Abschnitt 2:
  K       q paarweise verschiedene Punkte von PG(2,q), die die Ebene aufspannen (Spalten v_1..v_q)
  Sec(K)  Geraden mit >= 2 Punkten aus K
  s(u)    Zahl der Sekanten durch den Punkt u
  Z(K)    Punkte ausserhalb K, die auf keiner Sekante liegen
  W       Teilmenge von F_q^3; W-Schicht: phi_L(W) = F_q fuer jede Sekante L (Blockade, (B))
          und keine Differenz zweier Punkte von W in einer K-Richtung ((G), geradeneinfach)
  Konflikt zwischen w != w': Richtung <w - w'> ausserhalb K und Z (liegt auf einer Sekante).
"""
import itertools
import random

from gf import GF, PG2


# ---------------------------------------------------------------- Spaltenmengen

def K_kegel(F, P):
    """Normkurve (1, t, t^2), t in F_q: Kegelschnitt ohne (0,0,1)."""
    return [P.pidx((1, t, F.mul[t][t])) for t in range(F.q)]


def K_linie_punkt(F, P):
    """q - 1 Punkte auf der Geraden x0 = 0 ... genauer: (0,1,k), k != 0, dazu v = (1,0,0)."""
    pts = [P.pidx((0, 1, k)) for k in range(1, F.q)]
    pts.append(P.pidx((1, 0, 0)))
    return pts


def K_zwei_linien(F, P):
    """a = ceil(q/2) Punkte auf x2 = 0, b = floor(q/2) auf x1 = 0, ohne den Schnittpunkt (1,0,0)."""
    q = F.q
    a = (q + 1) // 2
    pts = [P.pidx((0, 1, 0))] + [P.pidx((1, t, 0)) for t in range(1, a)]
    pts += [P.pidx((0, 0, 1))] + [P.pidx((1, 0, t)) for t in range(1, q - a)]
    assert len(set(pts)) == q
    return pts


def K_zufall(F, P, seed):
    rng = random.Random(seed)
    while True:
        pts = rng.sample(range(len(P.points)), F.q)
        if spans(F, P, pts):
            return pts


def K_kegel_tausch(F, P, seed):
    """Kegelschnitt (1,t,t^2) ohne zwei zufaellige Punkte, dazu ein zufaelliger Punkt ausserhalb."""
    rng = random.Random(seed)
    base = K_kegel(F, P)
    keep = rng.sample(base, F.q - 1)
    con = set(base) | {P.pidx((0, 0, 1))}
    rest = [i for i in range(len(P.points)) if i not in con]
    while True:
        pts = keep + [rng.choice(rest)]
        if spans(F, P, pts):
            return pts


def K_frobenius(F, P):
    """q = p^2: (1, t, t^p), Graph der Frobenius-Abbildung (F_p-linear, q + 1 ... Richtungen p + 1)."""
    p = F.p
    assert F.h == 2

    def pw(t, e):
        r = 1
        for _ in range(e):
            r = F.mul[r][t]
        return r
    return [P.pidx((1, t, pw(t, p))) for t in range(F.q)]


def spans(F, P, pts):
    """Spannen die Punkte die Ebene auf (nicht alle kollinear)?"""
    if len(pts) < 3:
        return False
    li = P.join(pts[0], pts[1])
    return any(F.dot(P.lines[li], P.points[i]) != 0 for i in pts[2:])


KTYPEN = {
    "kegel": lambda F, P, s: K_kegel(F, P),
    "linie_punkt": lambda F, P, s: K_linie_punkt(F, P),
    "zwei_linien": lambda F, P, s: K_zwei_linien(F, P),
    "zufall": lambda F, P, s: K_zufall(F, P, s),
    "kegel_tausch": lambda F, P, s: K_kegel_tausch(F, P, s),
    "frobenius": lambda F, P, s: K_frobenius(F, P),
}


# ---------------------------------------------------------------- Geometrie von K

class Geometrie:
    def __init__(self, q, K):
        self.F = F = GF(q) if isinstance(q, int) else q
        self.q = F.q
        self.P = P = PG2(F)
        self.K = list(K)
        Kset = set(K)
        assert len(Kset) == self.q and spans(F, P, self.K)
        self.Kset = Kset
        self.sec = [li for li, pl in enumerate(P.on) if len(Kset.intersection(pl)) >= 2]
        secset = set(self.sec)
        self.s = [sum(1 for li in P.through[u] if li in secset) for u in range(len(P.points))]
        self.Z = [u for u in range(len(P.points)) if u not in Kset and self.s[u] == 0]
        rest = [self.s[u] for u in range(len(P.points)) if u not in Kset and self.s[u] > 0]
        self.s_stern = min(rest) if rest else None
        # Richtungstyp jedes Vektors v != 0 von F_q^3: 'K', 'Z' oder 'C' (Konflikt)
        q = self.q
        self.vec = [(a, b, c) for a in range(q) for b in range(q) for c in range(q)]
        self.vidx = {v: i for i, v in enumerate(self.vec)}
        Zset = set(self.Z)
        self.dtyp = [None] * len(self.vec)
        for i, v in enumerate(self.vec):
            if i == 0:
                continue
            u = P.pidx(v)
            self.dtyp[i] = "K" if u in Kset else ("Z" if u in Zset else "C")
        # Differenzentabelle: sub[i][j] = Index von vec[i] - vec[j]
        n3 = len(self.vec)
        self.sub = [[self.vidx[F.vsub(self.vec[i], self.vec[j])] for j in range(n3)] for i in range(n3)]
        # Werte phi_L(w) fuer jede Sekante
        self.val = [[F.dot(P.lines[li], v) for v in self.vec] for li in self.sec]

    def z_ist_bogen(self):
        """Keine drei Punkte von Z(K) kollinear?"""
        Zs = set(self.Z)
        return all(len(Zs.intersection(pl)) <= 2 for pl in self.P.on)

    def parameter(self):
        return {"q": self.q, "|Sec|": len(self.sec), "s_*": self.s_stern, "|Z|": len(self.Z),
                "Z_Bogen": self.z_ist_bogen()}

    # ------------------------------------------------------------ W-Schichten

    def kosten(self, W):
        """(nicht getroffene Nebenklassen, Paare in K-Richtung)."""
        miss = sum(self.q - len({row[w] for w in W}) for row in self.val)
        bad = sum(1 for a, b in itertools.combinations(W, 2) if self.dtyp[self.sub[a][b]] == "K")
        return miss, bad

    def ist_schicht(self, W):
        return self.kosten(W) == (0, 0)

    def konfliktkanten(self, W):
        return [(i, j) for i, j in itertools.combinations(range(len(W)), 2)
                if self.dtyp[self.sub[W[i]][W[j]]] == "C"]

    def paarbudget(self, W):
        """(Summe_L P_L, Zahl der Nicht-Z-Paare, Summe ueber Nicht-Z-Paare von s(u))."""
        PL = 0
        for row in self.val:
            cnt = {}
            for w in W:
                cnt[row[w]] = cnt.get(row[w], 0) + 1
            PL += sum(m * (m - 1) // 2 for m in cnt.values())
        nz, ssum = 0, 0
        for a, b in itertools.combinations(W, 2):
            d = self.sub[a][b]
            if self.dtyp[d] == "C":
                nz += 1
                ssum += self.s[self.P.pidx(self.vec[d])]
        return PL, nz, ssum


def exakte_schicht_kegel(G):
    """Exakte W-Schicht zur Normkurve: die Gerade durch 0 in Richtung (0,0,1)."""
    return [G.vidx[(0, 0, c)] for c in range(G.q)]


if __name__ == "__main__":
    for q in (5, 7, 8, 9, 11):
        F = GF(q)
        P = PG2(F)
        for name in ("kegel", "linie_punkt", "zwei_linien"):
            G = Geometrie(F, KTYPEN[name](F, P, 0))
            print(name, G.parameter())
        G = Geometrie(F, K_kegel(F, P))
        W0 = exakte_schicht_kegel(G)
        assert G.ist_schicht(W0) and not G.konfliktkanten(W0)
    print("korang3.py ok")
