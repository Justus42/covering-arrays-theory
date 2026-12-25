#!/usr/bin/env python3
"""Gegenlese A: LEMMA_Z_LS_NEON.md, Satz 1 und Korollar 1b.

Teil A1  Streichung über drei disjunkte Ankerpaare (R''), Brute force in [4]^6:
         zufällige geradeneinfache Mengen S; je Ankerschicht ein maximales Matching
         in G_2, beide Endpunkte streichen; Rest muss Mindestabstand >= 3 haben,
         gestrichen <= 2 * Summe der Matchings <= 6 * M_max.
Teil A2  Satz 1 (1): Aus der exakten Ungleichung S2 (Nr. 386) mit P_KR <= Jd folgt
         (4 + c + 2 L/B) * eps >= 4 - (12 + 8c)/q  für alle eps im zulässigen Bereich
         (exakt in Brüchen auf einem Gitter).
Teil A3  Satz 1 (2) und Korollar 1b: exaktes eps_min(q, c) aus S2 mit der unbedingten
         Schranke 2 P_2 <= q J d; M_max >= (eps_min + c/q^2) B / 6 gegen die
         Obergrenze aus (St_{1/q}) + Markov: (13 c / (42 (C-2)) + C/(2q)) B/q.
         Ausgabe: kleinstes q (Zweierpotenz) mit Widerspruch für alle Gitter-c.
Nur Standardbibliothek + networkx.
"""
import itertools
import random
from fractions import Fraction as Fr

import networkx as nx

# ---------------------------------------------------------------- A1
def a1(trials=20, seed=259):
    q, n = 4, 6
    rng = random.Random(seed)
    words = list(itertools.product(range(q), repeat=n))
    anchors = [(0, 1), (2, 3), (4, 5)]
    worst = 0.0
    for t in range(trials):
        rng.shuffle(words)
        S, Sset = [], set()
        target = rng.randint(300, 1100)
        for w in words:
            if len(S) >= target:
                break
            ok = True
            for i in range(n):
                for a in range(q):
                    if a != w[i]:
                        u = w[:i] + (a,) + w[i + 1:]
                        if u in Sset:
                            ok = False
                            break
                if not ok:
                    break
            if ok:
                S.append(w)
                Sset.add(w)
        deleted = set()
        Msum = []
        for e in anchors:
            layers = {}
            for w in S:
                layers.setdefault((w[e[0]], w[e[1]]), []).append(w)
            tot = 0
            for lam, L in layers.items():
                G = nx.Graph()
                G.add_nodes_from(L)
                for u, v in itertools.combinations(L, 2):
                    if sum(x != y for x, y in zip(u, v)) == 2:
                        G.add_edge(u, v)
                mt = nx.max_weight_matching(G, maxcardinality=True)
                tot += len(mt)
                for u, v in mt:
                    deleted.add(u)
                    deleted.add(v)
            Msum.append(tot)
        K = [w for w in S if w not in deleted]
        Kset = set(K)
        mind_ok = True
        for u in K:
            # Abstand 1 und 2 zu anderen Wörtern von K ausschließen
            for i in range(n):
                for a in range(q):
                    if a == u[i]:
                        continue
                    v = u[:i] + (a,) + u[i + 1:]
                    if v in Kset:
                        mind_ok = False
                    for j in range(i + 1, n):
                        for b in range(q):
                            if b == u[j]:
                                continue
                            v2 = v[:j] + (b,) + v[j + 1:]
                            if v2 in Kset:
                                mind_ok = False
        assert mind_ok, "Rest hat Abstand <= 2"
        assert len(deleted) <= 2 * sum(Msum) <= 6 * max(Msum)
        worst = max(worst, len(deleted) / (6 * max(Msum)) if max(Msum) else 0)
    print(f"A1 R''-Streichung [4]^6: {trials} Zufallsmengen, Rest stets Mindestabstand >= 3, "
          f"gestrichen <= 6*M_max (max. Quote {worst:.3f})")


# ---------------------------------------------------------------- S2 in Normalform
def s2_parts(q, c, eps):
    """A_K, untere Schranke für A_KS (P_KR <= Jd), Konstante in A_S ohne L."""
    q, c, eps = Fr(q), Fr(c), Fr(eps)
    AK = (1 - eps) * (q * (q + 1) * eps - 2 * (q - 1))
    AKS = 2 * (q - 1) * (1 - eps) - (q + 1) * c * (q * eps + 2) / q ** 2
    AS0 = (q * q - q) * c / q ** 2 - q * (q + 1) * c * c / q ** 4
    return AK, AKS, AS0


