"""P3: Astra §12, zweite Schranke. Exakt fuer p=3, N=3,4: f = affine Abbildung F_3^N -> F_3^2
mit k zufaellig veraenderten Werten (fester Seed). alpha = d_N (globales Optimum), U = Fehler eines
global optimalen g auf zufaelliger m-Flaeche, d_m = mittlerer lokaler Abstand.
Pruefe  E[U(1-U)] >= (m/N) alpha (1-alpha)  und  d_m >= (m/N) alpha (1-alpha) - 2 alpha/(p-1)."""
import itertools, random
from fractions import Fraction as Fr

p = 3

def affine_maps(n):
    # Abbildung: out = c + sum_i x_i * a_i, a_i, c in F_p^2
    for coeffs in itertools.product(range(p), repeat=2 * (n + 1)):
        yield coeffs

def evalmap(coeffs, x):
    n = len(x)
    o0 = coeffs[0]
    o1 = coeffs[1]
    for i in range(n):
        o0 += coeffs[2 + 2 * i] * x[i]
        o1 += coeffs[3 + 2 * i] * x[i]
    return (o0 % p, o1 % p)

def best_err(points):
    # points: list of (x (Tupel), y); min Fehler ueber affine Abbildungen in len(x) Variablen
    n = len(points[0][0])
    best = None
    bestmaps = []
    for cf in affine_maps(n):
        e = sum(1 for x, y in points if evalmap(cf, x) != y)
        if best is None or e < best:
            best, bestmaps = e, [cf]
        elif e == best:
            bestmaps.append(cf)
    return best, bestmaps

def run(N, k, rng):
    words = list(itertools.product(range(p), repeat=N))
    base = [rng.randrange(p) for _ in range(2 * (N + 1))]
    f = {x: evalmap(base, x) for x in words}
    for x in rng.sample(words, k):
        f[x] = ((f[x][0] + rng.randrange(1, p)) % p, rng.randrange(p))
    berr, bmaps = best_err([(x, f[x]) for x in words])
    alpha = Fr(berr, len(words))
    g = bmaps[0]
    res = []
    for m in range(1, N + 1):
        EU = Fr(0); dm = Fr(0); cnt = 0
        for S in itertools.combinations(range(N), m):
            rest = [i for i in range(N) if i not in S]
            for fix in itertools.product(range(p), repeat=N - m):
                pts = []
                gerr = 0
                for loc in itertools.product(range(p), repeat=m):
                    x = [0] * N
                    for i, v in zip(S, loc): x[i] = v
                    for i, v in zip(rest, fix): x[i] = v
                    x = tuple(x)
                    pts.append((loc, f[x]))
                    if evalmap(g, x) != f[x]: gerr += 1
                U = Fr(gerr, p ** m)
                le, _ = best_err(pts)
                EU += U * (1 - U)
                dm += Fr(le, p ** m)
                cnt += 1
        EU /= cnt; dm /= cnt
        lhs1 = Fr(m, N) * alpha * (1 - alpha)
        ok1 = EU >= lhs1
        ok2 = dm >= lhs1 - 2 * alpha / (p - 1)
        res.append((m, float(EU), float(lhs1), float(dm), ok1, ok2))
    return alpha, res

rng = random.Random(12)
allok = True
for N, ks in [(3, [1, 2, 3, 4]), (4, [1, 3, 6])]:
    for k in ks:
        alpha, res = run(N, k, rng)
        for m, EU, lhs, dm, o1, o2 in res:
            allok &= o1 and o2
            print("P3 N=%d k=%d alpha=%.4f m=%d: E[U(1-U)]=%.4f >= %.4f %s; d_m=%.4f Schranke %s" % (
                N, k, float(alpha), m, EU, lhs, "ja" if o1 else "NEIN", dm, "ja" if o2 else "NEIN"))
print("P3", "OK" if allok else "VERLETZT")
