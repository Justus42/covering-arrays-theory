"""Gegenlese Astra-Linie (Opus): exakte Zwischenschritte von Nr. 232 (Viererblock-
Schranke) und Nr. 229 (Konkurrenz auf der Aussengeraden) an kleinen echten Mengen.

Eigener Code, ohne check.py/weights.py (Astra). Voller Raum [q]^(q+2), keine
Quotienten. Gewichte ganzzahlig mit Lv = lcm(1..q+2) skaliert.

Nr. 232: Zeilengewichte w(F,y) bei zufaelliger Vertreterwahl (Seed), alle drei
Eigenschaften, Singleton-Teil je Block, Blockungleichung, LHS von (1) direkt aus
den Blockwerten V4 (nicht aus der Restlast), Schranke (1) und die schaerfere
Form 2q(q-1)Jd, Folgerung mit delta = 1.
Nr. 229: Tripel (F,k,y) mit Streichungen 1-3 fuer freie Parameter (h, s, Z),
(1) je Gerade, Eindeutigkeit von F, Gradschranke, Tripel je (g,x), (2) global,
harmonische Schranke, Identitaet Sum u r = 2 Sum_{m>s} m, Jensen-Schritt je g.

NEG=1: Negativkontrollen (Exit 1 erwartet):
  232: Blockungleichung ohne Singleton-Term; Schranke (1) mit gestrichenen Zeilen
       (keine Ueberdeckung, R != Jd).
  229: (1) ohne Streichung 3 bzw. ohne Streichung 1.
"""
import os
import random
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb, lcm
from pathlib import Path

NEG = bool(os.getenv("NEG"))
SEED = 20261216
FAILS = Counter()
EXAMPLE = {}
STATS = []


def fail(tag, msg):
    FAILS[tag] += 1
    EXAMPLE.setdefault(tag, msg)


