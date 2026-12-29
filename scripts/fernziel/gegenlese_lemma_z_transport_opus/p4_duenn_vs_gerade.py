"""P4: Reichweite von Dot Satz T. Duenne Traeger (Teilmengen polynomialer Graphen, Grad 2..6)
koennen keine Gerade mit (1-eps)p - O(sqrt p) Punkten haben, die Lemma W fuer JEDEN Traeger
erzwingt. Exakt: kappa = max Translationsueberlappung, g = max kollineare Punkte,
und die allgemeine Schranke g <= 1 + sqrt(kappa (p-1)). Dazu: in wie vielen der p+1 Richtungen eine volle Gerade mit dem Graphen
d_ij <= 2p erlaubt (W braucht p - o(sqrt p) solche Richtungen)."""
import random

def kappa(A, p):
    S = set(A)
    best = 0
    for a in range(p):
        for b in range(p):
            if (a, b) == (0, 0):
                continue
            c = sum(1 for (x, y) in A if ((x + a) % p, (y + b) % p) in S)
            best = max(best, c)
    return best

def maxcollinear(A, p):
    best = 0
    S = A
    dirs = [(1, m) for m in range(p)] + [(0, 1)]
    for (u, v) in dirs:
        cnt = {}
        for (x, y) in S:
            key = (v * x - u * y) % p
            cnt[key] = cnt.get(key, 0) + 1
        best = max(best, max(cnt.values()))
    return best

def dline(A, p, direction):
    u, v = direction
    classes = set((v * x - u * y) % p for (x, y) in A)
    return p * p - p * len(classes)

rng = random.Random(4)
for p in [31, 61, 101]:
    for deg in [2, 3, 4, 6]:
        coeffs = [rng.randrange(p) for _ in range(deg)] + [rng.randrange(1, p)]
        A = [(t, sum(c * pow(t, i, p) for i, c in enumerate(coeffs)) % p) for t in range(p)]
        k = kappa(A, p)
        g = maxcollinear(A, p)
        bound = 1 + (k * (p - 1)) ** 0.5
        ds = [dline(A, p, (1, m)) for m in range(p)] + [dline(A, p, (0, 1))]
        small = sum(1 for d in ds if d <= 2 * p)
        print("P4 p=%d Grad %d: kappa=%d (<= Grad-1: %s), max kollinear=%d <= %.1f, 19p/20=%.1f; Richtungen mit d(Graph+Gerade)<=2p: %d von %d (W braucht p - o(sqrt p))" % (
            p, deg, k, "ja" if k <= deg - 1 else "NEIN", g, bound, 19 * p / 20, small, p + 1))
