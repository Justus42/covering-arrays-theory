#!/usr/bin/env python3
"""Pruefer zu docs/fernziel/LEMMA_Z_STREIFEN_FABLE.md (nur Standardbibliothek).

Teil A (echte Arrays, q = 3 und q = 4): fuer jedes geordnete Ankerpaar (u, v),
jeden Streifen u = a und viele Kerne K (Mindestabstand 3 auf alt + v) werden
geprueft:
  (D1) Dot (1):  q d >= G,  G = q^q - |K| - |U|
  (D2) Dot (2):  q E = 2 sum m_F(m_F-1) + sum_{x in U} (q-s)(s-1),  E >= 0
  (D3) Dot (3):  d >= (q-1)(Q-h) + E/q
  (A)  Satz A:   q d >= G + S2
  (S)  Streifenschritt:  S2 >= (q-1)(q-2)h - 2q(q-1)c - 2E
  (B)  Satz B:   d >= (q-1)(Q - c - (1/2 + 1/q) h)
  (2)  Satz 2:   d >= (q-1)(Q - c - h/2) - c/q
  (M)  Mechanik zu Satz 2: jedes alte Wort ausserhalb des Streifens ist
       belastet oder Ecke eines gleich beschrifteten Paars mit T-Zeile;
       #belastet <= q d;  #KT-Ecken <= q(q-1)c;  sum A_x <= |T| q(q-1).
Dazu (D1), (D3), (A) fuer Abstand-3-Codes, die nicht in einem Streifen liegen.

Teil B (Modell): perfekter Streifen (Hamming-Code der Laenge q+1, q = 3, 4, 5)
mit und ohne Zusatzzeilen; zufaellige Kerne; geprueft werden (D2) und (S).

Aufruf: python3 streifen_pruefer.py   (ab Repo-Wurzel oder aus diesem Ordner)
"""
import itertools
import os
import random
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))

ARRAYS = [
    "scripts/fernziel/kriterium_b_naben/modelle/CA_33_3_5_3_s1.txt",
    "scripts/fernziel/kriterium_b_naben/modelle/CA_34_3_5_3_s1.txt",
    "scripts/fernziel/kriterium_b_naben/modelle/CA_36_3_5_3_s1.txt",
    "scripts/fernziel/kriterium_b_naben/modelle/CA_40_3_5_3_s1.txt",
    "scripts/fernziel/streifen_reparatur_dot/CA35.txt",
    "scripts/fernziel/streifen_reparatur_dot/CA45-plus.txt",
    "scripts/fernziel/streifen_reparatur_dot/CA45-minus.txt",
    "scripts/fernziel/nachopt464/out/CA_328_4_6_4_start_c0.txt",
    "scripts/fernziel/kriterium_b_naben/modelle/CA_380_4_6_4_s1.txt",
]


def read_array(path):
    rows = []
    with open(path) as f:
        for line in f:
            p = line.split()
            if p and all(t.isdigit() for t in p):
                rows.append(tuple(int(t) for t in p))
    return rows


def is_ca(rows, q):
    k = len(rows[0])
    for cols in itertools.combinations(range(k), q):
        if len({tuple(r[c] for c in cols) for r in rows}) != q ** q:
            return False
    return True


def drop(x, i):
    return x[:i] + x[i + 1:]


def dist(a, b):
    return sum(1 for s, t in zip(a, b) if s != t)