class Arr:
    def __init__(self, q, S, label, need_cover=True):
        self.q, self.n, self.label = q, q + 2, label
        n = self.n
        self.pw = [q ** k for k in range(n)]
        self.S = set(S)
        self.B = q ** q
        self.J = n * (n - 1) // 2
        self.d = len(self.S) - self.B
        self.lpts = defaultdict(list)
        self.fpts = defaultdict(list)
        for x in self.S:
            for dd in range(n):
                self.lpts[self.lkey(dd, x)].append(x)
            for i, j in combinations(range(n), 2):
                self.fpts[self.fkey(i, j, x)].append(x)
        self.covered = len(self.fpts) == self.J * q ** q
        if need_cover and not self.covered:
            raise SystemExit(f"{label}: nicht jede Flaeche getroffen")
        self.M = max(len(v) for v in self.lpts.values())
        self.R = sum(len(v) - 1 for v in self.fpts.values()) - (self.J * q ** q - len(self.fpts))
        self.tcache = {}

    def co(self, x, k):
        return (x // self.pw[k]) % self.q

    def lkey(self, d, x):
        return (d, x - self.co(x, d) * self.pw[d])

    def fkey(self, i, j, x):
        if i > j:
            i, j = j, i
        return (i, j, x - self.co(x, i) * self.pw[i] - self.co(x, j) * self.pw[j])

    def occ(self, g):
        return len(self.lpts.get(g, ()))

    def occdirs(self, x):
        return [dd for dd in range(self.n) if self.lkey(dd, x) in self.lpts]

    def t(self, x):
        if x not in self.tcache:
            self.tcache[x] = len(self.occdirs(x))
        return self.tcache[x]

    def msize(self, F):
        return len(self.fpts.get(F, ()))

    def grid(self, F):
        i, j, base = F
        pts = self.fpts.get(F, [])
        ai = sorted({self.co(x, i) for x in pts})  # Werte von x_i mit Punkt
        bj = sorted({self.co(x, j) for x in pts})
        return ai, bj


# ---------------------------------------------------------------- Nr. 232
def check232(A, rng, neg_drop_singleton=False, neg_full_credit=False):
    q, n, pw, S = A.q, A.n, A.pw, A.S
    Lv = lcm(*range(1, n + 1))
    rep = {g: rng.choice(pts) for g, pts in A.lpts.items()}
    w = defaultdict(int)       # (F, y) -> Gewicht * Lv
    v = defaultdict(int)       # F -> v * Lv
    for x in range(q ** n):
        if x in S:
            continue
        od = A.occdirs(x)
        t = len(od)
        if t < 2:
            continue
        for d1, d2 in combinations(od, 2):
            F = A.fkey(d1, d2, x)
            v[F] += 2 * Lv // t
            if neg_full_credit:  # NEG: ganze 2/t an einen Vertreter
                w[(F, rep[A.lkey(d1, x)])] += 2 * Lv // t
            else:
                w[(F, rep[A.lkey(d1, x)])] += Lv // t
                w[(F, rep[A.lkey(d2, x)])] += Lv // t
    # Eigenschaften der Gewichte
    sumF = defaultdict(int)
    for (F, y), val in w.items():
        sumF[F] += val
        if val > (q - 1) * Lv:
            fail("232 w(F,y)<=q-1" + (" [NEG volle Gutschrift]" if neg_full_credit else ""), (A.label, F, y, val))
        if F != A.fkey(F[0], F[1], y):
            fail("232 y in F", (A.label, F, y))
    for F in set(v) | set(sumF):
        if sumF[F] != v[F]:
            fail("232 Sum_y w = v", (A.label, F))
    rowsum = defaultdict(int)
    wy = defaultdict(dict)     # y -> {(i,j): w(F_ij(y), y)}
    for (F, y), val in w.items():
        rowsum[y] += val
        wy[y][(F[0], F[1])] = val
    mx = max(rowsum.values()) if rowsum else 0
    if mx > (q + 2) * (q - 1) * Lv:
        fail("232 Sum_F w(F,y)<=(q+2)(q-1)" + (" [NEG volle Gutschrift]" if neg_full_credit else ""), (A.label, mx))
    # schaerfer: fuer festes kl nur ij disjunkt zu kl
    sharp_max = 0
    for y, dct in wy.items():
        for kl in combinations(range(n), 2):
            s_ = sum(val for (i, j), val in dct.items() if i not in kl and j not in kl)
            sharp_max = max(sharp_max, s_)
            if s_ > q * (q - 1) * Lv:
                fail("232 Sum_{ij disj kl} w <= q(q-1)", (A.label, y, kl, s_))
    # Bloecke: Schluessel (i,j,k,l,basis) mit ij innen (i<j), kl aussen (k<l)
    V4 = defaultdict(int)
    for F, val in v.items():
        i, j, base = F
        for k, l in combinations([c for c in range(n) if c not in (i, j)], 2):
            bk = base - A.co(base, k) * pw[k] - A.co(base, l) * pw[l]
            V4[(i, j, k, l, bk)] += val
    sing = defaultdict(int)
    dirty = defaultdict(int)
    for y, dct in wy.items():
        for k, l in combinations(range(n), 2):
            nonsing = A.msize(A.fkey(k, l, y)) >= 2
            for (i, j), val in dct.items():
                if i in (k, l) or j in (k, l):
                    continue
                bk = y - sum(A.co(y, c) * pw[c] for c in (i, j, k, l))
                if nonsing:
                    dirty[(i, j, k, l, bk)] += val
                else:
                    sing[(i, j, k, l, bk)] += val
    X = q * q * (q - 1) * Lv
    for key, val in sing.items():
        if val > X:
            fail("232 Singleton-Teil <= q^2(q-1)", (A.label, key, val))
    lhs = 0
    nblock_pos = 0
    for key, val in V4.items():
        if val != sing[key] + dirty[key]:
            fail("232 V4 = sing + dirty", (A.label, key))
        bound = dirty[key] if neg_drop_singleton else X + dirty[key]
        if val > bound:
            fail("232 Blockungleichung" + (" (NEG ohne Singleton)" if neg_drop_singleton else ""),
                 (A.label, key, val, bound))
        if val > X:
            lhs += val - X
            nblock_pos += 1
    R = A.R
    rhs = 2 * (q - 1) * (q + 2) * R * Lv
    rhs_sharp = 2 * q * (q - 1) * R * Lv
    inc = sum(len(p) for p in A.fpts.values() if len(p) >= 2)
    if inc > 2 * R:
        fail("232 Sum_{m>=2} m <= 2R", (A.label, inc, R))
    if lhs > rhs:
        fail("232 (1)", (A.label, lhs, rhs))
    if lhs > rhs_sharp:
        fail("232 (1) scharf 2q(q-1)Jd", (A.label, lhs, rhs_sharp))
    # Folgerung delta = 1: Masse der Paare (F,kl) in Bloecken ueber 2q^2(q-1)
    sumv = sum(v.values())
    high_mass = sum(val for val in V4.values() if val > 2 * X)
    if high_mass > 2 * lhs:  # V4 <= (1+1/delta)(V4-X)
        fail("232 Folgerung (1+1/delta)", (A.label, high_mass, lhs))
    if A.covered and sumv < Lv * ((q - 1) * A.B - (q + 1) * A.d):
        fail("232 K3'", A.label)
    STATS.append(f"232 {A.label}: q={q} |S|={len(S)} M={A.M} R={R} Jd={A.J * A.d} "
                 f"max Zeilenlast={Fraction(mx, Lv)} max(ij disj kl)={Fraction(sharp_max, Lv)} "
                 f"LHS(1)={Fraction(lhs, Lv)} Bloecke>0={nblock_pos} "
                 f"RHS(1)={2 * (q - 1) * (q + 2) * R} scharf={2 * q * (q - 1) * R} "
                 f"Sum v={Fraction(sumv, Lv)} Masse>2X={Fraction(high_mass, Lv)} "
                 f"Anteil={float(high_mass) / (comb(q, 2) * sumv) if sumv else 0:.4f} "
                 f"Schranke Anteil={2 * 2 * (q - 1) * (q + 2) * R * Lv / (comb(q, 2) * sumv) if sumv else 0:.4f}")


# ---------------------------------------------------------------- Nr. 229
def check229(A, h, s, Z, mode=""):
    """mode: '' normal, 'no3' ohne Streichung 3, 'no1' ohne Streichung 1."""
    q, n, pw, S, M = A.q, A.n, A.pw, A.S, A.M
    Q = q + 1
    info = {}
    for F, pts in A.fpts.items():
        ai, bj = A.grid(F)
        info[F] = (len(pts), len(ai), len(bj))
    H = {F for F, (m, a, b) in info.items() if min(a, b) >= q - h}
    Dc = {}

    def D(l):
        if l not in Dc:
            d, lb = l
            Dc[l] = sum(A.fkey(d, c, lb) in H for c in range(n) if c != d)
        return Dc[l]

    rc = {}

    def r(g):
        if g not in rc:
            d, gb = g
            rc[g] = sum(A.msize(A.fkey(d, c, gb)) > s for c in range(n) if c != d)
        return rc[g]

    triples = []
    harm = Fraction(0)
    harm_bound_total = 0
    for F in H:
        i, j, base = F
        ai, bj = A.grid(F)
        mi = [al for al in range(q) if al not in ai]
        mj = [be for be in range(q) if be not in bj]
        if not mi or not mj:
            continue
        harm_F = Fraction(0)
        for k in range(n):
            if k in (i, j):
                continue
            g0 = A.co(base, k)
            other_par = any(A.fkey(i, j, base + (gm - g0) * pw[k]) in H for gm in range(q) if gm != g0)
            for al in mi:
                for be in mj:
                    x = base + al * pw[i] + be * pw[j]
                    for y in A.lpts.get(A.lkey(k, x), ()):
                        # x leer: y != x
                        tx = A.t(x)
                        harm_F += Fraction(1, tx)
                        if other_par and mode != "no1":
                            continue
                        li = A.lkey(i, x)  # i-Gerade durch x (in F)
                        lj = A.lkey(j, x)
                        if D(li) > Z or D(lj) > Z:
                            continue
                        if mode != "no3" and (A.msize(A.fkey(i, k, x)) > s or A.msize(A.fkey(j, k, x)) > s):
                            continue
                        triples.append((F, k, y, x))
        harm += harm_F
        if harm_F > len(mi) * len(mj) * M:
            fail("229 harmonisch je F", (A.label, F))
        harm_bound_total += h * h * M
    if harm > len(H) * h * h * M:
        fail("229 harmonisch", (A.label, harm))
    # Gruppierung nach g
    Ng = Counter()
    pairF = defaultdict(set)
    gx = defaultdict(list)
    for F, k, y, x in triples:
        g = A.lkey(k, y)
        Ng[g] += 1
        pairF[(g, F[0], F[1])].add(F)
        gx[(g, x)].append((F[0], F[1]))
    for key, Fs in pairF.items():
        if len(Fs) > 1:
            fail("229 F eindeutig je (g,ij)" + (f" [{mode}]" if mode else ""), (A.label, key))
    for g, N in Ng.items():
        u = A.occ(g)
        if N > u * comb(q + 1 - r(g), 2):
            fail("229 (1)" + (f" [{mode}]" if mode else ""), (A.label, g, N, u, r(g)))
        if N > 0:
            z = Fraction(r(g), Q)
            if r(g) > Q - 2:
                fail("229 r<=Q-2", (A.label, g))
            elif N * z / (1 - z) ** 2 > Fraction(Q, 2) * u * r(g):
                fail("229 Jensen je g" + (f" [{mode}]" if mode else ""), (A.label, g))
    maxgx = 0
    for (g, x), prs in gx.items():
        cnt = Counter()
        for i, j in set(prs):
            cnt[i] += 1
            cnt[j] += 1
        for dd, deg in cnt.items():
            if deg > D(A.lkey(dd, x)) or deg > Z:
                fail("229 Grad <= D <= Z", (A.label, g, x, dd, deg))
        maxgx = max(maxgx, len(prs))
        if len(prs) > A.occ(g) * len(set(prs)) or 2 * len(set(prs)) > (q + 1) * Z:
            fail("229 Tripel je (g,x)", (A.label, g, x))
    # (2) global
    lhs2 = 0
    npos = 0
    for g, pts in A.lpts.items():
        d, gb = g
        for val in range(q):
            x = gb + val * pw[d]
            if x in S:
                continue
            ex = A.t(x) - 1 - r(g)
            if ex > 0:
                lhs2 += ex
                npos += 1
    mid2 = 2 * sum(a * b - m for F, (m, a, b) in info.items() if m <= s)
    if lhs2 > mid2:
        fail("229 (2) erste Ungleichung", (A.label, lhs2, mid2))
    if mid2 > 2 * s * A.R:
        fail("229 (2) zweite Ungleichung", (A.label, mid2, 2 * s * A.R))
    # Identitaet Sum u r = 2 Sum_{m>s} m
    sur = sum(len(pts) * r(g) for g, pts in A.lpts.items())
    big = 2 * sum(m for (m, a, b) in info.values() if m > s)
    if sur != big:
        fail("229 Sum u r = 2 Sum_{m>s} m", (A.label, sur, big))
    STATS.append(f"229 {A.label} h={h} s={s} Z={Z}{' ' + mode if mode else ''}: |H|={len(H)} "
                 f"Tripel={len(triples)} Geraden={len(Ng)} max r={max([r(g) for g in Ng], default=0)} "
                 f"max N_g={max(Ng.values(), default=0)} max je(g,x)={maxgx} "
                 f"(2): {lhs2} <= {mid2} <= {2 * s * A.R} (Positionen mit t>1+r: {npos}) "
                 f"Sum ur={sur} harm={float(harm):.2f}")


# ---------------------------------------------------------------- Mengen
def greedy_cover(q, rng, start=(), remove=0):
    n = q + 2
    pw = [q ** k for k in range(n)]
    S = set(start)
    if remove:
        for x in rng.sample(sorted(S), remove):
            S.discard(x)

    def faces(x):
        return [(i, j, x - ((x // pw[i]) % q) * pw[i] - ((x // pw[j]) % q) * pw[j])
                for i, j in combinations(range(n), 2)]
    hit = Counter()
    for x in S:
        for f in faces(x):
            hit[f] += 1
    allf = [(i, j, b) for i, j in combinations(range(n), 2)
            for b in range(q ** n) if (b // pw[i]) % q == 0 and (b // pw[j]) % q == 0]
    rng.shuffle(allf)
    for f in allf:
        if hit[f] == 0:
            i, j, b = f
            x = b + rng.randrange(q) * pw[i] + rng.randrange(q) * pw[j]
            S.add(x)
            for g in faces(x):
                hit[g] += 1
    order = sorted(S)
    rng.shuffle(order)
    for x in order:
        if all(hit[f] >= 2 for f in faces(x)):
            S.discard(x)
            for f in faces(x):
                hit[f] -= 1
    return S


def linear(q, cols, W):
    n = len(cols)
    pw = [q ** k for k in range(n)]
    return {sum(v * pw[k] for k, v in enumerate(x)) for x in product(range(q), repeat=n)
            if tuple(sum(cols[k][r_] * x[k] for k in range(n)) % q for r_ in range(3)) in W}


def dense_block(q, rng, shift_l=2):
    """Startmenge: im Viererwuerfel (0,1 innen, 2,3 aussen, Rest 0) in jeder der
    q^2 parallelen 01-Flaechen eine Teilpermutation mit q-1 Punkten, danach
    gierig zu einer Ueberdeckung ergaenzt. Erzeugt Bloecke mit V4 > q^2(q-1)."""
    start = []
    for c2 in range(q):
        for c3 in range(q):
            for a in range(q - 1):
                b = (a + c2 + shift_l * c3) % q
                start.append(a + b * q + c2 * q * q + c3 * q ** 3)
    return greedy_cover(q, rng, start=start)


def main():
    rng = random.Random(SEED)
    path = Path(__file__).resolve().parents[1] / "nachopt464/out/CA_328_4_6_4_start_c0.txt"
    pts = [tuple(map(int, r_.split())) for r_ in path.read_text().splitlines()]
    S328 = {sum(v * 4 ** k for k, v in enumerate(x)) for x in pts}
    sets = [Arr(4, S328, "q4-CA328")]
    if NEG:
        A = sets[0]
        check232(A, rng, neg_drop_singleton=True)
        # Zeilen streichen: keine Ueberdeckung mehr, R != Jd; (1) mit Jd
        Sdel = set(rng.sample(sorted(S328), 90))
        Ad = Arr(4, S328 - Sdel, "q4-CA328-minus90", need_cover=False)
        Ad.R = Ad.J * Ad.d  # Schranke (1) wie formuliert mit Jd
        check232(Ad, rng)
        Ab5 = Arr(5, dense_block(5, rng), "q5-dichter-block")
        check229(Ab5, 2, 2, 99, mode="no3")
        check229(A, 3, 3, 99, mode="no1")
    else:
        for r_ in range(2):
            sets.append(Arr(4, greedy_cover(4, rng, start=sorted(S328), remove=20), f"q4-CA328-stoer{r_}"))
        sets.append(Arr(4, greedy_cover(4, rng), "q4-greedy"))
        q = 3
        allc3 = [(a, b, 1) for a in range(q) for b in range(q)]
        cols3 = rng.sample(allc3, 5)
        axes3 = {(a, 0, 0) for a in range(q)} | {(0, b, 0) for b in range(q)}
        S3 = linear(3, cols3, axes3)
        sets.append(Arr(3, S3, "q3-lin-achsen"))
        sets.append(Arr(3, S3 | {sum(((x // 3 ** k) % 3 + 1) % 3 * 3 ** k for k in range(5)) for x in S3},
                        "q3-lin+eins"))
        q = 5
        allc = [(a, b, 1) for a in range(q) for b in range(q)]
        axes = {(a, 0, 0) for a in range(q)} | {(0, b, 0) for b in range(q)}
        cols = rng.sample(allc, 7)
        S5 = linear(5, cols, axes | {(a, a, 0) for a in range(q - 1)})
        sets.append(Arr(5, S5, "q5-lin-diag"))
        cols = rng.sample(allc, 6) + [(1, 2, 0)]
        sets.append(Arr(5, linear(5, cols, axes | {(a, (2 * a + 1) % q, 0) for a in range(q)}), "q5-lin-M"))
        sets.append(Arr(5, greedy_cover(5, rng, start=sorted(S5), remove=40), "q5-lin-diag-stoer"))
        sets.append(Arr(4, dense_block(4, rng), "q4-dichter-block"))
        sets.append(Arr(5, dense_block(5, rng), "q5-dichter-block"))
        for A in sets:
            check232(A, rng)
        params = {3: [(1, 2, 99), (1, 3, 2)], 4: [(1, 3, 99), (2, 3, 99), (2, 2, 2), (3, 4, 3)],
                  5: [(1, 2, 99), (2, 3, 99), (2, 4, 3), (3, 4, 99)]}
        for A in sets:
            for h, s, Z in params[A.q]:
                check229(A, h, s, Z)
    for line in STATS:
        print(line)
    if FAILS:
        for tag, cnt in sorted(FAILS.items()):
            print(f"FEHLER {tag}: {cnt}x, z.B. {EXAMPLE[tag]}")
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
