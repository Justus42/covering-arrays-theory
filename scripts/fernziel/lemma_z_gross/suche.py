"""Suche nach W-Schichten mit grossem Matching (Korang-3-Lifts), Simulated Annealing, nur Standardbibliothek.

Aufruf: python3 suche.py <ktyp> <q> <delta> <neustarts> <seed> [kseed] [schritte2]
  ktyp   kegel | linie_punkt | zwei_linien | zufall | kegel_tausch | frobenius
  delta  Ueberschuss delta' = |W| - q
Ausgabe: Parameter von K, Zahl der gefundenen W-Schichten, groesstes M_W und tau_W,
sowie fuer ktyp = kegel die Schranke aus Satz C (tau_W <= tau_bar). Jede gefundene Schicht
wird ohne die Suchdatenstrukturen nachgeprueft (Geometrie.ist_schicht).
"""
import math
import random
import sys

from gf import GF, PG2
from graphs import matching_size, tau_and_cover
from korang3 import KTYPEN, Geometrie
from schranken import tau_bar_kegel


class Zustand:
    def __init__(self, G, W):
        self.G, self.W = G, list(W)
        q = G.q
        self.cnt = []
        self.miss = 0
        for row in G.val:
            c = [0] * q
            for w in self.W:
                c[row[w]] += 1
            self.cnt.append(c)
            self.miss += c.count(0)
        self.inW = set(self.W)
        self.bad = 0
        for i in range(len(self.W)):
            for j in range(i):
                if G.dtyp[G.sub[self.W[i]][self.W[j]]] == "K":
                    self.bad += 1

    def energie(self):
        return self.miss + 3 * self.bad

    def delta(self, i, x):
        G, W = self.G, self.W
        old = W[i]
        dm = 0
        for row, c in zip(G.val, self.cnt):
            a, b = row[old], row[x]
            if a != b:
                if c[a] == 1:
                    dm += 1
                if c[b] == 0:
                    dm -= 1
        db = 0
        for j, w in enumerate(W):
            if j != i:
                db += (G.dtyp[G.sub[x][w]] == "K") - (G.dtyp[G.sub[old][w]] == "K")
        return dm, db

    def setze(self, i, x, dm, db):
        G, W = self.G, self.W
        old = W[i]
        for row, c in zip(G.val, self.cnt):
            c[row[old]] -= 1
            c[row[x]] += 1
        self.miss += dm
        self.bad += db
        self.inW.discard(old)
        self.inW.add(x)
        W[i] = x


def mw_tau(G, W):
    n = len(W)
    edges = G.konfliktkanten(W)
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    m, _ = matching_size(n, adj)
    t, _ = tau_and_cover(n, edges)
    return m, t


def anneal(G, n, rng, schritte=60000):
    N3 = len(G.vec)
    S = Zustand(G, rng.sample(range(N3), n))
    T0 = 2.0
    for k in range(schritte):
        if S.energie() == 0:
            return S
        T = T0 * (1 - k / schritte) + 0.05
        i = rng.randrange(n)
        x = rng.randrange(N3)
        if x in S.inW:
            continue
        dm, db = S.delta(i, x)
        dE = dm + 3 * db
        if dE <= 0 or rng.random() < math.exp(-dE / T):
            S.setze(i, x, dm, db)
    return S if S.energie() == 0 else None


def fern_walk(G, S, rng, schritte):
    """Wanderung im zulaessigen Bereich (Energie 0), die M_W vergroessern soll."""
    n = len(S.W)
    N3 = len(G.vec)
    m, t = mw_tau(G, S.W)
    best = (m, t, list(S.W))
    for k in range(schritte):
        i = rng.randrange(n)
        x = rng.randrange(N3)
        if x in S.inW:
            continue
        dm, db = S.delta(i, x)
        if S.miss + dm != 0 or S.bad + db != 0:
            continue
        old = S.W[i]
        S.setze(i, x, dm, db)
        m2, t2 = mw_tau(G, S.W)
        if m2 >= m or rng.random() < 0.3:
            m, t = m2, t2
            if (m, t) > best[:2]:
                best = (m, t, list(S.W))
        else:
            dm2, db2 = S.delta(i, old)
            S.setze(i, old, dm2, db2)
    return best


def main():
    ktyp, q, delta, neustarts, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    kseed = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    schritte2 = int(sys.argv[7]) if len(sys.argv) > 7 else 1500
    F = GF(q)
    P = PG2(F)
    G = Geometrie(F, KTYPEN[ktyp](F, P, kseed))
    rng = random.Random(seed)
    n = q + delta
    gef, Mmax, Tmax, best = 0, -1, -1, None
    for r in range(neustarts):
        S = anneal(G, n, rng)
        if S is None:
            continue
        assert G.ist_schicht(S.W)
        gef += 1
        m, t, W = fern_walk(G, S, rng, schritte2)
        assert G.ist_schicht(W)
        if (m, t) > (Mmax, Tmax):
            Mmax, Tmax, best = m, t, W
    par = G.parameter()
    zeile = "ktyp=%s kseed=%d q=%d delta=%d | |Sec|=%d s_*=%s |Z|=%d Z_Bogen=%s | Schichten %d/%d" % (
        ktyp, kseed, q, delta, par["|Sec|"], par["s_*"], par["|Z|"], par["Z_Bogen"], gef, neustarts)
    if gef:
        zeile += " | max M_W=%d max tau_W=%d M_W/delta=%.2f" % (Mmax, Tmax, Mmax / delta)
        if ktyp == "kegel":
            tb = tau_bar_kegel(q, delta)
            zeile += " | tau_bar=%.2f %s" % (tb, "ok" if Tmax <= tb else "VERLETZT")
        PL, nz, ssum = G.paarbudget(best)
        zeile += " | Budget: sum P_L=%d >= sum s=%d, NichtZ-Paare=%d" % (PL, ssum, nz)
        assert ssum <= PL
    print(zeile)
    if gef and len(sys.argv) > 8:
        with open(sys.argv[8], "w") as fh:
            fh.write("# W-Schicht %s q=%d delta=%d kseed=%d M_W=%d tau_W=%d\n" % (ktyp, q, delta, kseed, Mmax, Tmax))
            fh.write("# K (projektive Punkte): %s\n" % [P.points[i] for i in G.K])
            for w in best:
                fh.write("%d %d %d\n" % G.vec[w])


if __name__ == "__main__":
    main()
