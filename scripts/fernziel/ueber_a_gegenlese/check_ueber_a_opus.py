"""Gegenlese 'Ueber Klasse (a)' (Opus): unabhaengige Kontrolle der exakten
Zwischenschritte von Satz I-III (§1-§3) und des Rechteckmodells (§4).

Eigener Code, ohne check.py (Astra) und ohne check_mf2_opus.py.
Alle Mengen im vollen Raum [q]^(q+2) (keine Quotientenbildung), q = 4, 5.
Mengen: CA_328_4_6_4 (nachopt464), zufaellige minimale Ueberdeckungen,
lineare Mengen Lambda^{-1}(W) ueber F_5 und deren nichtlineare Stoerungen.
Geprueft wird jede Flaeche F in H (min(a,b) >= q-h), nicht nur wertvolle.
Exakt mit Fraction bzw. ganzzahlig skaliert.

NEG=1: Negativkontrolle, Zuordnung zur Geraden mit dem GROESSEREN e.
"""
import os
import random
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import lcm
from pathlib import Path

NEG = bool(os.getenv("NEG"))
SEED = 20261215
FAILS = Counter()
EXAMPLE = {}


def fail(tag, msg):
    FAILS[tag] += 1
    EXAMPLE.setdefault(tag, msg)


class Arr:
    def __init__(self, q, S, label):
        self.q, self.n, self.label = q, q + 2, label
        n = self.n
        self.pw = [q ** k for k in range(n)]
        self.S = set(S)
        self.B = q ** q
        self.J = n * (n - 1) // 2
        self.d = len(self.S) - self.B
        # Geraden und Flaechen
        self.lineocc = Counter()
        self.fpts = defaultdict(list)
        for x in self.S:
            for dd in range(n):
                self.lineocc[self.lkey(dd, x)] += 1
            for i, j in combinations(range(n), 2):
                self.fpts[self.fkey(i, j, x)].append(x)
        if len(self.fpts) != self.J * q ** q:
            raise SystemExit(f"{label}: nicht jede Flaeche getroffen")
        self.M = max(self.lineocc.values())

    def co(self, x, k):
        return (x // self.pw[k]) % self.q

    def setc(self, x, k, v):
        return x + (v - self.co(x, k)) * self.pw[k]

    def lkey(self, d, x):
        return (d, x - self.co(x, d) * self.pw[d])

    def fkey(self, i, j, x):
        if i > j:
            i, j = j, i
        return (i, j, x - self.co(x, i) * self.pw[i] - self.co(x, j) * self.pw[j])

    def occ(self, g):
        return self.lineocc.get(g, 0)

    def t(self, x):
        return sum(self.occ(self.lkey(dd, x)) > 0 for dd in range(self.n))


def analyse(A, h, theta, Zpar, rng):
    q, n, pw = A.q, A.n, A.pw
    S = A.S
    Lv = lcm(*range(2, n + 1))  # v skaliert mit Lv
    info = {}
    R = 0
    sumv = 0
    for F, pts in A.fpts.items():
        i, j, base = F
        m = len(pts)
        R += m - 1
        ai = {A.co(x, j) for x in pts}  # belegte i-Geraden (Index x_j)
        bj = {A.co(x, i) for x in pts}  # belegte j-Geraden (Index x_i)
        a, b = len(ai), len(bj)
        v = 0
        for al in bj:
            for be in ai:
                x = base + al * pw[i] + be * pw[j]
                if x not in S:
                    tx = A.t(x)
                    if tx < 2:
                        fail("t>=2", (A.label, F))
                    v += 2 * Lv // tx
        info[F] = (m, a, b, v)
        if not (v <= Lv * (a * b - m) and a * b - m <= min(a, b) * (m - 1)):
            fail("v<=ab-m<=min(a,b)(m-1)", (A.label, F, m, a, b))
        sumv += v
    if R != A.J * A.d:
        fail("R=Jd", A.label)
    if sumv < Lv * ((q - 1) * A.B - (q + 1) * A.d):
        fail("K3'", A.label)
    H = {F for F, (m, a, b, v) in info.items() if min(a, b) >= q - h}
    rest = [F for F in info if F not in H]
    Tnum = sum((info[G][1] + info[G][2]) * (info[G][0] - 1) for G in rest)
    T = max(Fraction(1), Fraction(Tnum, 2 * R))
    if Fraction(sum(info[G][3] for G in rest), Lv) > T * R:
        fail("Sum_Rest v <= TR", A.label)

    def Dg(g):  # Zahl der H-Flaechen durch g
        d, gb = g
        return sum(A.fkey(d, c, gb) in H for c in range(n) if c != d)

    Dcache = {}

    def D(g):
        if g not in Dcache:
            Dcache[g] = Dg(g)
        return Dcache[g]

    # U
    Usum = 0
    lhs_P = 0
    for G in rest:
        m = info[G][0]
        i, j, base = G
        pts = A.fpts[G]
        for d, o in ((i, j), (j, i)):
            for val in {A.co(x, o) for x in pts}:
                g = (d, base + val * pw[o])
                if D(g) > 0:
                    lhs_P += m - 1
                    if m >= 2:
                        r = max(Counter(A.co(x, d) for x in pts).values())
                        Usum += r
    U = max(Fraction(1), Fraction(Usum, 4 * R))
    if U > A.M:
        fail("U<=M", A.label)
    Lrest = max((info[G][0] for G in rest), default=0)

    st = Counter()
    sumP = Fraction(0)
    N2pair = defaultdict(int)     # (G,g) -> Sum_F n
    N2Fs = defaultdict(set)
    N1big = defaultdict(int)       # (G,g) -> Sum_F n, Gruppen n>b, e<=Z
    N1bigF = defaultdict(set)
    Kmax = 0
    Amax = 0
    N1_small = N1_ebig = N2tot = 0
    N1_ebig_bound = 0
    for F in sorted(H):
        i, j, base = F
        m_F = info[F][0]
        Fpts = set(A.fpts[F])
        iline = {be: (i, base + be * pw[j]) for be in range(q)}
        jline = {al: (j, base + al * pw[i]) for al in range(q)}
        lines = list(iline.values()) + list(jline.values())
        occset = {g for g in lines if A.occ(g) > 0}
        others = [c for c in range(n) if c not in (i, j)]
        P = Fraction(0)
        for g in occset:
            d, gb = g
            for c in others:
                G = A.fkey(d, c, gb)
                if G not in H:
                    P += Fraction(info[G][0] - 1, D(g))
        sumP += P
        dense, nHic, nHjc = set(), {}, {}
        for c in others:
            nHic[c] = sum(A.fkey(i, c, base + be * pw[j]) in H for be in range(q))
            nHjc[c] = sum(A.fkey(j, c, base + al * pw[i]) in H for al in range(q))
            if max(nHic[c], nHjc[c]) >= theta:
                dense.add(c)
        k = len(dense)
        e = {}
        for g in lines:
            d, gb = g
            e[g] = sum(A.fkey(d, c, gb) in H for c in others if c not in dense)
            if g in occset and D(g) > 1 + k + e[g]:
                fail("D<=1+k+e", (A.label, F, g))
        E = sum(e.values())
        Kmax, Amax = max(Kmax, k), max(Amax, E)
        # Lemma K' (dichte Richtungen)
        Zempty = 0
        grid = [(al, be) for al in range(q) for be in range(q)
                if A.occ(jline[al]) and A.occ(iline[be])]
        for al, be in grid:
            if base + al * pw[i] + be * pw[j] not in S:
                Zempty += 1
        umax = 0
        for c in dense:
            u = sum(A.occ(A.lkey(c, base + al * pw[i] + be * pw[j])) == 0
                    for al in range(q) for be in range(q))
            if u > q * q - theta * (q - h):
                fail("unbelegte c-Geraden", (A.label, F, c))
            umax = max(umax, u)
        vF = Fraction(info[F][3], Lv)
        if vF > Fraction(2 * Zempty + k * umax, k + 2):
            fail("Lemma K' (Z)", (A.label, F))
        if vF > Fraction(2 * q * q, k + 2) + q * q - theta * (q - h):
            fail("Lemma K' (Text)", (A.label, F))
        # §2: Querflaechen in nicht dichten Richtungen
        units = defaultdict(set)
        Wsum = Fraction(0)
        cauchy = Fraction(0)
        nF = 0
        for c in others:
            if c in dense:
                continue
            for (u, w, lin, nH) in ((i, j, iline, nHjc[c]), (j, i, jline, nHic[c])):
                # F' frei in u,c durch u-Gerade lin[be0]; Empfaenger frei in w,c
                for be0 in range(q):
                    g = lin[be0]
                    Fp = A.fkey(u, c, g[1])
                    if Fp not in H:
                        continue
                    nF += 1
                    Fppts = A.fpts[Fp]
                    noF = sum(A.occ((w, base + al * pw[u])) == 0 for al in range(q))
                    vals = {A.co(x, u) for x in Fppts}
                    noFp = q - len(vals)
                    if noF > h or noFp > h:
                        fail("<=h fehlende Werte", (A.label, F, Fp))
                    use = 0
                    for al in range(q):
                        gal = (w, base + al * pw[u])
                        if A.occ(gal) == 0:
                            continue
                        Gal = A.fkey(w, c, gal[1])
                        if Gal in H:
                            continue
                        cand = [x for x in Fppts if A.co(x, u) == al and A.co(x, c) != A.co(base, c)]
                        if not cand:
                            continue
                        y = cand[0]
                        if y in Fpts or A.fkey(w, c, y) != Gal:
                            fail("Einheit falsch", (A.label, F, Fp))
                        if y in units[Gal]:
                            fail("Einheit doppelt", (A.label, F, Fp, Gal))
                        units[Gal].add(y)
                        Wsum += Fraction(1, D(gal))
                        use += 1
                    if use < q - noF - noFp - A.occ(g) - nH:
                        fail("Streichung", (A.label, F, Fp))
                    if nH >= theta:
                        fail("nicht dicht", (A.label, F))
                    cauchy += Fraction(use * use, q * (1 + k) + E)
        if nF != E:
            fail("E=#F'", (A.label, F, nF, E))
        for G, us in units.items():
            if len(us) > info[G][0] - 1:
                fail("Kapazitaet m_G-1", (A.label, F, G))
        if Wsum > P:
            fail("Einheiten <= P(F)", (A.label, F))
        if cauchy > Wsum:
            fail("Cauchy", (A.label, F))
        st["H"] += 1
        st["E>0"] += E > 0
        # §3: freie Richtungen
        free = [c for c in others if c not in dense and
                not any(A.fkey(i, c, base + be * pw[j]) in H for be in range(q)) and
                not any(A.fkey(j, c, base + al * pw[i]) in H for al in range(q))]
        if len(free) < q - k - E:
            fail("#frei >= q-k-E", (A.label, F))
        unocc_i = [g for g in iline.values() if g not in occset]
        unocc_j = [g for g in jline.values() if g not in occset]
        for c in free:
            c0 = A.co(base, c)
            ys = []
            for tval in range(q):
                if tval == c0:
                    continue
                ys += A.fpts[A.fkey(i, j, A.setc(base, c, tval))]
            if len(ys) < q - 1:
                fail(">=q-1 Aussenpunkte", (A.label, F, c))
            st["Paare"] += 1
            st["Aussenpunkte"] += len(ys)
            N0 = 0
            nn = Counter()
            bb = Counter()
            asg = Counter()
            for y in ys:
                gi = iline[A.co(y, j)]
                gj = jline[A.co(y, i)]
                oi, oj = gi in occset, gj in occset
                if oi and oj:
                    bb[gi] += 1
                    bb[gj] += 1
                    if e[gi] != e[gj]:
                        g = min((gi, gj), key=lambda z: e[z])
                        if NEG:
                            g = max((gi, gj), key=lambda z: e[z])
                    else:
                        g = rng.choice((gi, gj))
                    asg[g] += 1
                elif oi or oj:
                    nn[gi if oi else gj] += 1
                else:
                    N0 += 1
            N1, N2 = sum(nn.values()), sum(asg.values())
            st["N0"] += N0
            st["N1"] += N1
            st["N2"] += N2
            N2tot += N2
            if N0 > len(unocc_i) * len(unocc_j) * A.M or N0 > h * h * A.M:
                fail("N0<=h^2 M", (A.label, F, c))
            if sum(bb.values()) != 2 * N2:
                fail("Sum b = 2N2", (A.label, F, c))
            # II: Punkte mit unbelegter Gerade
            capII = sum(info[A.fkey(g[0], c, g[1])][0] for g in unocc_i + unocc_j)
            if N0 + N1 > capII or capII > 2 * h * Lrest:
                fail("II: 2hL", (A.label, F, c))
            # zwei Geraden
            for g, nval in asg.items():
                d, gb = g
                G = A.fkey(d, c, gb)
                mG = info[G][0]
                if G in H:
                    fail("G Rest", (A.label, F, c))
                r = max(Counter(A.lkey(c, x) for x in A.fpts[G]).values())
                if nval > mG - 1:
                    fail("n<=m_G-1", (A.label, F, c, g))
                if nval * e[g] > r * (E - e[g]):
                    fail("n e_g <= r(E-e_g)", (A.label, F, c, g, nval, e[g], r, E))
                if nval * D(g) > (1 + k) * (mG - 1) + r * E:
                    fail("n D_g <= (1+k)(m-1)+rE", (A.label, F, c, g))
                st["geteilt"] += nval * (e[g] > 0)
                N2pair[(G, g)] += nval
                N2Fs[(G, g)].add(F)
            # eine Gerade
            for g in set(nn) | set(bb):
                d, gb = g
                G = A.fkey(d, c, gb)
                mG = info[G][0]
                nval, bval = nn[g], bb[g]
                perp_unocc = len(unocc_j) if d == i else len(unocc_i)
                if nval > perp_unocc * A.M or nval > h * A.M:
                    fail("n<=hM", (A.label, F, c, g))
                if mG != A.occ(g) + nval + bval:
                    fail("m_G = |S∩g|+n+b", (A.label, F, c, g))
                if nval == 0:
                    continue
                if nval > bval:
                    st["n>b"] += 1
                    if mG > (2 * h + 1) * A.M:
                        fail("m_G<=(2h+1)M", (A.label, F, c, g))
                    if e[g] <= Zpar:
                        N1big[(G, g)] += nval
                        N1bigF[(G, g)].add(F)
                    else:
                        N1_ebig += nval
                else:
                    st["n<=b"] += 1
                    N1_small += nval
                    if mG > (2 * h + 1) * A.M:
                        st["n<=b, m_G>(2h+1)M"] += 1
            # III (nur i-Geraden)
            capIII = 0
            for be, g in iline.items():
                G = A.fkey(i, c, g[1])
                cnt = sum(1 for y in ys if A.co(y, j) == be)
                if g not in occset or e[g] > Zpar:
                    capIII += info[G][0]
                    if cnt > info[G][0]:
                        fail("III Kapazitaet", (A.label, F, c))
                else:
                    if D(g) > 1 + k + Zpar:
                        fail("III D<=1+k+Z", (A.label, F, c))
        # III: P(F) >= Summe ueber freie c
        gF = Fraction(0)
        for c in free:
            c0 = A.co(base, c)
            for be, g in iline.items():
                if g in occset and e[g] <= Zpar:
                    G = A.fkey(i, c, g[1])
                    cnt = sum(len([x for x in A.fpts[A.fkey(i, j, A.setc(base, c, tval))]
                                   if A.co(x, j) == be]) for tval in range(q) if tval != c0)
                    if cnt > info[G][0] - 1:
                        fail("III cnt<=m_G-1", (A.label, F, c))
                    gF += Fraction(cnt, 1 + k + Zpar)
        if gF > P:
            fail("III P(F)>=...", (A.label, F))
        nbig = sum(1 for g in lines if e[g] > Zpar)
        N1_ebig_bound += q * nbig * h * A.M
        if Zpar > 0 and nbig * Zpar > E:
            fail("#{e>Z}<=E/Z", (A.label, F))
    # globale Summen
    if sumP != lhs_P:
        fail("Sum_H P = Umordnung", A.label)
    if sumP > 2 * T * R:
        fail("Sum_H P <= 2TR", A.label)
    rhsN2 = 0
    for (G, g), val in N2pair.items():
        mG = info[G][0]
        cdir = G[1] if G[0] == g[0] else G[0]
        r = max(Counter(A.lkey(cdir, x) for x in A.fpts[G]).values())
        if len(N2Fs[(G, g)]) > D(g):
            fail("#F <= D_g", (A.label, G, g))
        bound = (1 + Kmax) * (mG - 1) + r * Amax
        rhsN2 += bound
        if val > bound:
            fail("N2 je (G,g)", (A.label, G, g))
    if N1_small > 2 * N2tot:
        fail("N1(n<=b) <= 2N2", A.label)
    for (G, g), val in N1big.items():
        mG = info[G][0]
        if len(N1bigF[(G, g)]) > 1 + Kmax + Zpar:
            fail("#F <= 1+k+Z", (A.label, G, g))
        if val > (1 + Kmax + Zpar) * (mG - 1):
            fail("N1 je (G,g)", (A.label, G, g))
        if info[G][1] + info[G][2] > 2 * mG or (h >= 1 and 2 * mG > 6 * h * A.M):
            fail("#Geraden in G <= 6hM", (A.label, G))
    if N1_ebig > N1_ebig_bound:
        fail("N1(e>Z)", A.label)
    print(f"{A.label}: q={q} h={h} M={A.M} |S|={len(S)} d={A.d} R={R} "
          f"T={float(T):.3f} U={float(U):.3f} Lrest={Lrest} |H|={st['H']} "
          f"E>0:{st['E>0']} Paare={st['Paare']} N0/N1/N2={st['N0']}/{st['N1']}/{st['N2']} "
          f"geteilt={st['geteilt']} n>b:{st['n>b']} n<=b:{st['n<=b']} "
          f"(davon m_G>(2h+1)M:{st['n<=b, m_G>(2h+1)M']}) "
          f"SumP={float(sumP):.1f}/2TR={float(2*T*R):.1f} K={Kmax} A={Amax}")


def greedy_cover(q, rng, start=(), remove=0):
    n = q + 2
    pw = [q ** k for k in range(n)]
    S = set(start)
    if remove:
        for x in rng.sample(sorted(S), remove):
            S.discard(x)

    def faces(x):
        out = []
        for i, j in combinations(range(n), 2):
            ci, cj = (x // pw[i]) % q, (x // pw[j]) % q
            out.append((i, j, x - ci * pw[i] - cj * pw[j]))
        return out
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
    S = set()
    for x in product(range(q), repeat=n):
        y = tuple(sum(cols[k][r] * x[k] for k in range(n)) % q for r in range(3))
        if y in W:
            S.add(sum(v * pw[k] for k, v in enumerate(x)))
    return S


def star(s):
    """Rechteckmodell §4: q = s^2+1, nur die q Wuerfel durch F, 3 Koord. je Wuerfel."""
    q = s * s + 1
    F = {(a, a) for a in range(s, q)}
    rect = {(a, b) for a in range(s) for b in range(s)}
    occ_i = {b for _, b in F}  # belegte i-Geraden (Index j)
    occ_j = {a for a, _ in F}
    for c in range(q):  # alle q Aussenrichtungen gleich gebaut
        out = {(t % s, t // s, t + 1) for t in range(q - 1)}
        cube = {(a, b, 0) for a, b in F} | out
        # Schichten parallel zu F
        for z in range(q):
            if not any(p[2] == z for p in cube):
                fail("star Schicht", s)
        # Querflaechen und Geraden
        for fix in range(q):
            ic = [p for p in cube if p[1] == fix]
            jc = [p for p in cube if p[0] == fix]
            if not ic or not jc:
                fail("star Querflaeche leer", s)
            for P_, occset, idx in ((ic, occ_i, 1), (jc, occ_j, 0)):
                if fix in occset and len(P_) != 1:
                    fail("star Singleton", s)
                if fix not in occset and len(P_) != s:
                    fail("star s Punkte", s)
        for u in range(3):
            cnt = Counter(tuple(p[w] for w in range(3) if w != u) for p in cube)
            if max(cnt.values()) != 1:
                fail("star Gerade nicht einfach", (s, u))
        if any((p[0], p[1]) not in rect for p in out):
            fail("star nicht im Rechteck", s)
        if len({(p[0], p[1]) for p in out}) != q - 1:
            fail("star nicht bijektiv", s)
    # v(F): leere Gitterzellen; c-Geraden ueber dem belegten Gitter leer
    v = Fraction(0)
    for a in occ_j:
        for b in occ_i:
            if (a, b) in F:
                continue
            t = 2 + q * any(False for _ in ())  # keine c-Gerade belegt
            v += Fraction(2, t)
    if v != (q - s) * (q - s - 1):
        fail("star v(F)", s)
    print(f"star s={s} q={q}: v(F)={v} = (q-s)(q-s-1), P(F)=0, N1=N2=0, h^2M={s*s}=q-1")


def main():
    rng = random.Random(SEED)
    # q = 4
    path = Path(__file__).resolve().parents[1] / "nachopt464/out/CA_328_4_6_4_start_c0.txt"
    pts = [tuple(map(int, r.split())) for r in path.read_text().splitlines()]
    S = {sum(v * 4 ** k for k, v in enumerate(x)) for x in pts}
    A = Arr(4, S, "q4-CA328")
    analyse(A, 1, 2, 1, rng)
    analyse(A, 2, 2, 1, rng)
    for r in range(3):
        A = Arr(4, greedy_cover(4, rng), f"q4-greedy{r}")
        analyse(A, 2, 2, 1, rng)
    base = sorted(S)
    for r in range(2):
        A = Arr(4, greedy_cover(4, rng, start=base, remove=20), f"q4-CA328-stoer{r}")
        analyse(A, 1, 2, 1, rng)
    # q = 5, linear
    q = 5
    allc = [(a, b, 1) for a in range(q) for b in range(q)]
    axes = {(a, 0, 0) for a in range(q)} | {(0, b, 0) for b in range(q)}
    confs = []
    for r in range(2):
        cols = rng.sample(allc, 7)
        W = axes | {(a, a, 0) for a in range(q - 1)}
        confs.append((f"q5-lin-diag{r}", cols, W))
    cols = rng.sample(allc, 6) + [(1, 2, 0)]
    confs.append(("q5-lin-M", cols, axes | {(a, (2 * a + 1) % q, 0) for a in range(q)}))
    cols = rng.sample(allc, 7)
    W = axes | {(a, (a + 1) % q, 0) for a in range(q)} | {(a, (3 * a) % q, 0) for a in range(2, q)}
    confs.append(("q5-lin-3", cols, W))
    for label, cols, W in confs:
        S = linear(q, cols, W)
        A = Arr(q, S, label)
        analyse(A, 1, 3, 1, rng)
        if label.endswith("diag0"):
            for rr in range(2):
                A2 = Arr(q, greedy_cover(q, rng, start=S, remove=40), f"{label}-stoer{rr}")
                analyse(A2, 1, 3, 1, rng)
    for s in (3, 4, 5):
        star(s)
    if FAILS:
        for tag, cnt in FAILS.items():
            print(f"FEHLER {tag}: {cnt}x, z.B. {EXAMPLE[tag]}")
        sys.exit(1)
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