class Kern:
    """Kennzahlen eines Kerns K = {altes Wort -> v-Label} (Mindestabstand 3)."""

    def __init__(self, q, K, words):
        self.q = q
        P = q ** (q - 1)
        self.h = P - len(K)
        # getroffene Geraden je Richtung, mit Label des Kernpunkts
        hit = [dict() for _ in range(q)]
        for x, g in K.items():
            for i in range(q):
                key = drop(x, i)
                assert key not in hit[i], "Kern nicht abstandstreu"
                hit[i][key] = g
        self.hit = hit
        s = {}
        for x in words:
            s[x] = sum(1 for i in range(q) if drop(x, i) not in hit[i])
        self.s = s
        U = [x for x in words if s[x] > 0]
        assert all(x not in K for x in U)
        self.U = len(U)
        self.E = (q * q - q + 1) * self.h - self.U
        self.G = q ** q - len(K) - self.U
        # Bilanz (2)
        tot = 0
        for i in range(q):
            for j in range(i + 1, q):
                cnt = {}
                for x in K:
                    key = x[:i] + x[i + 1:j] + x[j + 1:]
                    cnt[key] = cnt.get(key, 0) + 1
                planes = q ** (q - 2)
                msum = 0
                for key, n in cnt.items():
                    m = q - n
                    tot += 2 * m * (m - 1)
                    msum += m
                # Flaechen ohne Kernpunkt: m = q
                empty = planes - len(cnt)
                tot += 2 * q * (q - 1) * empty
                msum += q * empty
                assert msum == self.h
        tot += sum((q - s[x]) * (s[x] - 1) for x in U)
        self.bilanz_ok = (tot == q * self.E)
        # S2
        N = {}
        for x in U:
            if s[x] != 1:
                continue
            labs = set()
            miss = None
            for i in range(q):
                key = drop(x, i)
                if key in hit[i]:
                    labs.add(hit[i][key])
                else:
                    miss = (i, key)
            assert len(labs) == q - 1
            beta = (set(range(q)) - labs).pop()
            N[(miss, beta)] = N.get((miss, beta), 0) + 1
        self.S2 = sum(n - 1 for n in N.values())


def all_words(q):
    return list(itertools.product(range(q), repeat=q))


def conflict_masks(pts):
    n = len(pts)
    adj = [0] * n
    for a in range(n):
        for b in range(a + 1, n):
            if dist(pts[a], pts[b]) <= 2:
                adj[a] |= 1 << b
                adj[b] |= 1 << a
    return adj


def greedy_kernel(adj, order):
    chosen = 0
    for v in order:
        if not (adj[v] & chosen):
            chosen |= 1 << v
    return chosen


def bits(mask):
    out = []
    while mask:
        low = mask & -mask
        out.append(low.bit_length() - 1)
        mask ^= low
    return out


def max_kernel(adj, n, start, limit):
    """Exakte groesste unabhaengige Menge (Branch and Bound, Cliquenschranke).
    Rueckgabe (maske, exakt?)."""
    best = [start]
    bestsize = [bin(start).count("1")]
    t0 = time.time()
    exact = [True]

    def bound(cand):
        # gierige Cliquenueberdeckung
        cnt = 0
        while cand:
            v = (cand & -cand).bit_length() - 1
            cl = adj[v] & cand
            cand &= ~(1 << v)
            clique = 1 << v
            common = cl
            while common:
                w = (common & -common).bit_length() - 1
                clique |= 1 << w
                common &= adj[w]
            cand &= ~clique
            cnt += 1
        return cnt

    def rec(cand, cur, size):
        if time.time() - t0 > limit:
            exact[0] = False
            return
        if not cand:
            if size > bestsize[0]:
                bestsize[0] = size
                best[0] = cur
            return
        if size + bound(cand) <= bestsize[0]:
            return
        bv, bd = -1, -1
        c = cand
        while c:
            v = (c & -c).bit_length() - 1
            c &= c - 1
            dg = bin(adj[v] & cand).count("1")
            if dg > bd:
                bv, bd = v, dg
        if bd == 0:
            tot = size + bin(cand).count("1")
            if tot > bestsize[0]:
                bestsize[0] = tot
                best[0] = cur | cand
            return
        rec(cand & ~adj[bv] & ~(1 << bv), cur | (1 << bv), size + 1)
        rec(cand & ~(1 << bv), cur, size)

    rec((1 << n) - 1, 0, 0)
    return best[0], exact[0]


def maximal_sets(adj, n, cap):
    """Alle maximalen unabhaengigen Mengen (bis cap Stueck), Bron-Kerbosch."""
    out = []

    def bk(R, Pm, X):
        if len(out) >= cap:
            return
        if not Pm and not X:
            out.append(R)
            return
        # Pivot
        c = Pm
        while c:
            v = (c & -c).bit_length() - 1
            c &= c - 1
            nb = adj[v] | (1 << v)          # Nichtnachbarn im Komplement
            bk(R | (1 << v), Pm & ~nb, X & ~nb)
            Pm &= ~(1 << v)
            X |= 1 << v

    bk(0, (1 << n) - 1, 0)
    return out


