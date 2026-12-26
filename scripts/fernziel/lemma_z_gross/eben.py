"""Ebenes Modell (Abschnitt 5 von LEMMA_Z_GROSS_OPUS.md), nur Standardbibliothek.

K liegt in der affinen Ebene x0 = 1 von PG(2,q), W in der Ebene w0 = 0 von F_q^3; beide haben die
Ferngerade x0 = 0 als Richtungsmenge. Richtung = Steigung s in F_q oder 'inf' (Index q).
  D_K = von K bestimmte Richtungen (Sekanten treffen die Ferngerade genau in D_K)
  W ist W-Schicht  <=>  W trifft jede Gerade mit Richtung in D_K
  Konflikt in W    <=>  Paar mit Richtung in D_K
Aufruf: python3 eben.py <ktyp> <q> <delta> <neustarts> <seed>
  ktyp: baer (K = F_r x F_r, q = r^2), frob (K = Graph von x^p), parabel (Graph von x^2, q ungerade)
"""
import math
import random
import sys

from gf import GF
from graphs import matching_size


def richtung(F, a, b):
    """Richtung von (a1,a2) -> (b1,b2) als Index 0..q-1 (Steigung) oder q (senkrecht)."""
    d1, d2 = F.sub[b[0]][a[0]], F.sub[b[1]][a[1]]
    if d1 == 0:
        return F.q
    return F.mul[d2][F.inv[d1]]


def K_baer(F):
    r = int(round(math.sqrt(F.q)))
    assert r * r == F.q
    sub = [x for x in range(F.q) if F.pw(x, r) == x]
    assert len(sub) == r
    return [(a, b) for a in sub for b in sub]


def K_frob(F):
    return [(x, F.pw(x, F.p)) for x in range(F.q)]


def K_parabel(F):
    return [(x, F.mul[x][x]) for x in range(F.q)]


KT = {"baer": K_baer, "frob": K_frob, "parabel": K_parabel}


def D_von(F, K):
    return sorted({richtung(F, a, b) for i, a in enumerate(K) for b in K[:i]})


def linie(F, s, p):
    """Index der Geraden mit Richtung s durch p: x1 fuer s = inf, sonst x2 - s x1."""
    if s == F.q:
        return p[0]
    return F.sub[p[1]][F.mul[s][p[0]]]


def kosten(F, D, W):
    return sum(F.q - len({linie(F, s, p) for p in W}) for s in D)


def konflikt_matching(F, Dset, W):
    n = len(W)
    adj = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i):
            if richtung(F, W[j], W[i]) in Dset:
                adj[i].append(j)
                adj[j].append(i)
    return matching_size(n, adj)[0], sum(len(a) for a in adj) // 2


def suche(F, D, n, rng, schritte=40000, lam=0.0):
    q = F.q
    Dset = set(D)
    alle = [(a, b) for a in range(q) for b in range(q)]
    W = rng.sample(alle, n)
    cnt = [[0] * q for _ in D]
    for k, s in enumerate(D):
        for p in W:
            cnt[k][linie(F, s, p)] += 1
    miss = sum(c.count(0) for c in cnt)
    inW = set(W)
    for t in range(schritte):
        if miss == 0 and lam == 0.0:
            break
        T = 1.5 * (1 - t / schritte) + 0.05
        i = rng.randrange(n)
        x = rng.choice(alle)
        if x in inW:
            continue
        old = W[i]
        dm = 0
        for k, s in enumerate(D):
            a, b = linie(F, s, old), linie(F, s, x)
            if a != b:
                dm += (cnt[k][a] == 1) - (cnt[k][b] == 0)
        if dm <= 0 or rng.random() < math.exp(-dm / T):
            for k, s in enumerate(D):
                cnt[k][linie(F, s, old)] -= 1
                cnt[k][linie(F, s, x)] += 1
            miss += dm
            inW.discard(old)
            inW.add(x)
            W[i] = x
    return W if miss == 0 else None


def verbessere(F, D, W, rng, schritte):
    """Wanderung unter Erhalt der Schichteigenschaft, Ziel: grosses Konfliktmatching."""
    q = F.q
    Dset = set(D)
    alle = [(a, b) for a in range(q) for b in range(q)]
    m, e = konflikt_matching(F, Dset, W)
    best = (m, list(W))
    for _ in range(schritte):
        i = rng.randrange(len(W))
        x = rng.choice(alle)
        if x in W:
            continue
        W2 = W[:i] + [x] + W[i + 1:]
        if kosten(F, D, W2):
            continue
        m2, _ = konflikt_matching(F, Dset, W2)
        if m2 >= m or rng.random() < 0.2:
            W, m = W2, m2
            if m > best[0]:
                best = (m, list(W))
    return best


def strafsuche(F, D, n, rng, schritte, start=None):
    """Annealing auf E = 4 * (verfehlte Geraden) - (Konfliktmatching); liefert bestes zulaessiges W."""
    q = F.q
    Dset = set(D)
    alle = [(a, b) for a in range(q) for b in range(q)]
    W = list(start) if start else rng.sample(alle, n)
    m = konflikt_matching(F, Dset, W)[0]
    E = 4 * kosten(F, D, W) - m
    best = (m, list(W)) if kosten(F, D, W) == 0 else (-1, None)
    for t in range(schritte):
        T = 1.0 * (1 - t / schritte) + 0.1
        i = rng.randrange(n)
        x = rng.choice(alle)
        if x in W:
            continue
        W2 = W[:i] + [x] + W[i + 1:]
        k2 = kosten(F, D, W2)
        m2 = konflikt_matching(F, Dset, W2)[0]
        E2 = 4 * k2 - m2
        if E2 <= E or rng.random() < math.exp(-(E2 - E) / T):
            W, E = W2, E2
            if k2 == 0 and m2 > best[0]:
                best = (m2, list(W))
    return best


def main():
    ktyp, q, delta, neustarts, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    schritte2 = int(sys.argv[6]) if len(sys.argv) > 6 else 2000
    F = GF(q)
    K = KT[ktyp](F)
    assert len(set(K)) == q
    D = D_von(F, K)
    rng = random.Random(seed)
    gef, Mbest, Wbest = 0, -1, None
    if schritte2 < 0:
        for _ in range(neustarts):
            m, W = strafsuche(F, D, q + delta, rng, -schritte2)
            if W is not None:
                gef += 1
                assert kosten(F, D, W) == 0
                if m > Mbest:
                    Mbest, Wbest = m, W
        neustarts = 0
    for _ in range(neustarts):
        W = suche(F, D, q + delta, rng, 40000 if q < 20 else 300000)
        if W is None:
            continue
        gef += 1
        m, W = verbessere(F, D, W, rng, schritte2)
        assert kosten(F, D, W) == 0
        if m > Mbest:
            Mbest, Wbest = m, W
    neustarts = int(sys.argv[4])
    print("eben ktyp=%s q=%d |D_K|=%d delta=%d | Schichten %d/%d | max M_W=%s | Schranke |D_K| C(delta+1,2)=%d"
          % (ktyp, q, len(D), delta, gef, neustarts, Mbest if gef else "-", len(D) * delta * (delta + 1) // 2))
    if Wbest is not None and len(sys.argv) > 7:
        with open(sys.argv[7], "w") as fh:
            fh.write("# eben %s q=%d delta=%d M_W=%d; Punkte (w1,w2) der Ebene w0=0\n" % (ktyp, q, delta, Mbest))
            for p in Wbest:
                fh.write("%d %d\n" % p)


if __name__ == "__main__":
    main()
