"""Lemma Z, Ankerkopplung (Opus): exakte Kontrollen, nur Standardbibliothek.

Teile
  A  Gesamtarrays S in [q]^(q+2): Gültigkeit, Ankersummen (Satz A),
     Kohärenz (Satz K), Würfelhierarchie r = 2, 3, 4 (Satz H),
     Dreierwürfel-Ungleichungen (Satz W3) in jedem Teilwürfel.
  B  Fermat-Schichten (Nr. 440) in [q]^q: dieselben Größen.
  C  Dreierwürfel = partielle lateinische Quadrate: q = 3 vollständig,
     Beispiele und deterministische lokale Suche für kappa_3, kappa_4.
Alle Zufallsentscheidungen über einen festen LCG; Ausgabe ohne Zeiten.
"""
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb

ROOT = __file__.rsplit("/scripts/", 1)[0]


# ---------------------------------------------------------------- Hilfen
class LCG:
    M = (1 << 64) - 1

    def __init__(self, seed):
        self.s = seed & self.M

    def below(self, n):
        self.s = (6364136223846793005 * self.s + 1442695040888963407) & self.M
        return (self.s >> 33) % n

    def shuffle(self, a):
        for i in range(len(a) - 1, 0, -1):
            j = self.below(i + 1)
            a[i], a[j] = a[j], a[i]


POP = [bin(m).count("1") for m in range(1 << 10)]


def drop(x, a):
    return x[:a] + x[a + 1:]


def drop2(x, i, j):
    return x[:i] + x[i + 1:j] + x[j + 1:]


def fr(x, digits=4):
    return f"{float(x):.{digits}f}"


# ------------------------------------------------- Grundgrößen einer Menge
class Conf:
    """Wortmenge W in [q]^n mit Linien- und Flächenzählern."""

    def __init__(self, W, q, n):
        self.W = list(W)
        self.Ws = set(self.W)
        self.q, self.n = q, n
        assert len(self.Ws) == len(self.W)
        self.lines = [set() for _ in range(n)]
        for a in range(n):
            for x in self.W:
                k = drop(x, a)
                assert k not in self.lines[a], "Mindestabstand < 2"
                self.lines[a].add(k)
        self.faces = {}
        for i, j in combinations(range(n), 2):
            c = Counter(drop2(x, i, j) for x in self.W)
            assert len(c) == q ** (n - 2), "Fläche leer"
            self.faces[i, j] = c
        self.base = q ** (n - 2)
        self.eps = len(self.W) - self.base

    def e(self, x, i, j):
        if i > j:
            i, j = j, i
        return self.faces[i, j][drop2(x, i, j)] - 1

    def masks(self):
        """Für jeden Punkt y: Richtungsmaske der Treffer (y nicht in W)."""
        q, n = self.q, self.n
        out = {}
        for y in product(range(q), repeat=n):
            if y in self.Ws:
                continue
            m = 0
            for a in range(n):
                if drop(y, a) in self.lines[a]:
                    m |= 1 << a
            if m:
                out[y] = m
        return out

    def D(self, masks):
        return sum(POP[m] - 1 for m in masks.values() if POP[m] >= 2)


def faces_through(c, x):
    """M_i(x) als Bitmaske und Überschüsse e_ij(x) als Tabelle."""
    n = c.n
    e = [[0] * n for _ in range(n)]
    for i, j in combinations(range(n), 2):
        e[i][j] = e[j][i] = c.e(x, i, j)
    M = [sum(1 << j for j in range(n) if j != i and e[i][j] >= 1)
         for i in range(n)]
    return e, M


def L_and_N(c, athr, bthr):
    """L = sum min(q-1, w_i(x)); N = #(x,i,j): e_ij(x) >= athr, n_i(x) <= bthr."""
    q, n = c.q, c.n
    L = N = 0
    for x in c.W:
        e, M = faces_through(c, x)
        for i in range(n):
            w = sum(e[i][j] for j in range(n) if j != i)
            L += min(q - 1, w)
            if POP[M[i]] <= bthr:
                N += sum(1 for j in range(n) if j != i and e[i][j] >= athr)
    return L, N