def check_core(q, d, K, words, stats, tag):
    kz = Kern(q, K, words)
    Q = q ** (q - 2)
    assert kz.bilanz_ok, tag + " Bilanz (2)"
    assert kz.E >= 0 and kz.G >= 0
    assert q * d >= kz.G, tag + " Dot (1)"
    assert Fraction(d) >= (q - 1) * (Q - kz.h) + Fraction(kz.E, q), tag + " Dot (3)"
    assert q * d >= kz.G + kz.S2, tag + " Satz A"
    stats["kerne"] += 1
    stats["minA"] = min(stats["minA"], q * d - kz.G - kz.S2)
    stats["maxS2"] = max(stats["maxS2"], kz.S2)
    return kz


def stripe_checks(q, d, c, kz, stats, tag):
    Q = q ** (q - 2)
    h = kz.h
    low = (q - 1) * (q - 2) * h - 2 * q * (q - 1) * c - 2 * kz.E
    assert kz.S2 >= low, tag + " Streifenschritt"
    stats["minS"] = min(stats["minS"], kz.S2 - low)
    assert Fraction(d) >= (q - 1) * (Q - c - (Fraction(1, 2) + Fraction(1, q)) * h), tag + " Satz B"
    b2 = (q - 1) * (Q - c - Fraction(h, 2)) - Fraction(c, q)
    assert Fraction(d) >= b2, tag + " Satz 2"
    stats["min2"] = min(stats["min2"], Fraction(d) - b2)


def mechanik(q, d, rows_proj, stripe, Kmask, words, stats, tag):
    """Zaehlung hinter Satz 2. rows_proj: Liste (alt, u, v) aller Zeilen;
    stripe: Liste (alt, v) der Streifenzeilen; Kmask: Kern als Bitmaske."""
    P = q ** (q - 1)
    c = len(stripe) - P
    Xa = {}
    for idx, (x, g) in enumerate(stripe):
        Xa.setdefault(x, []).append(idx)
    online = [dict() for _ in range(q)]     # Gerade -> Liste Streifenindizes
    for idx, (x, g) in enumerate(stripe):
        for i in range(q):
            online[i].setdefault(drop(x, i), []).append(idx)
    rep = {}
    for (x, u, v) in rows_proj:
        rep.setdefault(x, v)                # erste Zeile ueber x
    charged = kt_only = 0
    sumA = 0
    nT = len(stripe) - bin(Kmask).count("1")
    outside = 0
    for x in words:
        if x in Xa:
            continue
        outside += 1
        beta = rep[x]
        nb = [online[i].get(drop(x, i), []) for i in range(q)]
        assert all(nb), tag + " Streifendeckung der Geraden"
        A = sum(1 for lst in nb for idx in lst if not (Kmask >> idx) & 1)
        sumA += A
        if any(stripe[idx][1] == beta for lst in nb for idx in lst):
            charged += 1
            continue
        # unbelastet: gleich beschriftetes Paar auf verschiedenen Geraden
        tt = kt = False
        for i in range(q):
            for j in range(i + 1, q):
                for a in nb[i]:
                    for b in nb[j]:
                        if stripe[a][1] == stripe[b][1]:
                            ka = (Kmask >> a) & 1
                            kb = (Kmask >> b) & 1
                            assert not (ka and kb), tag + " KK-Paar"
                            if ka or kb:
                                kt = True
                            else:
                                tt = True
        assert tt or kt, tag + " Schubfach"
        if not tt:
            kt_only += 1
            assert A >= 1
        else:
            assert A >= 2
    assert outside >= q ** q - P - c
    assert charged <= q * d, tag + " belastet"
    assert kt_only <= q * (q - 1) * c, tag + " KT-Ecken"
    assert sumA <= nT * q * (q - 1), tag + " Kugeln"
    stats["mech"] += 1


