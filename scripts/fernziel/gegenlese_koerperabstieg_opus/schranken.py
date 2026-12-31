#!/usr/bin/env python3
"""Gegenlese Koerperabstieg (Opus): ganzzahlige Schranken F2, MI, LP, LP+.

Eigene Implementierung nach STAERKE5_KOERPERABSTIEG_DOT.md §2-§4, §6.
Prueft fuer p = 5, 7 jede Blockgroesse 3 <= b <= q-1 einzeln
(keine Monotonieannahme), einmal mit Dots c = floor(T/S) und einmal
mit allen ganzzahligen c gleichzeitig.  Nur Standardbibliothek.
"""
from fractions import Fraction
from itertools import combinations
from math import comb


def cdiv(a, b):
    return -((-a) // b)


def moments(p, b):
    q = p * p
    S = comb(b, 2) * (q - 1)
    T = S + 6 * comb(b, 4)
    N = q * q + q + 1 - b
    return q, S, T, N


def fmax_c(S, T, N, c):
    return N - cdiv((2 * c + 1) * S - T, c * (c + 1))


def energy(S, T, N, c, f):
    return T - (2 * c + 1) * S + c * (c + 1) * (N - f)


def lp_bound(p, b, c, L, u, PF):
    q = p * p
    D = comb(b, 2) - (c + 1) * (q - p)
    return 2 * (L * max(D, 0) - comb(L, 2) + PF)


def states(p, b, cs, use_lpplus=True):
    """Alle (f, a, L) mit F2, MI (fuer jedes c in cs), LP und LP+."""
    q, S, T, N = moments(p, b)
    m = q - b
    fmin = cdiv(m * (p + 1), 2)
    fmax = min(fmax_c(S, T, N, c) for c in cs)
    out = []
    for f in range(fmin, fmax + 1):
        s = 2 * f - m * (p + 1)
        for a in range(0, min(m, s // (p + 1)) + 1):
            h = m - a
            sp = s - a * (p + 1)
            if h == 0:
                out.append((f, a, 0))
                continue
            for L in range(cdiv(h, 2), h + 1):
                u = 2 * L - h
                if use_lpplus:
                    if sp < u * max(p + 2 - u, 0):
                        continue
                    PF = max(0, cdiv(u * (p + 1) - sp, 2))
                    if PF > comb(L, 2):
                        continue
                else:
                    PF = 0
                if all(energy(S, T, N, c, f) >= lp_bound(p, b, c, L, u, PF)
                       for c in cs):
                    out.append((f, a, L))
    return out


def check_closed_form():
    """(M): N - S^2/T = (m+2)(m^2+3m+q^2-q+2)/(b^2-5b+2q+4), n = q."""
    bad = 0
    tested = 0
    for p in (3, 5, 7, 11, 13):
        q = p * p
        for b in range(4, q):
            _, S, T, N = moments(p, b)
            m = q - b
            lhs = Fraction(N) - Fraction(S * S, T)
            rhs = Fraction((m + 2) * (m * m + 3 * m + q * q - q + 2),
                           b * b - 5 * b + 2 * q + 4)
            tested += 1
            bad += lhs != rhs
    print(f"(M) geschlossene Form: {tested} Faelle, Abweichungen {bad}")


def check_moment_identity():
    """Sum mu = S, Sum mu^2 = T an expliziten Boegen in PG(2,p^2) ist in
    zentren.py; hier nur die kombinatorische Identitaet
    Sum binom(mu,2) = 3 binom(b,4) gegen T - S = 6 binom(b,4)."""
    ok = all(2 * 3 * comb(b, 4) == moments(7, b)[2] - moments(7, b)[1]
             for b in range(4, 49))
    print(f"T - S = 2*3*binom(b,4) fuer p=7, b=4..48: {ok}")


def table(p):
    q = p * p
    rows = []
    for b in range(3, q):
        _, S, T, N = moments(p, b)
        c0 = T // S
        m = q - b
        fmin = cdiv(m * (p + 1), 2)
        f2mi = fmin <= fmax_c(S, T, N, c0)
        lp = bool(states(p, b, [c0])) if f2mi else False
        cs = list(range(1, 3 * c0 + 4))
        lpall = bool(states(p, b, cs)) if lp else False
        rows.append((b, f2mi, lp, lpall))
    mx = lambda k: max([r[0] for r in rows if r[k]], default=None)
    print(f"p={p}: max b<q nach F2+MI = {mx(1)}, nach LP/LP+ (c=floor(T/S)) "
          f"= {mx(2)}, nach LP/LP+ (alle c) = {mx(3)}")
    surv = [r[0] for r in rows if r[2]]
    lo = [b for b in surv if b > (q - 1) // 2]
    print(f"  ueberlebende b > (q-1)/2 nach LP/LP+: {lo}")
    excl = [r[0] for r in rows if not r[1]]
    print(f"  F2+MI schliesst aus: {excl[0] if excl else '-'}..{excl[-1] if excl else '-'}"
          f" (Anzahl {len(excl)}, lueckenlos: {excl == list(range(excl[0], q))})")
    excl2 = [r[0] for r in rows if not r[2]]
    print(f"  LP/LP+ schliesst aus: {sorted(excl2)}")
    return rows


def boundary(p, b):
    q, S, T, N = moments(p, b)
    m = q - b
    c = T // S
    D = comb(b, 2) - (c + 1) * (q - p)
    fmin = cdiv(m * (p + 1), 2)
    fmax = fmax_c(S, T, N, c)
    print(f"Rand p={p} b={b}: m={m} N={N} S={S} T={T} c={c} D={D} "
          f"f in [{fmin},{fmax}]")
    for f in range(fmin, fmax + 1):
        s = 2 * f - m * (p + 1)
        amax = s // (p + 1)
        Lmin = cdiv(m - amax, 2)
        Lmax = m
        lpmin = min(2 * (L * max(D, 0) - comb(L, 2))
                    for L in range(Lmin, Lmax + 1))
        print(f"  f={f} E={energy(S, T, N, c, f)} s<={s} a<={amax} "
              f"L in [{Lmin},{Lmax}] LP_min(ohne LP+)={lpmin}")
    st = states(p, b, [c])
    print(f"  zulaessige (f,a,L) mit LP+LP+: {st}")
    st0 = states(p, b, [c], use_lpplus=False)
    print(f"  zulaessige (f,a,L) nur LP (P_F=0): {len(st0)} Zustaende, "
          f"f-Werte {sorted(set(x[0] for x in st0))}")


def b27_single_lines():
    """b=27: u einfach belegte Linien bei s=0 brauchen u-1 >= 8, u gerade."""
    p, b = 7, 27
    q, S, T, N = moments(p, b)
    c = T // S
    E = energy(S, T, N, c, 88)
    res = []
    for L in range(11, 23):
        u = 2 * L - 22
        if u == 0:
            res.append((L, u, "zulaessig", 2 * (L * 15 - comb(L, 2))))
            continue
        if u - 1 < p + 1:
            res.append((L, u, "u-1<8", None))
            continue
        bound = 2 * (15 * L - comb(L, 2) + 4 * u)
        res.append((L, u, "E>=" + str(bound), bound))
    print(f"b=27, f=88, E={E}:")
    for r in res:
        print("  L=%d u=%d %s" % r[:3])
    ok = [r for r in res if r[2] == "zulaessig" or
          (r[3] is not None and r[2].startswith("E>=") and r[3] <= E)]
    print(f"  verbleibend: {[(r[0], r[1]) for r in ok]}")


def partitions_min_ge2(n):
    """Partitionen von n in Teile >= 2 (als Tupel, absteigend)."""
    def rec(n, mx):
        if n == 0:
            yield ()
            return
        for k in range(min(n, mx), 1, -1):
            for rest in rec(n - k, k):
                yield (k,) + rest
    return list(rec(n, n))


def bp_counts(L):
    """Mindestzahl gleich projizierter Paare urspruenglicher Teilgeraden."""
    c1 = min(sum(comb(r, 2) for r in P) for P in partitions_min_ge2(L))
    c2 = None
    for P in partitions_min_ge2(L + 1):
        for i, rh in enumerate(P):  # Gruppe mit der Lochkopie
            val = sum(comb(r, 2) for j, r in enumerate(P) if j != i) + comb(rh - 1, 2)
            c2 = val if c2 is None else min(c2, val)
    return c1, c2


def bp_check():
    for p in (5, 7, 11):
        q = p * p
        bad = []
        for b in range((q + 1) // 2 + 1, q - 1):
            m = q - b
            if m % 2:
                continue
            L = m // 2
            if L < 2:
                continue
            # Einzelkopie unmoeglich?
            single = (q - 1) // 2 > 2 * L
            c1, c2 = bp_counts(L)
            need = b * min(c1, c2)
            cap = 2 * comb(L, 2)
            if not (single and need > cap):
                bad.append((b, L, single, need, cap))
        print(f"BP p={p}: alle geraden m mit L>=2, b>(q+1)/2 widerspruechlich: "
              f"{not bad} {bad}")
    c1, c2 = bp_counts(11)
    print(f"BP b=27: L=11, Fall 1 (11 Kopien) min Paare {c1}, Fall 2 (12 Kopien, "
          f"Lochkopie entfernt) min Paare {c2}; benoetigt 27*{min(c1, c2)}="
          f"{27 * min(c1, c2)}, Kapazitaet 2*binom(11,2)={2 * comb(11, 2)}")
    print(f"  Einzelkopie: benoetigt (q-1)/2=24 Schnittinzidenzen, "
          f"maximal 2*10=20 bzw. 2*11=22")


def set_partitions(s):
    s = list(s)
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for P in set_partitions(rest):
        for i in range(len(P)):
            yield P[:i] + [[first] + P[i]] + P[i + 1:]
        yield [[first]] + P


def j5_check():
    parts = list(set_partitions(range(5)))
    types = {}
    worst = None
    for P in parts:
        x = sum(comb(len(B), 2) for B in P)
        y = sum(comb(len(B), 3) for B in P)
        t = tuple(sorted((len(B) for B in P), reverse=True))
        types[t] = (x, y)
        slack = 2 * y + 10 - 3 * x
        worst = slack if worst is None else min(worst, slack)
    print(f"J5: {len(parts)} beschriftete Partitionen, {len(types)} Typen")
    for t in sorted(types, reverse=True):
        x, y = types[t]
        print(f"  {'+'.join(map(str, t))}: x={x} y={y} 3x<=2y+10: {3 * x <= 2 * y + 10}")
    print(f"  minimaler Abstand 2y+10-3x = {worst}")
    # LP-Optimum: max sum x unter sum y <= 210 ueber 45 Graphen
    best = 0
    vals = sorted(set(types.values()))
    # dynamische Programmierung ueber Anzahl Graphen und y-Summe
    NEG = -1
    dp = [NEG] * 211
    dp[0] = 0
    for _ in range(45):
        nd = [NEG] * 211
        for ysum in range(211):
            if dp[ysum] < 0:
                continue
            for (x, y) in vals:
                if ysum + y <= 210:
                    nd[ysum + y] = max(nd[ysum + y], dp[ysum] + x)
        dp = nd
    best = max(dp)
    print(f"  ganzzahliges Maximum von sum x_j (45 Graphen, sum y_j <= 210) = {best}; "
          f"Schranke 290, mit Achsen {best + 30} <= 320")


def fields_count():
    for p in (5, 7):
        algs = set()
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    for d in range(p):
                        tr = (a + d) % p
                        det = (a * d - b * c) % p
                        # irreduzibel: x^2 - tr x + det ohne Nullstelle
                        if any((x * x - tr * x + det) % p == 0 for x in range(p)):
                            continue
                        # spurfreier Anteil normiert erzeugt k[J]
                        inv2 = pow(2, p - 2, p)
                        h = tr * inv2 % p
                        M = ((a - h) % p, b % p, c % p, (d - h) % p)
                        k = next(v for v in M if v)
                        ki = pow(k, p - 2, p)
                        algs.add(tuple(v * ki % p for v in M))
        print(f"p={p}: eingebettete Koerper F_{p}^2 in M_2(F_{p}): {len(algs)}, "
              f"p(p-1)/2 = {p * (p - 1) // 2}")
    print(f"drei 25er-Bloecke, Paarschnitte <= 8: Vereinigung >= {75 - 24} > 49")


if __name__ == "__main__":
    check_closed_form()
    check_moment_identity()
    for p in (5, 7):
        table(p)
    boundary(5, 16)
    boundary(7, 26)
    boundary(7, 27)
    b27_single_lines()
    for b in (24, 25):
        q, S, T, N = moments(7, b)
        st = states(7, b, [T // S])
        print(f"p=7 b={b}: {len(st)} zulaessige (f,a,L), f in "
              f"[{min(x[0] for x in st)},{max(x[0] for x in st)}], "
              f"a<={max(x[1] for x in st)}, L in [{min(x[2] for x in st)},"
              f"{max(x[2] for x in st)}]")
    bp_check()
    j5_check()
    fields_count()