# ----------------------------------------------------------- Satz A
def g_anchor(h, n):
    """Summe über Ankerpaare von (h - |Dir ∩ {alpha,beta}| - 1)_+."""
    s = 0
    for k, cnt in ((0, comb(n - h, 2)), (1, h * (n - h)), (2, comb(h, 2))):
        s += cnt * max(0, h - k - 1)
    return s


def layer(c, al, be, a, b):
    q, n = c.q, c.n
    T = [drop2(x, al, be) for x in c.W if x[al] == a and x[be] == b]
    return Conf(T, q, n - 2)


def satz_A(c, athr, bthr, masks):
    """Exakte Ankersummen für N und D, Schicht gegen Gesamtarray."""
    q, n = c.q, c.n
    # Gesamtarray-Seite
    rhs_N = NS_b = NS_b2 = 0
    for x in c.W:
        e, M = faces_through(c, x)
        for i in range(n):
            for j in range(n):
                if j == i or e[i][j] < athr:
                    continue
                ni = POP[M[i]]
                NS_b += ni <= bthr
                NS_b2 += ni <= bthr + 2
                rest = [k for k in range(n) if k not in (i, j)]
                for al, be in combinations(rest, 2):
                    m = M[i] & ~((1 << al) | (1 << be))
                    rhs_N += POP[m] <= bthr
    rhs_D = sum(g_anchor(POP[m], n) for m in masks.values())
    # Schichtseite, direkt
    lhs_N = lhs_D = 0
    cT = Counter()
    for al, be in combinations(range(n), 2):
        for a, b in product(range(q), repeat=2):
            t = layer(c, al, be, a, b)
            lhs_D += t.D(t.masks())
            lhs_N += L_and_N(t, athr, bthr)[1]
            cT[t.eps] += 1
    J = comb(q, 2)
    assert lhs_N == rhs_N and lhs_D == rhs_D
    assert J * NS_b <= lhs_N <= J * NS_b2
    return lhs_N, NS_b, NS_b2, lhs_D, cT


# ------------------------------------------------------ Sätze K, H, W3
def cube_data(c, masks, r):
    """Je Teilwürfel vom Typ A (|A| = r): Wortzahl und D_K."""
    q, n = c.q, c.n
    res = []
    for A in combinations(range(n), r):
        Am = sum(1 << a for a in A)
        rest = [k for k in range(n) if k not in A]
        words = Counter(tuple(x[k] for k in rest) for x in c.W)
        DK = Counter()
        P = Counter()
        T3 = Counter()
        for y, m in masks.items():
            h = POP[m & Am]
            if h >= 2:
                key = tuple(y[k] for k in rest)
                DK[key] += h - 1
                P[key] += comb(h, 2)
                T3[key] += h == 3
        res.append((A, words, DK, P, T3))
    return res


def satz_K(c, r):
    """Kohärenz: in jedem r-Würfel ist der Flächenüberschuss je Orientierung
    gleich |W cap K| - q^(r-2); Summe über alle Würfel eines Typs = eps."""
    q, n = c.q, c.n
    count = 0
    for A in combinations(range(n), r):
        rest = [k for k in range(n) if k not in A]
        words = Counter(tuple(x[k] for k in rest) for x in c.W)
        assert sum(words.values()) - q ** (n - r) * q ** (r - 2) == c.eps
        per = defaultdict(Counter)
        for i, j in combinations(A, 2):
            for f, cnt in c.faces[i, j].items():
                # f: Koordinaten ohne i, j; Würfelschlüssel daraus
                full = list(f)
                full.insert(i, None)
                full.insert(j, None)
                per[i, j][tuple(full[k] for k in rest)] += cnt - 1
        for key in set(words) | {k for p in per.values() for k in p}:
            target = words[key] - q ** (r - 2)
            for p in per.values():
                assert p[key] == target
            count += 1
    return count


def hierarchy(c, masks, rs=(2, 3, 4)):
    """Satz H: D <= sum_K D_K / C(n-2, r-2), dazu max D_K / (q eps_K)."""
    q, n = c.q, c.n
    D = c.D(masks)
    out = []
    for r in rs:
        tot = 0
        best = Fraction(0)
        eps_sum = 0
        w3 = 0
        for A, words, DK, P, T3 in cube_data(c, masks, r):
            tot += sum(DK.values())
            for key, cnt in words.items():
                eK = cnt - q ** (r - 2)
                eps_sum += eK
                d = DK[key]
                if eK > 0:
                    best = max(best, Fraction(d, q * eK))
                else:
                    assert d == 0
                if r == 3:
                    w3 += check_W3(q, eK, cnt, d, P[key], T3[key])
        assert eps_sum == comb(n, r) * c.eps
        bound = Fraction(tot, comb(n - 2, r - 2))
        assert D <= bound
        out.append((r, bound, best, w3))
    return D, out


