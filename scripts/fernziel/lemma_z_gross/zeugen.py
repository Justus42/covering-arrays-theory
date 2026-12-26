"""Unabhaengige Pruefung von W-Schichten im Raummodell F_q^3 und des Lifts in [q]^q (q = 5).

Teil 1 (Raummodell): K als Punkte von PG(2,q), W als Vektoren von F_q^3. Geprueft wird mit
Inzidenzen von PG(2,q) (nicht mit Steigungen wie eben.py):
  Sekanten = Geraden mit >= 2 K-Punkten; Blockade: n_L . W = F_q fuer jede Sekante L;
  geradeneinfach: keine Differenz in K-Richtung; Konflikt: Richtung auf einer Sekante.
Teil 2 (Lift, q = 5): T = Lambda^{-1}(W) in F_5^5 wird ausgeschrieben; geprueft werden Blockade
aller 2-Flaechen, Mindestabstand 2, c_T = delta' q^{q-3} und 25 M_W <= M(T) <= 25 tau_W
(M(T) exakt per Bluetenalgorithmus).
"""
import itertools
import os
import random
import sys

from gf import GF, PG2
from graphs import matching_size, tau_and_cover

HIER = os.path.dirname(os.path.abspath(__file__))


def pruefe_raum(F, P, K, W):
    q = F.q
    Kset = set(K)
    sec = [li for li, pl in enumerate(P.on) if len(Kset.intersection(pl)) >= 2]
    auf_sek = set()
    for li in sec:
        auf_sek.update(P.on[li])
    for li in sec:
        assert len({F.dot(P.lines[li], w) for w in W}) == q, "Blockade verletzt"
    kanten = []
    for i, j in itertools.combinations(range(len(W)), 2):
        u = P.pidx(F.vsub(W[i], W[j]))
        assert u not in Kset, "Differenz in K-Richtung"
        if u in auf_sek:
            kanten.append((i, j))
    n = len(W)
    adj = [[] for _ in range(n)]
    for a, b in kanten:
        adj[a].append(b)
        adj[b].append(a)
    m = matching_size(n, adj)[0]
    t = tau_and_cover(n, kanten)[0]
    return len(sec), len(kanten), m, t


def lese(datei):
    pts = []
    for zeile in open(os.path.join(HIER, datei)):
        if zeile.startswith("#") or not zeile.strip():
            continue
        pts.append(tuple(int(x) for x in zeile.split()))
    return pts


def baer_K(F, P):
    r = int(round(F.q ** 0.5))
    sub = [x for x in range(F.q) if F.pw(x, r) == x]
    return [P.pidx((1, a, b)) for a in sub for b in sub]


def teil1():
    print("Teil 1: ebene Baer-Zeugen im Raummodell (K = affine Baer-Unterebene, W in der Ebene w0 = 0)")
    for q, datei in ((9, "zeugen/baer_q9_d1.txt"), (16, "zeugen/baer_q16_d1.txt"), (25, "zeugen/baer_q25_d1.txt")):
        F = GF(q)
        P = PG2(F)
        K = baer_K(F, P)
        W = [(0, a, b) for a, b in lese(datei)]
        nsec, ne, m, t = pruefe_raum(F, P, K, W)
        d = len(W) - q
        print("  q=%2d |K|=%d |Sec|=%d |W|=%d delta'=%d Konfliktkanten=%d M_W=%d tau_W=%d M_W/delta'=%d (sqrt(q)+1=%d)"
              % (q, len(K), nsec, len(W), d, ne, m, t, m // d, int(round(q ** 0.5)) + 1))


def lift_pruefen(F, P, K, W):
    """T = Lambda^{-1}(W) in F_q^q, Spalten von Lambda = Vertreter der K-Punkte."""
    q = F.q
    cols = [P.points[k] for k in K]
    Wset = set(W)
    T = []
    for x in itertools.product(range(q), repeat=q):
        y = (0, 0, 0)
        for xi, c in zip(x, cols):
            if xi:
                y = F.vadd(y, F.smul(xi, c))
        if y in Wset:
            T.append(x)
    Tset = set(T)
    Q = q ** (q - 2)
    # Blockade jeder 2-Flaeche F_I(x), I = {i, j}
    for i, j in itertools.combinations(range(q), 2):
        rest = [k for k in range(q) if k not in (i, j)]
        for r in itertools.product(range(q), repeat=q - 2):
            ok = False
            for a in range(q):
                for b in range(q):
                    x = [0] * q
                    for k, v in zip(rest, r):
                        x[k] = v
                    x[i], x[j] = a, b
                    if tuple(x) in Tset:
                        ok = True
                        break
                if ok:
                    break
            assert ok, "2-Flaeche nicht blockiert"
    # Abstaende
    idx = {x: n for n, x in enumerate(T)}
    adj = [[] for _ in T]
    for n, x in enumerate(T):
        for i in range(q):
            for a in range(1, q):
                y = list(x)
                y[i] = F.add[y[i]][a]
                assert tuple(y) not in Tset, "Abstand 1"
        for i, j in itertools.combinations(range(q), 2):
            for a in range(1, q):
                for b in range(1, q):
                    y = list(x)
                    y[i] = F.add[y[i]][a]
                    y[j] = F.add[y[j]][b]
                    m2 = idx.get(tuple(y))
                    if m2 is not None and m2 > n:
                        adj[n].append(m2)
                        adj[m2].append(n)
    M = matching_size(len(T), adj)[0]
    return len(T) - Q, M


def teil2(seed):
    print("Teil 2: Lift in [5]^5 (q = 5), T = Lambda^{-1}(W) ausgeschrieben")
    from korang3 import KTYPEN, Geometrie
    from suche import anneal, fern_walk, mw_tau
    F = GF(5)
    P = PG2(F)
    rng = random.Random(seed)
    faelle = [("kegel", 1, 0), ("kegel", 2, 0), ("linie_punkt", 2, 0), ("zufall", 1, 3), ("zufall", 2, 3), ("zwei_linien", 2, 0)]
    for ktyp, d, ks in faelle:
        K = KTYPEN[ktyp](F, P, ks)
        G = Geometrie(F, K)
        S = None
        for _ in range(20):
            S = anneal(G, 5 + d, rng)
            if S is not None:
                break
        if S is None:
            print("  %-12s delta'=%d: keine W-Schicht gefunden" % (ktyp, d))
            continue
        m, t, Wi = fern_walk(G, S, rng, 300)
        W = [G.vec[w] for w in Wi]
        _, _, m3, t3 = pruefe_raum(F, P, K, W)
        assert (m3, t3) == (m, t)
        c, MT = lift_pruefen(F, P, K, W)
        assert c == d * 25
        assert 25 * m <= MT <= 25 * t
        print("  %-12s delta'=%d: M_W=%d tau_W=%d | c_T=%d M(T)=%d | 25 M_W <= M(T) <= 25 tau_W ok"
              % (ktyp, d, m, t, c, MT))


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    teil1()
    teil2(seed)
    print("zeugen.py ok")