def teil_a(out):
    rng = random.Random(20261221)
    for rel in ARRAYS:
        rows = read_array(os.path.join(ROOT, rel))
        k = len(rows[0])
        q = k - 2
        N = len(rows)
        d = N - q ** q
        P, Q = q ** (q - 1), q ** (q - 2)
        assert is_ca(rows, q), rel
        words = all_words(q)
        stats = dict(kerne=0, minA=10 ** 9, maxS2=0, minS=10 ** 9, min2=Fraction(10 ** 9), mech=0)
        hmin, hmax, cmin, cmax, inexact = 10 ** 9, -1, 10 ** 9, -1, 0
        frei = 0
        for u in range(k):
            for v in range(k):
                if u == v:
                    continue
                old = [c for c in range(k) if c not in (u, v)]
                proj = [(tuple(r[c] for c in old), r[u], r[v]) for r in rows]
                for a in range(q):
                    stripe = [(x, g) for (x, uu, g) in proj if uu == a]
                    pts = [x + (g,) for (x, g) in stripe]
                    n = len(pts)
                    c = n - P
                    cmin, cmax = min(cmin, c), max(cmax, c)
                    adj = conflict_masks(pts)
                    masks = []
                    if q == 3:
                        masks = maximal_sets(adj, n, 4000)
                        best = max(masks, key=lambda m: bin(m).count("1"))
                        exact = True
                    else:
                        order = list(range(n))
                        start = 0
                        for _ in range(8):
                            rng.shuffle(order)
                            m = greedy_kernel(adj, order)
                            masks.append(m)
                            if bin(m).count("1") > bin(start).count("1"):
                                start = m
                        best, exact = max_kernel(adj, n, start, 20.0)
                        masks.append(best)
                    if not exact:
                        inexact += 1
                    hbest = P - bin(best).count("1")
                    hmin, hmax = min(hmin, hbest), max(hmax, hbest)
                    # Teilkerne
                    extra = []
                    for m in masks[:6]:
                        b = bits(m)
                        for frac in (0.3, 0.7):
                            sub = 0
                            for idx in b:
                                if rng.random() < frac:
                                    sub |= 1 << idx
                            extra.append(sub)
                    for m in masks + extra:
                        K = {}
                        for idx in bits(m):
                            x, g = stripe[idx]
                            K[x] = g
                        if len(K) != bin(m).count("1"):
                            continue
                        tag = "%s u=%d v=%d a=%d" % (rel, u, v, a)
                        kz = check_core(q, d, K, words, stats, tag)
                        stripe_checks(q, d, c, kz, stats, tag)
                    for m in (masks[:3] if q == 3 else [best]):
                        mechanik(q, d, proj, stripe, m, words, stats,
                                 "%s u=%d v=%d a=%d" % (rel, u, v, a))
                # Codes, die nicht in einem Streifen liegen (nur (D1), (D3), (A))
                allpts = sorted({x + (g,) for (x, uu, g) in proj})
                adjall = conflict_masks(allpts) if len(allpts) <= 400 else None
                if adjall is not None:
                    order = list(range(len(allpts)))
                    for _ in range(3):
                        rng.shuffle(order)
                        m = greedy_kernel(adjall, order)
                        K = {allpts[idx][:-1]: allpts[idx][-1] for idx in bits(m)}
                        check_core(q, d, K, words, stats, rel + " frei")
                        frei += 1
        out.append("%s  q=%d N=%d d=%d (q-1)Q=%d" % (rel, q, N, d, (q - 1) * Q))
        out.append("  Streifen: c_a in [%d, %d]; groesster Kern: h in [%d, %d] (Q=%d, 2Q=%d); nicht exakt: %d"
                   % (cmin, cmax, hmin, hmax, Q, 2 * Q, inexact))
        out.append("  Kerne geprueft: %d (davon frei: %d); min qd-(G+S2) = %d; max S2 = %d; min Schlupf Streifenschritt = %d; min Schlupf Satz 2 = %s; Mechanik: %d"
                   % (stats["kerne"], frei, stats["minA"], stats["maxS2"], stats["minS"], stats["min2"], stats["mech"]))


# ---------- Teil B: perfekter Streifen ----------

def field(q):
    if q in (3, 5):
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        return add, mul
    assert q == 4
    add = [[a ^ b for b in range(4)] for a in range(4)]
    exp = [1, 2, 3]
    log = {1: 0, 2: 1, 3: 2}
    mul = [[0 if 0 in (a, b) else exp[(log[a] + log[b]) % 3] for b in range(4)] for a in range(4)]
    return add, mul


def hamming(q):
    """Perfekter Code der Laenge q+1: sum x_i = 0, v = -sum a_i x_i (a_i = i)."""
    add, mul = field(q)
    neg = [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]
    code = {}
    for x in itertools.product(range(q), repeat=q):
        s = 0
        t = 0
        for i, xi in enumerate(x):
            s = add[s][xi]
            t = add[t][mul[i][xi]]
        if s == 0:
            code[x] = neg[t]
    return code


