"""Eigenstaendiger Pruefer der Gegenlese (Opus) zu R3_TQ_ECKE_ASTRA.md.

Unabhaengig von scripts/fernziel/ecke_tq/check.py geschrieben: Buchungen,
Kopien und Verluste werden direkt aus der Definition gezaehlt (nicht ueber die
(g,r,s,z)-Formel), danach werden (1'), (3), (5), (2), (8) und die Paritaet
exakt mit Fraction geprueft. Teil D/E rechnet Formelwerte und Vergleiche mit
dem Register. Nur Standardbibliothek, deterministisch (Seeds fest).
"""
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb
import random


def drop(x, idx):
    return tuple(a for k, a in enumerate(x) if k not in idx)


def P(q, t):
    return Fr(comb(t + 2, 2)) * (Fr(q, 2) + Fr(8 * (q - 1), t))


def blocking_set(q, n, f, rng, start):
    """S in [q]^n, das jede Koordinaten-f-Flaeche trifft (gierige Ergaenzung)."""
    S = set(start)
    for free in combinations(range(n), f):
        fixed = [k for k in range(n) if k not in free]
        seen = {tuple(x[k] for k in fixed) for x in S}
        for val in product(range(q), repeat=n - f):
            if val not in seen:
                x = [0] * n
                for k, a in zip(fixed, val):
                    x[k] = a
                for k in free:
                    x[k] = rng.randrange(q)
                S.add(tuple(x))
                seen.add(val)
    return S


# ---------------------------------------------------------------- Teil A
def part_a(q, n, S):
    """(1'), (3), Sum h <= 4R, (5) je Wuerfel, Sum k_C = tR/3, (2)."""
    t = n - 2
    B = q ** t
    d = len(S) - B
    J = comb(n, 2)
    R = J * d
    occ = [Counter(drop(x, (i,)) for x in S) for i in range(n)]
    flat = {}
    for i, j in combinations(range(n), 2):
        flat[(i, j)] = Counter(drop(x, (i, j)) for x in S)

    def m(i, j, w):
        if i > j:
            i, j = j, i
        return flat[(i, j)][drop(w, (i, j))]

    R_check = sum(c - 1 for cnt in flat.values() for c in cnt.values())
    assert R_check == R and all(c >= 1 for cnt in flat.values() for c in cnt.values()) \
        and all(len(cnt) == B for cnt in flat.values())
    V = Fr(0)
    rawsum = 0
    copies = Fr(0)
    W = Counter()
    lost = Fr(0)
    for w in product(range(q), repeat=n):
        if w in S:
            continue
        A = [i for i in range(n) if occ[i][drop(w, (i,))] > 0]
        D = len(A)
        rawsum += D - 1
        if D < 2:
            continue
        wt = Fr(2, D)
        for i, j in combinations(A, 2):
            assert m(i, j, w) >= 2            # gebuchte Flaeche mehrfach belegt
            V += wt
            for r in range(n):
                if r in (i, j):
                    continue
                copies += wt
                if m(i, r, w) == 1 and m(j, r, w) == 1:
                    key = (tuple(sorted((i, j, r))), drop(w, (i, j, r)))
                    W[key] += wt
                else:
                    lost += wt
    assert copies == t * V
    assert rawsum >= (q - 1) * (t + 1 - q) * B - (t + 1) * d          # (1')
    sumW = sum(W.values(), Fr(0))
    assert 0 <= t * V - sumW == lost <= 8 * (q - 1) * R               # (3)
    # Sum ueber besetzte Geraden von h_l <= 4R
    hsum = 0
    # Zaehlung ueber Punkte der Flaeche (Geraden in F, die S treffen)
    for (i, j), cnt in flat.items():
        lines = Counter()
        for x in S:
            if cnt[drop(x, (i, j))] >= 2:
                lines[(i, drop(x, (i,)))] = 1   # i-Gerade in F durch x
                lines[(j, drop(x, (j,)))] = 1
        hsum += len(lines)
    assert hsum <= 4 * R
    # (5) je Dreierschnitt und Sum k_C
    ksum = 0
    worst5 = Fr(0)
    for tri in combinations(range(n), 3):
        cnt = Counter(drop(x, tri) for x in S)
        assert len(cnt) == q ** (n - 3)
        for key, c in cnt.items():
            k = c - q
            assert k >= 0
            ksum += k
            wc = W[(tri, key)]
            assert wc <= Fr(3 * q, 2) * k                               # (5)
            if k:
                worst5 = max(worst5, wc / (q * k))
    assert 3 * ksum == t * R
    assert V <= P(q, t) * d                                            # (2)
    ratio2 = V / (P(q, t) * d) if d else Fr(0)
    ratio3 = (t * V - sumW) / ((q - 1) * R) if d else Fr(0)
    return d, V, ratio2, ratio3, worst5



