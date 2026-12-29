"""P1: Konzentrationsbehauptung aus Dot Satz G (Sigma alpha <= 4 zeta/3 bei zeta <= 1/16).
Unabhaengige diskrete Groessen mit Traeger {-2..2}, exakte Faltung, Zufall mit festem Seed,
dazu adversariale Paare mit sich aufhebenden Abweichungen."""
import random
from fractions import Fraction as Fr

def conv(a, b):
    out = {}
    for x, px in a.items():
        for y, py in b.items():
            out[x + y] = out.get(x + y, 0) + px * py
    return out

def check(dists):
    s = {0: Fr(1)}
    for d in dists:
        s = conv(s, d)
    target = max(s, key=s.get)
    zeta = 1 - s[target]
    alphas = [1 - max(d.values()) for d in dists]
    return zeta, sum(alphas)

rng = random.Random(20261229)
worst = Fr(0)
tested = 0
for trial in range(4000):
    n = rng.randint(1, 6)
    dists = []
    for _ in range(n):
        a = Fr(rng.randint(0, 40), 640)  # alpha <= 1/16
        k = rng.randint(1, 2)
        vals = rng.sample([-2, -1, 1, 2], k)
        d = {0: 1 - a}
        w = [rng.randint(1, 5) for _ in vals]
        tot = sum(w)
        for v, wi in zip(vals, w):
            d[v] = d.get(v, 0) + a * wi / tot
        dists.append(d)
    zeta, sa = check(dists)
    if zeta <= Fr(1, 16) and zeta > 0:
        tested += 1
        worst = max(worst, sa / zeta)
# adversarial: Paare (+1 mit alpha, -1 mit alpha), viele Paare
for npairs in range(1, 6):
    for num in range(1, 41):
        a = Fr(num, 640)
        dists = []
        for _ in range(npairs):
            dists.append({0: 1 - a, 1: a})
            dists.append({0: 1 - a, -1: a})
        zeta, sa = check(dists)
        if 0 < zeta <= Fr(1, 16):
            tested += 1
            worst = max(worst, sa / zeta)
print("P1 Konzentration: Faelle mit 0<zeta<=1/16:", tested)
print("P1 max (Sigma alpha)/zeta = %.6f  (Schranke 4/3 = 1.333333)" % float(worst))
print("P1", "OK" if worst <= Fr(4, 3) else "VERLETZT")