def check_W3(q, eps, N, D, P, T3):
    """Ungleichungen aus dem Beweis von Satz W3 in einem Dreierwürfel."""
    assert D == P - T3
    assert 3 * D <= P + 3 * (q - 1) * N           # Zellenschranke
    assert P <= 3 * q * eps
    if eps <= q:
        assert P <= eps * min(3 * (eps + 1), q + eps + 3)
        assert D <= (2 * q + 3) * eps
    return 1


# ---------------------------------------------------------- Teil A
def parity_hull(q, n):
    return [x for x in product(range(q), repeat=n) if sum(x) % q == 0]


def reduce_blocking(W, q, n, order):
    """Entferne der Reihe nach jedes entbehrliche Wort (alle Flächen >= 2)."""
    cnt = {}
    for i, j in combinations(range(n), 2):
        cnt[i, j] = Counter(drop2(x, i, j) for x in W)
    keep = set(W)
    for x in order:
        if all(cnt[i, j][drop2(x, i, j)] >= 2
               for i, j in combinations(range(n), 2)):
            keep.discard(x)
            for i, j in combinations(range(n), 2):
                cnt[i, j][drop2(x, i, j)] -= 1
    return sorted(keep)


def linear_lift(q, seed):
    """Korang 3: S = {x in F_q^(q+2): Lambda x in W}, Spalten in PG(2,q)."""
    n = q + 2
    cols = [(1, t, t * t % q) for t in range(q)] + [(0, 0, 1), (0, 1, 0)]
    cols = cols[:n]
    pts = list(product(range(q), repeat=3))

    def sub(u, v):
        return tuple((a - b) % q for a, b in zip(u, v))

    def para(u, v):  # u = t v?
        return any(tuple(t * b % q for b in v) == u for t in range(1, q))

    def plane_class(p, i, j):
        # lineare Form, die auf span(v_i, v_j) verschwindet: Kreuzprodukt
        a, b = cols[i], cols[j]
        nrm = ((a[1] * b[2] - a[2] * b[1]) % q, (a[2] * b[0] - a[0] * b[2]) % q,
               (a[0] * b[1] - a[1] * b[0]) % q)
        return sum(u * w for u, w in zip(nrm, p)) % q

    rng = LCG(seed)
    best = None
    pc = [(i, j) for i, j in combinations(range(n), 2)]
    for _ in range(40):
        order = pts[:]
        rng.shuffle(order)
        Wl = []
        for p in order:
            if all(not para(sub(p, w), cols[i]) for w in Wl for i in range(n)):
                Wl.append(p)
            ok = all(len({plane_class(w, i, j) for w in Wl}) == q
                     for i, j in pc)
            if ok:
                break
        if not ok:
            continue
        for p in sorted(Wl):  # entbehrliche Punkte von W streichen
            rest = [w for w in Wl if w != p]
            if all(len({plane_class(w, i, j) for w in rest}) == q
                   for i, j in pc):
                Wl = rest
        if best is None or len(Wl) < len(best):
            best = Wl
    Wset = set(best)
    S = [x for x in product(range(q), repeat=n)
         if tuple(sum(cols[k][r] * x[k] for k in range(n)) % q
                  for r in range(3)) in Wset]
    return S, len(best)


def perturb_add(S, q, n, k, seed, tries=10**6):
    """Füge bis zu k zufällige Wörter mit leeren Geraden hinzu."""
    rng = LCG(seed)
    lines = [set(drop(x, a) for x in S) for a in range(n)]
    out = list(S)
    while k and tries:
        tries -= 1
        y = tuple(rng.below(q) for _ in range(n))
        if any(drop(y, a) in lines[a] for a in range(n)):
            continue
        out.append(y)
        for a in range(n):
            lines[a].add(drop(y, a))
        k -= 1
    return out


def read_array(path):
    with open(path) as f:
        return [tuple(int(v) for v in line.split()) for line in f]


