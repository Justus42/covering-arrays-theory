"""P7: Konstanten und Exponenten.
(a) Astra §1: Inzidenz-Exponent 1.96*11/15 gegen 0.96+0.48; effektive Schwelle p^margin > C.
(b) Astra §2: 0.48+0.51 < 1 < 0.52+0.48... und §10: a < 1/800 genuegt fuer eps<=100u<h/(8p), eps<1/10.
(c) Dot §7.1: 0.75 s - 1 >= s/2 fuer s >= p/3, s >= 4; Endkonstante D <= 96 eps p aus D/6 <= eps(7p+D)+eps p.
(d) Dot §4.1: h permutiert, h-id permutiert, Zahl verschiedener Heap-Tripel bei p=7 (Dot: 228/343)."""
from fractions import Fraction as Fr
import math
m = Fr(196, 100) * Fr(11, 15)
print("P7a Exponent oben %s = %.5f, unten 1.44, Abstand %.5f" % (m, float(m), 1.44 - float(m)))
for C in [2, 10, 100]:
    print("P7a  p^%.5f > %d erst ab log10 p > %.0f" % (1.44 - float(m), C, math.log10(C) / (1.44 - float(m))))
print("P7b 0.48+0.51=%.2f<1, 0.52>0.51, 2*0.48=0.96" % (0.48 + 0.51))
a = Fr(1, 801)
ok = all(100 * a * Fr(h, p) < Fr(h, 8 * p) and 100 * a * Fr(h, p) < Fr(1, 10) for p in [101, 1009] for h in range(1, p // 2 + 1))
print("P7b a=1/801: eps<=100*a*h/p < h/(8p) und < 1/10:", ok)
ok = all(Fr(3, 4) * s - 1 >= Fr(s, 2) for p in range(13, 400) for s in range(max(4, -(-p // 3)), p))
ok2 = all(p * (s - 1) - Fr(p * p, 20) - 2 * Fr(p * s, 20) >= Fr(p * s, 2) for p in range(13, 400) for s in range(max(4, -(-p // 3)), p))
print("P7c 0.75s-1>=s/2 (s>=p/3,s>=4):", ok, "; volle Klammer p(s-1)-p^2/20-2D>=ps/2 bei D<=ps/20, p>=13:", ok2)
# D/6 <= eps(7p + D) + eps p  =>  D (1/6 - eps) <= 8 eps p ; eps <= 1/12 => D <= 96 eps p
eps = Fr(1, 12)
print("P7c Faktor 8/(1/6-1/12) =", 8 / (Fr(1, 6) - eps))
for p in [7, 11, 13, 17]:
    QR = {(x * x) % p for x in range(1, p)}
    chi = lambda t: 0 if t % p == 0 else (1 if t % p in QR else -1)
    pair = None
    for a_ in range(2, p):
        for b_ in range(a_ + 1, p):
            if chi(a_) == chi(b_) and chi(a_ - 1) == chi(b_ - 1):
                pair = (a_, b_); break
        if pair: break
    a_, b_ = pair
    h = [0] + [(a_ * t) % p if t in QR else (b_ * t) % p for t in range(1, p)]
    perm1 = len(set(h)) == p
    perm2 = len(set((h[t] - t) % p for t in range(p))) == p
    hinv = [0] * p
    for t, v in enumerate(h): hinv[v] = t
    diff = sum(1 for u in range(p) for v in range(p) for w in range(p)
               if hinv[(h[u] - h[v] + h[w]) % p] != (u - v + w) % p)
    print("P7d p=%d (a,b)=%s h=%s: h Perm %s, h-id Perm %s, verschiedene Heap-Tripel %d/%d" % (p, pair, tuple(h) if p == 7 else "...", perm1, perm2, diff, p ** 3))
