"""A3: Projektive Invarianz des Korang-4-Modells (Kontrolle zu Lemma P0 im Dokument).

Fuer zufaellige g in GL(4,p) und K' = g(K): (B), (G), delta, Konfliktkanten (als Indexpaare),
Summenpunkt, sichere Geraden und die Eigenschaft "affine 2-Flaeche mit V n U_ab = 0" gehen
mit w -> g w ueber. Geprueft an der Normkurve (p = 7, 11) und an einer entarteten Familie (p = 7).
"""
import os
import sys
import random
import itertools

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lemma_z_korang4"))
import k4lib  # noqa: E402
from geom import det, apply, norm, rank  # noqa: E402
from a4_bausteine import safe_N  # noqa: E402


def gl4(rng, p):
    while True:
        g = [[rng.randrange(p) for _ in range(4)] for _ in range(4)]
        if det(g, p):
            return g


def flat(x, V, p):
    return [tuple((x[i] + s * V[0][i] + t * V[1][i]) % p for i in range(4)) for s in range(p) for t in range(p)]


def is_safe_flat(W, K, p):
    """W = x + V, dim V = 2, V n <k_a,k_b> = 0 fuer alle a != b."""
    W = list(W)
    if len(W) != p * p:
        return False
    x = W[0]
    D = [tuple((w[i] - x[i]) % p for i in range(4)) for w in W]
    if rank(D, p) != 2:
        return False
    basis = [d for d in D if any(d)][:1]
    for d in D:
        if rank(basis + [d], p) == 2:
            basis.append(d)
            break
    for a, b in itertools.combinations(K, 2):
        if rank([a, b] + basis, p) < 4:
            return False
    return True


def summe(W, p):
    return tuple(sum(w[i] for w in W) % p for i in range(4))


def proben(K, p, rng):
    """delta = 0 (sichere Flaeche, falls vorhanden), delta = 1 (Flaeche + Punkt), zwei Zufallsmengen."""
    out = []
    V = [(0, 0, 1, 0), (0, 0, 0, 1)]
    x = (1, 0, 0, 0)
    W0 = flat(x, V, p)
    out.append(("flaeche", W0))
    for _ in range(200):
        y = tuple(rng.randrange(p) for _ in range(4))
        if y in W0:
            continue
        geo = k4lib.Geo(K, p)
        B, G, d = k4lib.check_layer(geo, W0 + [y])
        if B and G:
            out.append(("flaeche+punkt", W0 + [y]))
            break
    allv = list(itertools.product(range(p), repeat=4))
    out.append(("zufall_p2", rng.sample(allv, p * p)))
    out.append(("zufall_p2+3", rng.sample(allv, p * p + 3)))
    return out


def vergleich(K, p, seed):
    rng = random.Random(seed)
    geo = k4lib.Geo(K, p)
    ns, N, sigma = safe_N(K, p)
    ok = True
    zeilen = []
    for name, W in proben(K, p, rng):
        g = gl4(rng, p)
        Kp = [apply(g, k, p) for k in K]
        Wp = [apply(g, w, p) for w in W]
        geop = k4lib.Geo(Kp, p)
        r1 = k4lib.check_layer(geo, W)
        r2 = k4lib.check_layer(geop, Wp)
        e1 = sorted(k4lib.conflict_edges(geo, W))
        e2 = sorted(k4lib.conflict_edges(geop, Wp))
        s_ok = apply(g, summe(W, p), p) == summe(Wp, p)
        f1, f2 = is_safe_flat(W, K, p), is_safe_flat(Wp, Kp, p)
        ns2, N2, sigma2 = safe_N(Kp, p)
        same = r1 == r2 and e1 == e2 and s_ok and f1 == f2 and (ns, N, sigma) == (ns2, N2, sigma2)
        ok &= same
        zeilen.append(f"    {name}: (B,G,delta)={r1}, Kanten={len(e1)}, Flaeche={f1}, "
                      f"sichere Geraden={ns}, N={N}, sigma={sigma} -> {'gleich' if same else 'VERSCHIEDEN'}")
    return ok, zeilen


def main():
    alles = True
    for fam, p in (("normkurve", 7), ("normkurve", 11), ("kegel_plus", 7)):
        K = [k4lib.normalize(k, p) for k in k4lib.FAMILIEN[fam](p)]
        ok, z = vergleich(K, p, 11)
        alles &= ok
        print(f"A3 {fam} p={p}: {'invariant' if ok else 'FEHLER'}")
        print("\n".join(z))
    print("A3 gesamt:", "OK" if alles else "FEHLER")


if __name__ == "__main__":
    main()