def part_A():
    print("== Teil A: Gesamtarrays S in [q]^(q+2) ==")
    objs = []
    for q in (4, 5):
        n = q + 2
        hull = parity_hull(q, n)
        objs.append((f"q={q} Paritaetshuelle lex. reduziert", q,
                     reduce_blocking(hull, q, n, hull)))
        o = hull[:]
        LCG(1000 + q).shuffle(o)
        objs.append((f"q={q} Paritaetshuelle zufaellig reduziert (gestoert)",
                     q, reduce_blocking(hull, q, n, o)))
    S, w = linear_lift(5, 7)
    objs.append((f"q=5 Korang-3-Lift |W|={w}", 5, S))
    S0 = read_array(ROOT + "/results/phase7/CA_4250_5_7_5.txt")
    objs.append(("q=5 CA(4250;5,7,5) aus results/phase7", 5, S0))
    full = sum(1 for _ in perturb_add(S0, 5, 7, 1, 77, tries=20000)) - len(S0)
    print(f"CA(4250;5,7,5): zulaessige Zusatzwoerter in 20000 Versuchen: {full}")
    objs.append((f"q=5 Korang-3-Lift |W|={w} plus 60 Zusatzwoerter (gestoert)",
                 5, perturb_add(S, 5, 7, 60, 77)))
    for name, q, S in objs:
        n = q + 2
        c = Conf(S, q, n)
        Q = q ** (q - 2)
        B = q ** q
        masks = c.masks()
        D = c.D(masks)
        lowD = (q - 1) * B + c.eps * (q * q + q - 1)
        assert D >= lowD
        athr, bthr = 2, 2  # schwer: e >= 2 (kleines q), n_i <= 2
        L, N = L_and_N(c, athr, bthr)
        assert D <= L
        print(f"-- {name}")
        print(f"   |S|={len(S)} d={c.eps} d/Q={fr(Fraction(c.eps, Q), 3)} "
              f"D(S)={D} >= (q-1)B+d(q^2+q-1)={lowD}  L(S)={L}  "
              f"N^S(e>=2,n_i<=2)={N}  N^S/B={fr(Fraction(N, B), 3)}")
        nK3 = satz_K(c, 3)
        nK4 = satz_K(c, 4)
        print(f"   Satz K: Orientierungsgleichheit in {nK3} Dreier- und "
              f"{nK4} Viererwuerfeln: ok")
        lhs_N, nb, nb2, lhs_D, cT = satz_A(c, athr, bthr, masks)
        print(f"   Satz A: sum_Schichten N = {lhs_N} in "
              f"[C(q,2)*{nb}, C(q,2)*{nb2}]; sum_Schichten D = {lhs_D} "
              f"= sum_y g(h(y)): ok")
        print(f"   Schichtueberschuesse c_T (Haeufigkeit): "
              + " ".join(f"{k}:{v}" for k, v in sorted(cT.items())))
        D, hier = hierarchy(c, masks)
        for r, bound, best, w3 in hier:
            extra = f", W3-Ungleichungen in {w3} Dreierwuerfeln ok" if r == 3 else ""
            print(f"   Satz H r={r}: D={D} <= sum D_K/C(n-2,r-2)="
                  f"{fr(bound, 1)}; max D_K/(q eps_K)={fr(best)}{extra}")
        # Wo die Ebene r = 3 Spiel laesst: D(S) <= H3 := sum D_C / q
        # <= kappa_3 C(n,3) d; asymptotisch kappa_3 = 2 (Satz W3).
        H3 = hier[1][1]
        print(f"   Ausschoepfung: D/H3={fr(Fraction(D) / H3, 3)}, "
              f"H3/(2 C(n,3) d)={fr(H3 / (2 * comb(n, 3) * c.eps), 3)}; "
              f"Grenzwert kappa_3=2 (nur asymptotisch) gaebe d >= "
              f"{fr(Fraction((q - 1) * B, 2 * comb(n, 3) - (q*q + q - 1)), 1)}")


# ---------------------------------------------------------- Teil B
def gf_mul_table(nn):
    if nn == 4:  # GF(4) = F2[w]/(w^2+w+1), 2 = w, 3 = w+1
        def mul(a, b):
            r = 0
            for k in range(2):
                if b >> k & 1:
                    r ^= a << k
            if r & 4:
                r ^= 0b111
            return r
        return (lambda a, b: a ^ b), mul, (lambda a: a)
    return ((lambda a, b: (a + b) % nn), (lambda a, b: a * b % nn),
            (lambda a: (-a) % nn))