def linear_oa(q, n, k):
    """RS-artiger Code ueber F_p (p prim): Zeilen (f(a_1),...,f(a_n)), deg f < k,
    a_i = 0..n-2 und eine Spalte 'Leitkoeffizient' (Unendlich)."""
    S = set()
    for coef in product(range(q), repeat=k):
        row = [sum(c * pow(a, e, q) for e, c in enumerate(coef)) % q for a in range(n - 1)]
        row.append(coef[-1])
        S.add(tuple(row))
    return S


def part_a_small(rng):
    """Fast-extreme Mengen: MDS-Code (d=0) plus wenige Zusatzpunkte; q=2 erschoepfend."""
    lines = []
    for q, n in ((3, 4), (5, 4), (5, 5), (7, 4)):
        base = linear_oa(q, n, n - 2)
        assert len(base) == q ** (n - 2)
        best = best3 = Fr(0)
        for extra in (1, 2, 3, 5, 8):
            S = set(base)
            while len(S) < len(base) + extra:
                S.add(tuple(rng.randrange(q) for _ in range(n)))
            d, V, r2, r3, w5 = part_a(q, n, S)
            best, best3 = max(best, r2), max(best3, r3)
        lines.append(f"q={q} n={n}: MDS + 1,2,3,5,8 Punkte, max V/(Pd)={float(best):.4f}, "
                     f"max (tV-W)/((q-1)R)={float(best3):.4f}  OK")
    # q=2, n=4: alle Mengen mit hoechstens 7 Punkten, die jede 2-Flaeche treffen
    pts = list(product(range(2), repeat=4))
    cnt = 0
    best = best3 = Fr(0)
    for size in range(4, 8):
        for sub in combinations(pts, size):
            S = set(sub)
            ok = all(len({drop(x, (i, j)) for x in S}) == 4 for i, j in combinations(range(4), 2))
            if not ok:
                continue
            d, V, r2, r3, w5 = part_a(2, 4, S)
            cnt += 1
            best, best3 = max(best, r2), max(best3, r3)
    lines.append(f"q=2 n=4: alle {cnt} blockierenden Mengen mit |S|<=7, max V/(Pd)={float(best):.4f}, "
                 f"max (tV-W)/((q-1)R)={float(best3):.4f}  OK")
    return lines