def teil_b(out):
    rng = random.Random(4711)
    for q in (3, 4, 5):
        P, Q = q ** (q - 1), q ** (q - 2)
        code = hamming(q)
        assert len(code) == P
        pts = [x + (g,) for x, g in code.items()]
        if q < 5:
            assert all(dist(a, b) >= 3 for a, b in itertools.combinations(pts, 2))
        words = all_words(q)
        items = list(code.items())
        tests = 0
        minS = 10 ** 9
        beisp = []
        # (i) c = 0: Teilmengen des Codes
        cases = []
        cases.append(("ein Loch", dict(items[1:])))
        cases.append(("ohne Schicht v=0", {x: g for x, g in items if g != 0}))
        cases.append(("ohne Schichten v=0,1", {x: g for x, g in items if g > 1}))
        for p in (0.02, 0.1, 0.3, 0.6, 0.9):
            for _ in range(4 if q < 5 else 2):
                cases.append(("zufall p=%.2f" % p, {x: g for x, g in items if rng.random() > p}))
        for name, K in cases:
            kz = Kern(q, K, words)
            assert kz.bilanz_ok and kz.E >= 0 and kz.G >= 0
            low = (q - 1) * (q - 2) * kz.h - 2 * kz.E
            assert kz.S2 >= low, "Modell c=0 q=%d %s" % (q, name)
            minS = min(minS, kz.S2 - low)
            tests += 1
            if not name.startswith("zufall"):
                beisp.append("%s: h=%d E=%d G=%d S2=%d (Schranke %d)" % (name, kz.h, kz.E, kz.G, kz.S2, low))
        # (ii) c > 0: Zusatzzeilen, zufaellige Kerne
        allpts = [w + (g,) for w in words for g in range(q)]
        for c in (1, 2, q, 3 * q):
            for _ in range(3 if q < 5 else 1):
                extra = []
                while len(extra) < c:
                    p = rng.choice(allpts)
                    if p[:-1] in code and code[p[:-1]] == p[-1]:
                        continue
                    if p in extra:
                        continue
                    extra.append(p)
                S = pts + extra
                order = list(range(len(S)))
                for rep in range(3):
                    rng.shuffle(order)
                    if rep == 0:
                        order.sort(key=lambda t: t < len(pts))   # Zusatzzeilen zuerst
                    K = {}
                    chosen = []
                    for idx in order:
                        p = S[idx]
                        if rep == 2 and rng.random() < 0.2:
                            continue
                        if all(dist(p, r) >= 3 for r in near(chosen, p, q)):
                            chosen.append(p)
                            K[p[:-1]] = p[-1]
                    kz = Kern(q, K, words)
                    assert kz.bilanz_ok and kz.E >= 0
                    low = (q - 1) * (q - 2) * kz.h - 2 * q * (q - 1) * c - 2 * kz.E
                    assert kz.S2 >= low, "Modell c=%d q=%d" % (c, q)
                    tests += 1
        out.append("Modell perfekter Streifen q=%d: %d Kerne, Streifenschritt gilt; min Schlupf (c=0) = %d" % (q, tests, minS))
        for b in beisp:
            out.append("  " + b)


_index = {}


def near(chosen, p, q):
    """Kandidaten im Abstand <= 2 ueber einen Index nach gestrichenen Paaren."""
    key = id(chosen)
    if key not in _index or _index[key][0] is not chosen:
        _index.clear()
        _index[key] = (chosen, {}, [0])
    _, table, done = _index[key]
    L = len(p)
    while done[0] < len(chosen):
        r = chosen[done[0]]
        for i in range(L):
            for j in range(i + 1, L):
                table.setdefault((i, j, r[:i] + r[i + 1:j] + r[j + 1:]), []).append(r)
        done[0] += 1
    res = []
    for i in range(L):
        for j in range(i + 1, L):
            res.extend(table.get((i, j, p[:i] + p[i + 1:j] + p[j + 1:]), ()))
    return res


def main():
    out = []
    teil_a(out)
    teil_b(out)
    out.append("ALLE PRUEFUNGEN BESTANDEN")
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
