"""P6: Sondierung fuer Teil 2. Treppen-Traeger A(u,w,h) = {s u: 0<=s<h} u {s u + w: h<=s<p},
h nahe p/2 (dick: weder duenn noch Mehrheitsgerade). Gierige Suche (fester Seed) nach grossen
Familien mit paarweise d_ij = p^2 - |A_i + A_j| <= K p. Keine Vollsuche, nur Untergrenze
fuer die groesste Familie."""
import random

def stair(u, w, h, p):
    return frozenset((((s * u[0]) + (w[0] if s >= h else 0)) % p, ((s * u[1]) + (w[1] if s >= h else 0)) % p) for s in range(p))

def d(A, B, p):
    return p * p - len(set(((a[0] + b[0]) % p, (a[1] + b[1]) % p) for a in A for b in B))

for p, K in [(11, 1), (11, 2), (13, 1), (13, 2)]:
    rng = random.Random(p * 10 + K)
    cands = set()
    vecs = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
    for u in vecs:
        for w in vecs:
            if (u[0] * w[1] - u[1] * w[0]) % p == 0:
                continue
            for h in [(p - 1) // 2, (p + 1) // 2]:
                cands.add(stair(u, w, h, p))
    cands = list(cands)
    best = []
    for run in range(6):
        rng.shuffle(cands)
        fam = []
        for A in cands:
            if all(d(A, B, p) <= K * p for B in fam):
                fam.append(A)
        if len(fam) > len(best):
            best = fam
    print("P6 p=%d K=%d: %d Treppen-Kandidaten, groesste gefundene Familie mit d_ij<=Kp: %d" % (p, K, len(cands), len(best)))