# ---------------------------------------------------------------- Teil B
def part_b(q, S):
    """Punktierung und Paritaet (Paragraph 4) direkt; liefert Bilanzwerte."""
    n = q + 2
    B = q ** (q - 1)
    d = len(S) - B
    b = 1 + n * (q - 1)
    near = set()
    for x in S:
        near.add(x)
        for i in range(n):
            for a in range(q):
                if a != x[i]:
                    near.add(x[:i] + (a,) + x[i + 1:])
    far = [x for x in product(range(q), repeat=n) if x not in near]
    assert len(far) >= q ** 3 * B - b * (B + d)
    devsum = 0
    D_of = []
    for i in range(n):
        Si = {drop(x, (i,)) for x in S}
        di = len(Si) - B
        assert 0 <= di <= d
        occ = [{drop(y, (j,)) for y in Si} for j in range(n - 1)]
        dev = 0
        raw = 0
        Di = {}
        for y in product(range(q), repeat=n - 1):
            if y in Si:
                continue
            D = sum(1 for j in range(n - 1) if drop(y, (j,)) in occ[j])
            Di[y] = D
            dev += abs(D - 1)
            raw += D - 1
        assert raw >= -q * di                                       # (1') bei t=q-1
        assert dev <= (2 * P(q, q - 1) + q) * di                    # (8)
        devsum += dev
        D_of.append(Di)
    odd_hits = 0
    total = 0
    for x in far:
        degs = []
        for i in range(n):
            y = drop(x, (i,))
            # Grad von i im Spaltengraph direkt
            deg = 0
            for j in range(n):
                if j == i:
                    continue
                ij = (min(i, j), max(i, j))
                if any(drop(s, ij) == drop(x, ij) for s in S_by[ij].get(drop(x, ij), ())):
                    deg += 1
            assert deg == D_of[i][y]
            degs.append(deg)
        s = sum(abs(g - 1) for g in degs)
        total += s
        if n % 2 == 1:
            assert s >= 1
            odd_hits += 1
        else:
            pass
    assert total <= q * devsum
    if n % 2 == 1:
        assert len(far) <= q * devsum
        lhs = q ** 3 * B - b * (B + d)
        assert lhs <= n * q * (2 * P(q, q - 1) + q) * d             # (7) Vorform
    return d, len(far), total, devsum


S_by = {}


def index_flats(S, n):
    S_by.clear()
    for ij in combinations(range(n), 2):
        dct = {}
        for s in S:
            dct.setdefault(drop(s, ij), []).append(s)
        S_by[ij] = dct


# ---------------------------------------------------------------- Koerper
def gf2_mul(a, b, h, poly):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> h:
            a ^= poly
    return r


POLY = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011}


def hyperoval_cols(q):
    if q & (q - 1) == 0:
        h = q.bit_length() - 1
        mul = lambda a, b: gf2_mul(a, b, h, POLY[h])
        add = lambda a, b: a ^ b
        neg = lambda a: a
    else:
        mul = lambda a, b: a * b % q
        add = lambda a, b: (a + b) % q
        neg = lambda a: (-a) % q
    cols = [(1, a, mul(a, a)) for a in range(q)] + [(0, 1, 0), (0, 0, 1)]
    return cols, mul, add, neg


def det3(c, mul, add, neg):
    (a, b, e), (f, g, h), (i, j, k) = c
    t1 = mul(a, add(mul(g, k), neg(mul(h, j))))
    t2 = mul(f, add(mul(b, k), neg(mul(e, j))))
    t3 = mul(i, add(mul(b, h), neg(mul(e, g))))
    return add(add(t1, neg(t2)), t3)


def part_c():
    out = []
    for q in (2, 4, 8, 16, 3, 5, 7):
        cols, mul, add, neg = hyperoval_cols(q)
        bad = [tr for tr in combinations(range(q + 2), 3)
               if det3([cols[x] for x in tr], mul, add, neg) == 0]
        out.append((q, len(bad), bad[:1]))
    return out


def hyperoval_code(q):
    """Kern der Pruefmatrix fuer q = 4: alle x mit H x = 0."""
    cols, mul, add, neg = hyperoval_cols(q)
    n = q + 2
    S = set()
    for x in product(range(q), repeat=n):
        ok = True
        for row in range(3):
            acc = 0
            for k in range(n):
                acc = add(acc, mul(cols[k][row], x[k]))
            if acc:
                ok = False
                break
        if ok:
            S.add(x)
    return S


# ---------------------------------------------------------------- Teil D
def bound6(q, t):
    return Fr((q - 1) * (t + 1 - q)) / (P(q, t) + t + 1)


def bound7(q):
    n = q + 2
    b = 1 + n * (q - 1)
    return Fr(q ** 3 - b) / (b + n * q * (2 * P(q, q - 1) + q))