def lam_min(q, c, eps):
    """kleinstes L/B, mit dem S2 bei gegebenem eps erfüllbar ist."""
    AK, AKS, AS0 = s2_parts(q, c, eps)
    if AK <= 0:
        return None  # eps unter Delsarte (S1): unmöglich
    if AKS <= 0:
        return Fr(0)
    return max(Fr(0), (AKS * AKS / AK - AS0) / 2)


def lam_max(q, c):
    """L/B <= c(q+1)(q+2)/(2q) - (q-1) - c(q^2+q-1)/q^2  (aus 2P_2 <= qJd)."""
    q, c = Fr(q), Fr(c)
    return c * (q + 1) * (q + 2) / (2 * q) - (q - 1) - c * (q * q + q - 1) / q ** 2


def a2():
    bad = 0
    checked = 0
    for q in (8, 16, 64, 256, 1024):
        eD = Fr(2 * (q - 1), q * (q + 1))
        for c in (Fr(1, 2), Fr(2), Fr(5, 2), Fr(4), Fr(8), Fr(16)):
            if q < max(4, 2 * c + 2):
                continue
            for k in range(1, 400):
                eps = eD + (1 - eD) * Fr(k, 400)
                lm = lam_min(q, c, eps)
                if lm is None:
                    continue
                lhs = (4 + c + 2 * lm) * eps
                rhs = 4 - (12 + 8 * c) / Fr(q)
                checked += 1
                if lhs < rhs:
                    bad += 1
    print(f"A2 Satz 1(1): (4+c+2L/B)*eps >= 4-(12+8c)/q an {checked} Gitterpunkten, Verletzungen {bad}")


def eps_min(q, c):
    """kleinstes eps, für das S2 mit L/B <= lam_max(q,c) erfüllbar ist (Bisektion)."""
    lmx = lam_max(q, c)
    if lmx < 0:
        return None  # kein Fensterarray mit diesem c (c < 2(q-1)/(q+1))
    lo = Fr(2 * (q - 1), q * (q + 1))
    hi = Fr(1)
    for _ in range(60):
        mid = (lo + hi) / 2
        lm = lam_min(q, c, mid)
        if lm is None or lm > lmx:
            lo = mid
        else:
            hi = mid
    return hi


def a3():
    print("A3 Satz 1(2): eps_min*q aus S2 (exakt) gegen 2c/(c-2) [Neon]:")
    for q in (256, 4096, 65536):
        row = []
        for c in (Fr(5, 2), Fr(3), Fr(4), Fr(5), Fr(8)):
            e = eps_min(q, c)
            row.append(f"c={float(c):g}: {float(e*q):.3f} vs {float(2*c/(c-2)):.3f}")
        print(f"   q={q}: " + "; ".join(row))
    print("A3 Korollar 1b: kleinstes q=2^k mit  (eps_min + c/q^2)/6 > (13c/(42(C-2)) + C/(2q))/q  "
          "für alle Gitter-c in [2(q-1)/(q+1), C]:")
    for C in (3, 4, 5, 8, 16):
        q0 = None
        worst_margin = None
        for k in range(4, 21):
            q = 2 ** k
            if q < 2 * C + 2:
                continue
            cs = [Fr(2 * (q - 1), q + 1), Fr(2)] + [2 + (Fr(C) - 2) * Fr(j, 40) for j in range(1, 41)] \
                + [2 + Fr(1, q * q), 2 + Fr(1, q)]
            ok = True
            margin = None
            for c in cs:
                if c > C:
                    continue
                e = eps_min(q, c)
                if e is None:
                    continue
                lower = (e + c / Fr(q * q)) / 6          # M_max / B
                upper = (Fr(13) * c / (42 * (C - 2)) + Fr(C) / (2 * q)) / q
                m = lower / upper
                margin = m if margin is None else min(margin, m)
                if lower <= upper:
                    ok = False
            if ok:
                q0, worst_margin = q, margin
                break
        print(f"   C={C}: q0 <= {q0} (min. Quotient untere/obere Schranke dort {float(worst_margin):.4f})")
    # Grenzfall c -> 2: Lücke zwischen den Schranken
    q, C = 4096, 5
    for c in (Fr(2) + Fr(1, q), Fr(21, 10), Fr(3), Fr(5)):
        e = eps_min(q, c)
        lower = (e + c / Fr(q * q)) / 6 * q
        upper = Fr(13) * c / (42 * (C - 2)) + Fr(C) / (2 * q)
        print(f"   q={q}, C={C}, c={float(c):.5f}: q*M_max/B >= {float(lower):.4f}, "
              f"(St_1/q)-Obergrenze {float(upper):.4f}")


if __name__ == "__main__":
    a1()
    a2()
    a3()
