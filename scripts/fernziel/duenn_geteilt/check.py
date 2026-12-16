"""Duenn und geteilt (Nr. 234): exakte Identitaeten und duenne Modellvariante.

Teil A: Schnittidentitaet e_r(W) = Summe (m-1) je Orientierung, fuer alle
        Teilwuerfel der Dimension r = 3..5 von CA(328;4,6,4); Orientierungsbilanz.
Teil B: Modell Nr. 233 mit Farbe, die von den uebrigen D-Werten abhaengt.
        Geprueft: Plaetze je Viererblock, D-Nachbarn, Rechteckpaare je K-Gerade.
Nur Standardbibliothek. Seed 20261216. NEG=1: Negativkontrollen (Exit 1).
"""
import os
import random
import sys
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
from pathlib import Path

NEG = os.environ.get('NEG') == '1'
fails = []


def ok(cond, msg):
    if not cond:
        fails.append(msg)


# ---------------------------------------------------------------- Teil A
def part_a():
    root = Path(__file__).resolve().parents[1]
    rows = [tuple(map(int, l.split())) for l in
            (root/'nachopt464/out/CA_328_4_6_4_start_c0.txt').read_text().split('\n') if l.strip()]
    q, n = 4, 6
    S = sorted(set(rows))
    if NEG:
        S = S[:-1]          # eine Zeile gestrichen: keine Ueberdeckung mehr
    d = len(S)-q**q
    pairs = list(combinations(range(n), 2))
    m = {}
    for o in pairs:
        c = Counter(tuple(y[i] for i in range(n) if i not in o) for y in S)
        m[o] = c
    hit = all(len(m[o]) == q**q for o in pairs)
    ok(hit, 'A: nicht jede Flaeche getroffen')
    R = sum(v-1 for o in pairs for v in m[o].values())
    ok(R == len(pairs)*d, 'A: R != J d')
    print(f'A q={q} N={len(S)} d={d} R={R} alle Flaechen getroffen={hit}')
    big = 3                 # "gross" im Kleinfall: m >= 3
    Rbig = sum(v-1 for o in pairs for v in m[o].values() if v >= big)
    for r in (3, 4, 5):
        bad = cubes = active = 0
        sum_e = sum_b = sum_max = 0
        spread = Counter()
        for free in combinations(range(n), r):
            fixed = [i for i in range(n) if i not in free]
            cnt = Counter(tuple(y[i] for i in fixed) for y in S)
            # Ueberschuss je Orientierung in jedem Wuerfel
            per = {}
            for o in combinations(free, 2):
                rest = [i for i in range(n) if i not in o]
                pos = [rest.index(i) for i in fixed]
                acc, accb = Counter(), Counter()
                for key, v in m[o].items():
                    w = tuple(key[p] for p in pos)
                    acc[w] += v-1
                    if v >= big:
                        accb[w] += v-1
                per[o] = (acc, accb)
            for w in product(range(q), repeat=n-r):
                e = cnt[w]-q**(r-2)
                cubes += 1
                es = [per[o][0][w] for o in per]
                bs = [per[o][1][w] for o in per]
                if any(x != e for x in es):
                    bad += 1
                if e > 0:
                    active += 1
                    spread[sum(1 for b in bs if b > 0)] += 1
                sum_e += e
                sum_b += sum(bs)
                sum_max += max(bs)
        ok(bad == 0, f'A: Schnittidentitaet verletzt r={r}')
        ok(comb(r, 2)*sum_e == comb(n-2, r-2)*R, f'A: Summe e_r r={r}')
        ok(sum_b == comb(n-2, r-2)*Rbig, f'A: Summe b_o r={r}')
        # Orientierungsschranke: C(n-2,r-2) R >= C(r,2) Summe max_o b_o
        ok(comb(n-2, r-2)*R >= comb(r, 2)*sum_max, f'A: Orientierungsschranke r={r}')
        print(f'A r={r} Summe_max={sum_max} mu_r={sum_b/sum_max:.6f} von {comb(r,2)} '
              f'Schranke R>={comb(r,2)*sum_max/comb(n-2,r-2):.2f}')
        print(f'A r={r} Wuerfel={cubes} aktiv={active} verletzt={bad} '
              f'Summe_e={sum_e} C(r,2)*Summe_e={comb(r,2)*sum_e} '
              f'Summe_b={sum_b} Anteil={sum_b/(comb(r,2)*sum_e):.6f} '
              f'Orientierungen_mit_grossen={dict(sorted(spread.items()))}')
    print(f'A R_gross/R={Rbig}/{R}={Rbig/R:.6f}')