def ceil_fr(x):
    return -((-x.numerator) // x.denominator)


def r2k_min(q):
    n = q + 2
    V = q * q + q - 1
    rhs = q ** (q - 1) * (q ** 3 - V)
    c = V + n * q ** 4
    pi = lambda x: (x % (q - 1)) * (q - 1 - x % (q - 1))
    x = -((-rhs) // c)
    while c * x - n * q * q * (q + 1) * pi(x) < rhs:
        x += 1
    return x


def part_e(q):
    """Lokale Muster aus Paragraph 5, nur Wuerfelachsen."""
    h = (q - 1) // 2
    typ1 = {(0, 0, 0)} | {(0, i, i) for i in range(1, h + 1)} \
        | {(i, 0, i + h) for i in range(1, h + 1)} | {(i + h, i + h, 0) for i in range(1, h + 1)}
    typ2 = {(a, 0, 0) for a in range(q)} | {(0, a, 0) for a in range(q)} | {(0, 0, a) for a in range(q)}
    res = []
    for S in (typ1, typ2):
        cnt = [Counter(x[c] for x in S) for c in range(3)]
        assert all(len(cnt[c]) == q for c in range(3))
        k = len(S) - q
        Wc = Fr(0)
        for w in product(range(q), repeat=3):
            if w in S:
                continue
            A = [i for i in range(3)
                 if any(all(y[c] == w[c] for c in range(3) if c != i) for y in S)]
            if len(A) < 2:
                continue
            for i, j in combinations(A, 2):
                r = 3 - i - j
                # Querflaechen: ir-Flaeche fixiert j, jr-Flaeche fixiert i
                if cnt[j][w[j]] == 1 and cnt[i][w[i]] == 1:
                    Wc += Fr(2, len(A))
        res.append((k, Wc))
    return res


def main():
    rng = random.Random(20261223)
    print("Gegenlese Opus zu R3_TQ_ECKE_ASTRA.md, eigener Pruefer")
    print("== A: Paragraph 1-2 direkt aus der Definition ==")
    cases = [(2, 4, 6), (3, 4, 4), (3, 5, 6), (4, 6, 2), (5, 5, 2), (4, 4, 3)]
    nA = 0
    for q, n, reps in cases:
        best2 = best3 = best5 = Fr(0)
        dmin = None
        for rep in range(reps):
            dens = rng.choice((0.0, 0.02, 0.1))
            start = [tuple(rng.randrange(q) for _ in range(n))
                     for _ in range(int(dens * q ** (n - 2)))]
            S = blocking_set(q, n, 2, rng, start)
            d, V, r2, r3, w5 = part_a(q, n, S)
            nA += 1
            best2, best3, best5 = max(best2, r2), max(best3, r3), max(best5, w5)
            dmin = d if dmin is None else min(dmin, d)
        print(f"q={q} n={n} t={n-2}: {reps} Mengen, min d={dmin}, "
              f"max V/(Pd)={float(best2):.4f}, max (tV-W)/((q-1)R)={float(best3):.4f}, "
              f"max W_C/(qk)={float(best5):.4f}  OK")
    for line in part_a_small(rng):
        print(line)
    print(f"A: {nA} Zufallsmengen und die Faelle darueber: (1'),(3),Sum h<=4R,(5),Sum k=tR/3,(2) alle exakt erfuellt")

    print("== B: Punktierung und Paritaet (Paragraph 4) ==")
    for q, reps in ((3, 3), (5, 1)):
        for rep in range(reps):
            S = blocking_set(q, q + 2, 3, rng, [])
            index_flats(S, q + 2)
            d, nfar, tot, dev = part_b(q, S)
            print(f"q={q}: d={d}, Woerter im Abstand>=2: {nfar}, "
                  f"Sum_x Sum_i |deg-1| = {tot} <= q*Sum dev = {q*dev}  OK")
    S = hyperoval_code(4)
    assert len(S) == 4 ** 3
    index_flats(S, 6)
    d, nfar, tot, dev = part_b(4, S)
    print(f"q=4 Hyperoval-Kern: d={d}, far={nfar}, Sum|deg-1|={tot}, Sum dev={dev} "
          f"(Positivkontrolle: Spaltengraph 1-regulaer)")

    print("== C: Hyperovalbau, abhaengige Spaltentripel ==")
    for q, nb, ex in part_c():
        print(f"q={q}: {nb} abhaengige Tripel" + (f", z.B. {ex[0]}" if ex else ""))

    print("== D: Formelwerte (exakt) ==")
    print("(6) bei t=q+j, normiert q^(t-2); Grenzwert 4(j+1)")
    for q in (5, 11, 101, 1001, 10**5 + 1):
        row = [float(bound6(q, q + j) * q * q) for j in range(4)]
        print(f"  q={q}: " + ", ".join(f"j={j}: {v:.6f}" for j, v in enumerate(row)))
    print("(7) gegen R2-K, ungerade q: Mindestueberschuss, normiert q^(q-3)")
    cross = None
    for q in range(3, 44, 2):
        d7 = ceil_fr(bound7(q) * q ** (q - 1))
        dk = r2k_min(q)
        if cross is None and d7 > dk:
            cross = q
        if q <= 23 or q in (31, 43):
            print(f"  q={q}: (7) {d7} ({d7 / q**(q-3):.4f}), R2-K {dk} ({dk / q**(q-3):.4f})")
    print(f"  erstes ungerades q mit (7) > R2-K: {cross}")
    print("(6) bei t=q gegen Satz O (3,01 ab q>=48559; >3 ab q=4592):")
    f3 = next(q for q in range(2, 10**4) if bound6(q, q) * q * q > 3)
    f301 = next(q for q in range(2, 10**4) if bound6(q, q) * q * q > Fr(301, 100))
    print(f"  (6) > 3 ab q={f3}, > 3,01 ab q={f301}")
    print("(6) gegen Nr. 313 (K3D-gewichtet g(q,t), q>=4) im Bereich q<=t<=2q-2:")
    def g313(q, t):
        return Fr(105 * (q - 1) * (t + 1 - q)) / (104 * q * comb(t + 2, 2) + 105 * (t + 1))
    for q in (4, 5, 7, 11, 17, 31, 101):
        better = [t for t in range(q, 2 * q - 1) if bound6(q, t) > g313(q, t)]
        worse = [t for t in range(q, 2 * q - 1) if bound6(q, t) < g313(q, t)]
        print(f"  q={q}: (6) staerker fuer t in {better[0] if better else '-'}..{better[-1] if better else '-'}"
              f" ({len(better)} Werte), Nr. 313 staerker fuer {len(worse)} Werte"
              + (f" (t={worse[0]}..{worse[-1]})" if worse else ""))
    print("(6) bei t=q gegen Nr. 306 (d/Q >= 2(q-1)/(q+1+2/q^2)):")
    def b306(q):
        return Fr(2 * (q - 1)) / (q + 1 + Fr(2, q * q))
    first = next(q for q in range(2, 10**4) if bound6(q, q) * q * q > b306(q))
    print(f"  (6) staerker ab q={first}")
    for q, reg in ((4, 38), (5, 334), (6, 3535)):
        v = ceil_fr(bound6(q, q) * q ** q)
        print(f"  q={q}, t=q: (6) gibt Delta>={v}; Register Nr. {273+q}: Delta>={reg}")
    v5 = ceil_fr(bound7(5) * 5 ** 4)
    print(f"  q=5, t=4: (7) gibt Delta(4,7,5)>={v5} (kein OA(5^4;4,7,5); Nr. 357 nennt KKOe)")

    print("== E: lokale Muster aus Paragraph 5 ==")
    for q in range(3, 32, 2):
        (k1, w1), (k2, w2) = part_e(q)
        h = (q - 1) // 2
        assert k1 == h and w1 == 3 * h * (h - 1)
        assert k2 == 2 * (q - 1) and w2 == 3 * (q - 1) ** 2
    print("  q=3..31 ungerade: k=h, W=3h(h-1) und k=2(q-1), W=3(q-1)^2  OK")
    print("ENDE")


if __name__ == "__main__":
    main()