def fermat_layer(q):
    """Nr. 440: Alphabet F_n u {*}, Achsen F_n u {inf}, n = q - 1."""
    nn = q - 1
    add, mul, neg = gf_mul_table(nn)
    star = nn

    def v(axis, s):
        if axis < nn:  # Achse t = axis
            return (0, 1) if s == star else (s, mul(axis, s))
        return (1, 0) if s == star else (0, s)

    inv_inf = {v(nn, s): s for s in range(q)}
    T = []
    for x in product(range(q), repeat=q - 1):
        u = (0, 0)
        for ax, s in enumerate(x):
            w = v(ax, s)
            u = (add(u[0], w[0]), add(u[1], w[1]))
        need = (neg(u[0]), neg(u[1]))
        if need in inv_inf:
            T.append(x + (inv_inf[need],))
    return T


def part_B():
    print("== Teil B: Fermat-Schichten (Nr. 440) in [q]^q ==")
    for q in (4, 5, 6):
        c = Conf(fermat_layer(q), q, q)
        Q = q ** (q - 2)
        masks = c.masks()
        D = c.D(masks)
        L, N = L_and_N(c, 2, 2)
        assert D <= L
        nK = satz_K(c, 3)
        D, hier = hierarchy(c, masks, rs=(2, 3))
        print(f"-- q={q}: |T|={len(c.W)} c_T={c.eps} q c_T/Q="
              f"{fr(Fraction(q * c.eps, Q), 3)} D={D} D/(qQ)="
              f"{fr(Fraction(D, q * Q), 3)} L/(qQ)={fr(Fraction(L, q * Q), 3)}")
        print(f"   Satz K in {nK} Dreierwuerfeln ok")
        for r, bound, best, w3 in hier:
            extra = f", W3 in {w3} Wuerfeln ok" if r == 3 else ""
            print(f"   Satz H r={r}: D <= {fr(bound, 1)}; max D_K/(q eps_K)"
                  f"={fr(best)}{extra}")


# ---------------------------------------------------------- Teil C
def stats_full(W, q, r):
    """D, eps eines Würfels [q]^r als Ganzes (W gültig vorausgesetzt)."""
    c = Conf(W, q, r)
    return c.D(c.masks()), c.eps


def pls_all(q):
    """Alle partiellen lateinischen Quadrate mit allen Zeilen, Spalten,
    Symbolen benutzt, als Wortmengen (Zeile, Spalte, Symbol)."""
    cells = list(product(range(q), repeat=2))
    out = []
    rows = [0] * q
    colsm = [0] * q
    cur = []

    def rec(k):
        if k == len(cells):
            if (all(rows) and all(colsm)
                    and len({s for _, _, s in cur}) == q):
                out.append(list(cur))
            return
        u, v = cells[k]
        rec(k + 1)
        for s in range(q):
            bit = 1 << s
            if rows[u] & bit or colsm[v] & bit:
                continue
            rows[u] |= bit
            colsm[v] |= bit
            cur.append((u, v, s))
            rec(k + 1)
            cur.pop()
            rows[u] ^= bit
            colsm[v] ^= bit

    rec(0)
    return out


