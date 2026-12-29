"""A4: Welche Bausteine von Satz H tragen fuer eine gegebene Spaltenmenge K?

Fuer K (p Punkte, spannend) in PG(3,p) wird berechnet:
  Bogen?   lambda = max. kollineare Spalten, nu = max. komplanare Spalten, Zahl komplanarer Quadrupel;
  (T)      die Bilanz aus Lemma T, Par. 2.3 (Nachtrag 345), fuer K statt der Normkurve:
           min ueber a und C != 0 von  sum_{[u] in P(H_a), frei} F(C * prod_{b != a} u(k_b))
           gegen das Budget p^2(p-1) + 2p  (F(r) = r(p-r)); setzt lambda = 2 voraus (Formel (1));
  (N)      N = groesste Zahl sicherer Geraden durch einen Punkt; Lemma Y braucht N(N-2) < p-1;
  (Wahl)   Par. 4 braucht 2 nu - 1 < p (Wahl von k_c, k_d);
  (sigma)  sigma = max. Zahl von Sekanten durch einen Nicht-Spaltenpunkt; Par. 7.2 braucht p > 4 sigma + 2;
  (H0)/(H1) alle Bedingungen des Teilsatzes fuer delta = 0 bzw. delta <= 1 erfuellt.
Aufruf: python3 a4_bausteine.py p [familie ...]
"""
import os
import sys
import random
import itertools

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lemma_z_korang4"))
import k4lib  # noqa: E402  (nur lesend benutzt: Familien aus Nachtrag 338)
from geom import det, norm, points, nullspace, rank, apply  # noqa: E402
from lines3 import lines_pg3  # noqa: E402


def K_normkurve_proj(p, seed=5):
    """Normkurve nach zufaelliger Projektivitaet (Kontrolle der Invarianz)."""
    rng = random.Random(seed)
    while True:
        g = [[rng.randrange(p) for _ in range(4)] for _ in range(4)]
        if det(g, p):
            break
    return [norm(apply(g, (1, t, t * t % p, t ** 3 % p), p), p) for t in range(p)]


def K_kurve_gestoert(p, seed=3):
    """Normkurve, ein Punkt durch einen zufaelligen Punkt ausserhalb ersetzt."""
    rng = random.Random(seed)
    K = [norm((1, t, t * t % p, t ** 3 % p), p) for t in range(p - 1)]
    pts = points(4, p)
    while True:
        x = rng.choice(pts)
        if x not in K and x != (0, 0, 0, 1):
            # keine drei kollinear
            if all(rank([x, a, b], p) == 3 for a, b in itertools.combinations(K, 2)):
                return K + [x]


FAM = dict(k4lib.FAMILIEN)
FAM["normkurve_proj"] = K_normkurve_proj
FAM["kurve_gestoert"] = K_kurve_gestoert
ORDER = ["normkurve", "normkurve_proj", "kurve_gestoert", "kegel_plus", "zwei_kegel", "moment4",
         "zufall1", "zufall2", "linie_plus2", "linie_plus3"]


def planes_info(K, p):
    nu = 3
    cop = 0
    for q in itertools.combinations(range(len(K)), 4):
        if det([K[i] for i in q], p) == 0:
            cop += 1
    if cop:
        for tri in itertools.combinations(K, 3):
            if rank(list(tri), p) < 3:
                continue
            u = nullspace(list(tri), p, 4)[0]
            n = sum(1 for k in K if sum(a * b for a, b in zip(u, k)) % p == 0)
            nu = max(nu, n)
    return cop, nu


def lam_of(K, p):
    best = 2
    for a, b in itertools.combinations(K, 2):
        n = sum(1 for k in K if rank([a, b, k], p) <= 2)
        best = max(best, n)
    return best


def F(r, p):
    r %= p
    return r * (p - r)


def bilanz_T(K, p):
    """min_a min_{C != 0} sum F(C * pi_a(u)) ueber freie [u] in P(H_a)."""
    budget = p * p * (p - 1) + 2 * p
    forms = points(4, p)
    worst = None
    for a in range(len(K)):
        vals = [0] * p
        for u in forms:
            if sum(x * y for x, y in zip(u, K[a])) % p:
                continue
            prod = 1
            for b in range(len(K)):
                if b != a:
                    prod = prod * (sum(x * y for x, y in zip(u, K[b])) % p) % p
                    if prod == 0:
                        break
            if prod:
                vals[prod] += 1
        m = min(sum(cnt * F(c * v, p) for v, cnt in enumerate(vals) if cnt) for c in range(1, p))
        if worst is None or m < worst:
            worst = m
    return worst, budget


def safe_N(K, p, cache={}):
    if p not in cache:
        cache[p] = lines_pg3(p)
    pts, idx, lines = cache[p]
    Kidx = set(idx[norm(k, p)] for k in K)
    onsec = set()
    for L in lines:
        if sum(1 for x in L if x in Kidx) >= 2:
            onsec.update(L)
    Z = set(range(len(pts))) - onsec - Kidx
    cnt = {}
    nsafe = 0
    for L in lines:
        if all(x in Z for x in L):
            nsafe += 1
            for x in L:
                cnt[x] = cnt.get(x, 0) + 1
    sec = {}
    for L in lines:
        if sum(1 for x in L if x in Kidx) >= 2:
            for x in L:
                if x not in Kidx:
                    sec[x] = sec.get(x, 0) + 1
    sigma = max(sec.values())
    return nsafe, max(cnt.values()) if cnt else 0, sigma


def main():
    p = int(sys.argv[1])
    fams = sys.argv[2:] or ORDER
    print(f"A4 p={p}: Budget (4) = {p * p * (p - 1) + 2 * p}")
    print("  familie | Bogen | lambda | nu | kompl. Quadrupel | min (5) | T traegt | sichere Geraden | N | Lemma Y | 2nu-1<p | sigma | p>4sigma+2 | (H0) | (H1)")
    for f in fams:
        K = [norm(k, p) for k in FAM[f](p)]
        assert len(set(K)) == p and rank(K, p) == 4
        cop, nu = planes_info(K, p)
        lam = lam_of(K, p)
        if lam == 2:
            mn, bud = bilanz_T(K, p)
            tt = "ja" if mn > bud else "nein"
        else:
            mn, tt = "-", "(1) fehlt"
        ns, N, sigma = safe_N(K, p)
        ly = N * (N - 2) < p - 1
        wahl = 2 * nu - 1 < p
        s7 = p > 4 * sigma + 2
        h0 = lam == 2 and tt == "ja" and ly and wahl
        h1 = h0 and s7
        print(f"  {f} | {'ja' if cop == 0 else 'nein'} | {lam} | {nu} | {cop} | {mn} | {tt} | {ns} | {N} | "
              f"{'ja' if ly else 'nein'} | {'ja' if wahl else 'nein'} | {sigma} | {'ja' if s7 else 'nein'} | "
              f"{'ja' if h0 else 'nein'} | {'ja' if h1 else 'nein'}")


if __name__ == "__main__":
    main()