# ---------------------------------------------------------------- Teil B
def part_b(p, rng, samples):
    h, q = p*p, p**3
    n = q+2-p               # D-Richtungen
    assert p % 4 == 3

    def mul(a, b):
        x, y, u, v = a % p, a//p, b % p, b//p
        return (x*u-y*v) % p+p*((x*v+y*u) % p)

    def add(a, b):
        return (a+b) % p+p*((a//p+b//p) % p)

    def neg(a):
        return (-a) % p+p*((-(a//p)) % p)

    inv = {a: next(b for b in range(1, h) if mul(a, b) == 1) for a in range(1, h)}
    slope = [1+i % (h-1) for i in range(n)]
    gam = [1+(3*i+1) % (h-1) for i in range(n)]     # Gewichte der Farbe, nie 0

    def base(i, j):          # Kantenfaerbung wie in Nr. 233, als Element von U
        t = (i+j) % q
        return t % h, t//h   # (L-Teil, F_p-Teil)

    def color(i, j, x, thin=True):
        c1, c2 = base(i, j)
        if thin and not NEG:
            for l in range(n):
                if l != i and l != j:
                    c1 = add(c1, mul(gam[l], x[l]))
        return c1, c2

    def ksum(x):             # linke Seite von (2): (Summe x, Summe a x)
        s1 = s2 = 0
        for l in range(n):
            s1 = add(s1, x[l])
            s2 = add(s2, mul(slope[l], x[l]))
        return s1, s2

    def rand_y():            # D-Teil eines Y-Punkts: zweite Komponente in F_p
        while True:
            x = [rng.randrange(h) for _ in range(n)]
            s1, s2 = ksum(x)
            if s2 < p:
                return x, (s1, s2)

    def platz_point(i, j, x, b):
        # Y-Punkt des Platzes: x_i + x_j = t1, a_i x_i + a_j x_j = t2
        s1, s2 = ksum(x)
        t1 = add(add(b[0], neg(s1)), add(x[i], x[j]))
        t2 = add(add(b[1], neg(s2)), add(mul(slope[i], x[i]), mul(slope[j], x[j])))
        det = add(slope[j], neg(slope[i]))
        xi = mul(add(mul(slope[j], t1), neg(t2)), inv[det])
        return xi, add(t1, neg(xi))

    # (i) Plaetze je Viererblock (ij; kl), k,l in D: K-Summe und Rest fest
    worst = Counter()
    for _ in range(samples):
        i, j, k, l = rng.sample(range(n), 4)
        if slope[i] == slope[j]:
            continue
        x = [rng.randrange(h) for _ in range(n)]
        for thin in (False, True):
            hist = Counter()
            for xk, xl in product(range(h), repeat=2):
                x[k], x[l] = xk, xl
                hist[color(i, j, x, thin)] += 1
            worst[thin] = max(worst[thin], max(hist.values()))
    ok(worst[False] == h*h, f'B p={p}: Original nicht dicht')
    ok(worst[True] <= h, f'B p={p}: duenne Variante hat mehr als h Plaetze je Block')
    # (ii) D-Nachbarn: Aenderung einer uebrigen D-Koordinate aendert die Farbe
    nb = 0
    for _ in range(samples):
        i, j, l = rng.sample(range(n), 3)
        x = [rng.randrange(h) for _ in range(n)]
        c0 = color(i, j, x)
        for v in range(h):
            if v != x[l]:
                y = list(x)
                y[l] = v
                nb += color(i, j, y) == c0
    ok(nb == 0, f'B p={p}: benachbarte Plaetze gleicher Farbe: {nb}')
    # (iii) Rechteckpaare je belegter K-Gerade, mit Kontrolle des Platzpunkts
    lo = 1.0
    tot = rect = same = dist = 0
    for _ in range(max(2, samples//20)):
        x, s = rand_y()
        mine = bad = 0
        allp = 0
        for i, j in combinations(range(n), 2):
            if slope[i] == slope[j]:
                continue
            allp += 1
            b = color(i, j, x)
            xi, xj = platz_point(i, j, x, b)
            z = list(x)
            z[i], z[j] = xi, xj
            ok(ksum(z) == b, f'B p={p}: Platzpunkt falsch')
            if b == s:
                same += 1
                ok((xi, xj) == (x[i], x[j]), f'B p={p}: Y-Punkt nicht Platzpunkt')
            elif xi == x[i] or xj == x[j]:
                dist += 1
            else:
                mine += 1
        tot += allp
        rect += mine
        lo = min(lo, mine/allp)
    ok(lo > 0.5, f'B p={p}: weniger als die Haelfte Rechteckpaare')
    print(f'B p={p} q={q} h={h} n={n} Plaetze_je_Block original={worst[False]} '
          f'duenn={worst[True]} (h={h}, 2q={2*q}) D-Nachbarn_gleicher_Farbe={nb} '
          f'Rechteckpaare={rect}/{tot} min_Anteil={lo:.4f} '
          f'Platzpunkt={same} ausgezeichnete_Reihen={dist}')


def main():
    rng = random.Random(20261216)
    part_a()
    part_b(3, rng, 400)
    part_b(7, rng, 60)
    if fails:
        for f in sorted(set(fails)):
            print('FAIL', f)
        sys.exit(1)
    print('ALL CHECKS PASSED')


main()