def local_search(q, r, seed, steps, tau0=Fraction(3, 10)):
    """Schwellenakzeptanz auf D/(q eps) über gültigen Mengen in [q]^r.
    Start: lateinischer Würfel, in Zufallsreihenfolge minimal reduziert.
    D wird inkrementell geführt und am Ende neu gezählt."""
    rng = LCG(seed)
    pts = list(product(range(q), repeat=r))
    pairs = list(combinations(range(r), 2))
    lat = [x for x in pts if sum(x) % q == 0]
    o = lat[:]
    rng.shuffle(o)
    W = set(reduce_blocking(lat, q, r, o))
    lines = [Counter(drop(x, a) for x in W) for a in range(r)]
    faces = {p: Counter(drop2(x, *p) for x in W) for p in pairs}
    occ = {y: sum(lines[a][drop(y, a)] for a in range(r)) for y in pts}
    D = sum(max(0, occ[y] - 1) for y in pts if y not in W)
    base = q ** (r - 2)

    def nb(y):
        for a in range(r):
            for t in range(q):
                if t != y[a]:
                    yield y[:a] + (t,) + y[a + 1:]

    def apply(y, sign):
        nonlocal D
        if sign == 1:
            for p in nb(y):
                D += occ[p] >= 1
                occ[p] += 1
            W.add(y)
        else:
            W.discard(y)
            for p in nb(y):
                occ[p] -= 1
                D -= occ[p] >= 1
        occ[y] = r if sign == 1 else 0
        for a in range(r):
            lines[a][drop(y, a)] += sign
        for p in pairs:
            faces[p][drop2(y, *p)] += sign

    def val():
        e = len(W) - base
        return Fraction(D, q * e) if e > 0 else Fraction(0)

    cur = best = val()
    bestW = set(W)
    for it in range(steps):
        y = pts[rng.below(len(pts))]
        if y in W:
            if not all(faces[p][drop2(y, *p)] >= 2 for p in pairs):
                continue
            sign = -1
        else:
            if occ[y]:
                continue
            sign = 1
        apply(y, sign)
        new = val()
        if new >= cur - tau0 * (steps - it) / steps:
            cur = new
            if cur > best:
                best, bestW = cur, set(W)
        else:
            apply(y, -sign)
    c = Conf(bestW, q, r)
    assert c.D(c.masks()) == best * q * c.eps
    return best, c.eps


def part_C():
    print("== Teil C: Dreier- und Viererwuerfel allein ==")
    q = 3
    allp = pls_all(q)
    best = Fraction(0)
    arg = None
    hist = Counter()
    for W in allp:
        c = Conf(W, q, 3)
        masks = c.masks()
        D = c.D(masks)
        P = sum(comb(POP[m], 2) for m in masks.values())
        T3 = sum(POP[m] == 3 for m in masks.values())
        check_W3(q, c.eps, len(W), D, P, T3)
        if c.eps > 0:
            v = Fraction(D, q * c.eps)
            hist[v] += 1
            if v > best:
                best, arg = v, (c.eps, D)
        else:
            assert D == 0
    print(f"q=3 vollstaendig: {len(allp)} partielle lateinische Quadrate "
          f"(alle Linien benutzt), W3-Ungleichungen ok; max D/(q eps) = "
          f"{best} = {fr(best)} bei (eps, D) = {arg}")
    # Grenzbeispiele für kappa_3 >= 2: lateinisches Quadrat, Zeile+Spalte voll
    for q in (5, 7, 9):
        lat = [(u, v, (u + v) % q) for u in range(q) for v in range(q)]
        D1, e1 = stats_full(lat, q, 3)
        rc = [(0, v, v) for v in range(q)] + [(u, 0, (2 * u) % q)
                                              for u in range(1, q)]
        D2, e2 = stats_full(rc, q, 3)
        assert Fraction(D1, q * e1) == 2
        assert D2 == (q - 1) * (2 * q + 1) and e2 == q - 1
        print(f"q={q}: lateinisches Quadrat D/(q eps)=2; Zeile+Spalte voll "
              f"D/(q eps)={Fraction(D2, q * e2)} = 2 + 1/q")
    # Latein-Hyperwürfel: D/(q eps) = r - 1
    for q, r in ((3, 4), (4, 4), (3, 5)):
        lat = [x for x in product(range(q), repeat=r) if sum(x) % q == 0]
        D, e = stats_full(lat, q, r)
        assert Fraction(D, q * e) == r - 1
    print("Latein-Hyperwuerfel r=4 (q=3,4), r=5 (q=3): D/(q eps) = r - 1")
    for q, r in ((4, 3), (5, 3), (6, 3), (3, 4), (4, 4), (5, 4)):
        b, e = max(local_search(q, r, s, 20000) for s in (1, 2, 3))
        print(f"lokale Suche q={q} r={r}: bestes D/(q eps) = {b} = {fr(b)}"
              f" bei eps={e} (Vergleich r-1 = {r - 1})")


if __name__ == "__main__":
    parts = sys.argv[1:] or ["A", "B", "C"]
    if "A" in parts:
        part_A()
    if "B" in parts:
        part_B()
    if "C" in parts:
        part_C()
