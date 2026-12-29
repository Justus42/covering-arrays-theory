#!/usr/bin/env python3
"""Pruefskripte zur Gegenlese der Astra-Berichte zu Lemma Z (Blaetter).

Nur Python-Standardbibliothek, feste Seeds. Jede Pruefung druckt eine Zeile.
P1  Newton-Koeffizienten teilbar durch lcm(1..d) (ALLGEMEIN §1, REPARATUR §3)
P2  Ein-Faktor-Ungleichungen (ALLGEMEIN §2): P(x notin S, x-z in S) >= a(1-a)/2,
    Var f <= 64 E (Gf)^2
P3  Folgerung Var f <= 128 sqrt(n) E(g-f) im gerichteten Produkt (ALLGEMEIN §2)
P4  Produktrechnung (1), (2) mit zufaelliger Neubelegung (REPARATUR §1)
P5  Dreiecksargument c0 = 1/200 (STRUKTUR §3.1)
P6  Inverse Vandermonde: Lagrange-Schranke (REPARATUR §4)
P7  Paarzaehlung in der Ebene (STRUKTUR §4, kurze Geraden)
P8  Effektive Schwelle fuer Satz 1 (ALLGEMEIN) mit den Konstanten des Berichts
P9  Schwellenbeispiel: Methode von Satz 1 verliert ~sqrt(p/log p), tau/c = O(1)
"""
import cmath
import itertools
import math
import random
from fractions import Fraction


def lcm_upto(d):
    out = 1
    for k in range(1, d + 1):
        out = out * k // math.gcd(out, k)
    return out


# ---------------------------------------------------------------- P1
def p1():
    """Alle Folgen B(0..d) mit Werten in [-V,V] und (k-l) | B(k)-B(l):
    Newton-Koeffizient c_d = Delta^d B(0) ist durch lcm(1..d) teilbar."""
    res = []
    for d, V in [(2, 30), (3, 30), (4, 24), (5, 16), (6, 12)]:
        count = 0
        bad = 0

        def rec(seq):
            nonlocal count, bad
            k = len(seq)
            if k == d + 1:
                count += 1
                diff = list(seq)
                for _ in range(d):
                    diff = [diff[i + 1] - diff[i] for i in range(len(diff) - 1)]
                if diff[0] % lcm_upto(d) != 0:
                    bad += 1
                return
            for v in range(-V, V + 1):
                if all((v - seq[l]) % (k - l) == 0 for l in range(k)):
                    rec(seq + [v])

        rec([])
        res.append((d, V, count, bad))
    ok = all(b == 0 for (_, _, _, b) in res)
    print("P1 Newton/lcm:", ", ".join(f"d={d} V={V}: {c} Folgen, {b} Fehler" for d, V, c, b in res),
          "->", "ok" if ok else "FEHLER")
    return ok


# ---------------------------------------------------------------- P2
def law_ok(p, law):
    for k in range(1, p):
        s = sum(math.cos(2 * math.pi * k * z / p) for z in law) / len(law)
        if s > 0.5 + 1e-12:
            return False
    return True


def p2():
    rng = random.Random(2)
    ok = True
    worst_set = 10.0
    worst_var = 0.0
    tested_laws = 0
    for p in (5, 7, 11):
        laws = []
        for size in (1, 2, 3, 4):
            for law in itertools.combinations(range(1, p), size):
                if law_ok(p, law):
                    laws.append(law)
        tested_laws += len(laws)
        for law in laws:
            # Mengen: fuer p<=7 alle, sonst zufaellig
            sets = []
            if p <= 7:
                for mask in range(1, 2 ** p - 1):
                    sets.append([x for x in range(p) if mask >> x & 1])
            else:
                for _ in range(300):
                    k = rng.randint(1, p - 1)
                    sets.append(rng.sample(range(p), k))
            for S in sets:
                Sset = set(S)
                a = len(S) / p
                prob = sum(1 for x in range(p) for z in law
                           if x not in Sset and (x - z) % p in Sset) / (p * len(law))
                worst_set = min(worst_set, prob / (a * (1 - a) / 2))
            for _ in range(200):
                f = [rng.random() ** rng.choice((1, 3)) for _ in range(p)]
                m = sum(f) / p
                var = sum((v - m) ** 2 for v in f) / p
                G2 = sum(max(f[(x - z) % p] - f[x], 0.0) ** 2 for x in range(p) for z in law) / (p * len(law))
                if G2 > 0:
                    worst_var = max(worst_var, var / G2)
    ok = worst_set >= 1 - 1e-12 and worst_var <= 64
    print(f"P2 Ein-Faktor: {tested_laws} zulaessige Gesetze (p=5,7,11); "
          f"min P/(a(1-a)/2) = {worst_set:.4f} (>=1 noetig); max Var/E(Gf)^2 = {worst_var:.3f} (<=64 noetig) ->",
          "ok" if ok else "FEHLER")
    return ok


# ---------------------------------------------------------------- P3
def p3():
    rng = random.Random(3)
    p, n = 5, 3
    law = (1, 2)
    assert law_ok(p, law)
    pts = list(itertools.product(range(p), repeat=n))
    idx = {x: i for i, x in enumerate(pts)}
    worst = 0.0
    for trial in range(400):
        mode = trial % 4
        if mode == 0:
            f = [rng.random() for _ in pts]
        elif mode == 1:
            f = [1.0 if rng.random() < 0.5 else 0.0 for _ in pts]
        elif mode == 2:
            thr = rng.randint(2, 10)
            f = [1.0 if sum(x) <= thr else 0.0 for x in pts]
        else:
            f = [min(1.0, max(0.0, (sum(x) - 4) / 6 + rng.uniform(-0.1, 0.1))) for x in pts]
        g = []
        for x in pts:
            best = f[idx[x]]
            for i in range(n):
                for z in law:
                    y = list(x)
                    y[i] = (y[i] - z) % p
                    best = max(best, f[idx[tuple(y)]])
            g.append(best)
        m = sum(f) / len(f)
        var = sum((v - m) ** 2 for v in f) / len(f)
        gap = sum(gv - fv for gv, fv in zip(g, f)) / len(f)
        if gap > 0:
            worst = max(worst, var / (math.sqrt(n) * gap))
    ok = worst <= 128
    print(f"P3 Folgerung F_5^3, Gesetz {{1,2}}: max Var f/(sqrt(n)E(g-f)) = {worst:.4f} (<=128 noetig) ->",
          "ok" if ok else "FEHLER")
    return ok


# ---------------------------------------------------------------- P4
def p4():
    """Exakte Efron-Stein-Zerlegung auf F_q^l, Pruefung von (1) und (2)."""
    rng = random.Random(4)
    ok = True
    worst2a = 0.0
    worst2b = 0.0
    err1 = 0.0
    for (q, l) in [(3, 3), (5, 2), (2, 4)]:
        pts = list(itertools.product(range(q), repeat=l))
        idx = {x: i for i, x in enumerate(pts)}

        def P(i, f):
            out = []
            for x in pts:
                s = 0.0
                for u in range(q):
                    y = list(x)
                    y[i] = u
                    s += f[idx[tuple(y)]]
                out.append(s / q)
            return out

        for trial in range(30):
            f = [rng.random() if trial % 2 else float(rng.random() < 0.4) for _ in pts]
            # Zerlegung f = sum_S f_S
            comps = {}
            for S in itertools.product((0, 1), repeat=l):
                g = list(f)
                for i in range(l):
                    Pg = P(i, g)
                    g = [a - b for a, b in zip(g, Pg)] if S[i] else Pg
                comps[S] = g
            norm2 = {S: sum(v * v for v in g) / len(g) for S, g in comps.items()}
            m = sum(f) / len(f)
            var = sum((v - m) ** 2 for v in f) / len(f)
            # (1): Var f = sum_S |S| ||f_S||^2 * int t^{|S|-1} dt  (= sum_{S != 0} ||f_S||^2)
            lhs = sum(norm2[S] for S in norm2 if any(S))
            err1 = max(err1, abs(lhs - var))
            # (2) punktweise fuer einige t
            for t in (0.1, 0.5, 0.9):
                Pt = [0.0] * len(pts)
                for S, g in comps.items():
                    w = t ** sum(S)
                    Pt = [a + w * b for a, b in zip(Pt, g)]
                sumW2 = [0.0] * len(pts)
                sumPW2 = [0.0] * len(pts)
                for i in range(l):
                    PiPt = P(i, Pt)
                    W = [a - b for a, b in zip(Pt, PiPt)]
                    W2 = [w * w for w in W]
                    PW2 = P(i, W2)
                    sumW2 = [a + b for a, b in zip(sumW2, W2)]
                    sumPW2 = [a + b for a, b in zip(sumPW2, PW2)]
                worst2a = max(worst2a, max(sumW2) / (t / (1 - t)))
                worst2b = max(worst2b, max(sumPW2) / (t * t / (1 - t)))
            # zweite Aussage in (1): sum_S |S|/(2|S|-1) ||f_S||^2 <= Var f
            lhs2 = sum(sum(S) / (2 * sum(S) - 1) * norm2[S] for S in norm2 if any(S))
            if lhs2 > var + 1e-12:
                ok = False
    ok = ok and err1 < 1e-10 and worst2a <= 1 + 1e-9 and worst2b <= 1 + 1e-9
    print(f"P4 Produktrechnung: |Var-Zerlegung| <= {err1:.1e}; max sum W_i^2/(t/(1-t)) = {worst2a:.4f}; "
          f"max sum P_i W_i^2/(t^2/(1-t)) = {worst2b:.4f} (beide <=1 noetig) ->", "ok" if ok else "FEHLER")
    return ok


# ---------------------------------------------------------------- P5
def p5():
    """min ueber Konfigurationen von max_I | |A+B'zeta_I| - C' | / (Delta^2 A), A=1.
    (Minimum ueber xi_I ist | |A+B' zeta| - C' |.) Bericht: >= 1/200."""
    rng = random.Random(5)
    best = float("inf")
    arg = None

    def val(Bp, Cp, angs, Delta):
        zs = [cmath.exp(1j * a) for a in angs]
        for a, b in itertools.combinations(zs, 2):
            if abs(a - b) < Delta - 1e-12:
                return None
        return max(abs(abs(1 + Bp * z) - Cp) for z in zs) / Delta ** 2

    for Delta in (1.0, 0.5, 0.2, 0.1, 0.05, 0.02):
        for _ in range(4000):
            Bp = rng.uniform(0.25, 1.0)
            Cp = rng.uniform(0.0, Bp)
            base = rng.uniform(0, 2 * math.pi)
            step = 2 * math.asin(min(1.0, Delta / 2))
            angs = [base, base + step * rng.uniform(1, 1.5), base - step * rng.uniform(1, 1.5)]
            v = val(Bp, Cp, angs, Delta)
            if v is None:
                continue
            # lokale Verbesserung
            cur = (Bp, Cp, angs, v)
            for _ in range(60):
                nb = min(1.0, max(0.25, cur[0] + rng.gauss(0, 0.02)))
                nc = min(nb, max(0.0, cur[1] + rng.gauss(0, 0.02)))
                na = [a + rng.gauss(0, 0.02) for a in cur[2]]
                nv = val(nb, nc, na, Delta)
                if nv is not None and nv < cur[3]:
                    cur = (nb, nc, na, nv)
            if cur[3] < best:
                best = cur[3]
                arg = (Delta, round(cur[0], 4), round(cur[1], 4))
    ok = best >= 1 / 200
    print(f"P5 Dreiecksargument: kleinstes gefundenes max_I|..|/(Delta^2 A) = {best:.4f} bei (Delta,B',C') = {arg} "
          f"(Bericht c0 = 0.005) ->", "ok" if ok else "FEHLER")
    return ok


# ---------------------------------------------------------------- P6
def p6():
    rng = random.Random(6)
    worst = 0.0
    for k in (2, 3, 4, 5, 6):
        for _ in range(300):
            delta = rng.choice((0.05, 0.02, 0.01))
            while True:
                angs = [rng.uniform(0, 2 * math.pi) for _ in range(k)]
                zs = [cmath.exp(1j * a) for a in angs]
                md = min(abs(a - b) for a, b in itertools.combinations(zs, 2))
                if md >= 4 * delta:
                    break
            # Koeffizienten der Lagrange-Basispolynome = Eintraege der inversen Vandermonde-Matrix
            for l in range(k):
                coeffs = [1 + 0j]
                den = 1 + 0j
                for m_ in range(k):
                    if m_ == l:
                        continue
                    coeffs = [0j] + coeffs
                    for i in range(len(coeffs) - 1):
                        coeffs[i] -= zs[m_] * coeffs[i + 1]
                    den *= zs[l] - zs[m_]
                bound = 2 ** (k - 1) / (4 * delta) ** (k - 1)
                worst = max(worst, max(abs(c / den) for c in coeffs) / bound)
    ok = worst <= 1 + 1e-9
    print(f"P6 Lagrange-Schranke 2^(k-1)/(4delta)^(k-1): max Verhaeltnis = {worst:.4f} (<=1 noetig) ->",
          "ok" if ok else "FEHLER")
    return ok


# ---------------------------------------------------------------- P7
def p7():
    """Ebene F_p^2, Richtungen; P Punktmenge. Pruefe: (a) jede Richtung, in der alle
    Geraden < t Punkte haben, traegt <= s t/2 Paare; (b) Paare in Richtung j <= t D_j/2,
    D_j = s - #Geraden; (c) Aussenpunkte einer Geraden mit u>=t Punkten sehen >= t/2
    freie Richtungen auf der Geraden, wenn r+1 <= t/2 Richtungen fehlen."""
    rng = random.Random(7)
    p = 11
    dirs = [(1, i) for i in range(p)] + [(0, 1)]
    ok = True
    checks = 0
    for _ in range(300):
        s = rng.randint(3, 60)
        P = rng.sample([(x, y) for x in range(p) for y in range(p)], s)
        for dvec in dirs:
            # Geradenklassen: Invariante -d2*x + d1*y
            cls = {}
            for (x, y) in P:
                key = (-dvec[1] * x + dvec[0] * y) % p
                cls[key] = cls.get(key, 0) + 1
            pairs = sum(k * (k - 1) // 2 for k in cls.values())
            t = max(cls.values()) + 1  # alle Geraden < t
            Dj = s - len(cls)
            if pairs > s * t / 2 + 1e-9 or pairs > t * Dj / 2 + 1e-9:
                ok = False
            checks += 1
        # (c)
        r = rng.randint(0, 2)
        missing = rng.sample(dirs, r + 1)
        t = 2 * (r + 1)
        # Gerade mit >= t Punkten suchen
        for dvec in dirs:
            cls = {}
            for (x, y) in P:
                key = (-dvec[1] * x + dvec[0] * y) % p
                cls.setdefault(key, []).append((x, y))
            for key, line in cls.items():
                if len(line) >= t:
                    for (x, y) in P:
                        if (x, y) in line:
                            continue
                        seen = set()
                        for (a, b) in line:
                            dx, dy = (a - x) % p, (b - y) % p
                            if dx:
                                inv = pow(dx, p - 2, p)
                                d = (1, dy * inv % p)
                            else:
                                d = (0, 1)
                            seen.add(d)
                        free = [d for d in seen if d not in missing]
                        if len(seen) != len(line) or len(free) < t / 2:
                            ok = False
                        checks += 1
    print(f"P7 Ebene p=11: {checks} Einzelpruefungen der Paarzaehlungen ->", "ok" if ok else "FEHLER")
    return ok


# ---------------------------------------------------------------- P8
def p8():
    """Effektive Schwelle fuer Satz 1 mit den Konstanten aus ALLGEMEIN §1, §3:
    m = ceil(log2 p), N = 100m, J = 3m, D = N/2; r <= (1 + 40 m^2)(N+1)(J+1);
    H_p = 2 binom(r,2) (10N/4)^2. Gesucht: kleinstes m mit
    (a) lcm(1..D) > 2^D * 2^m  (Gitterlemma),
    (b) 2 + 256 sqrt(p) + 2 H_p <= theta p  (St*) fuer theta = 5/(16C), C = 3."""
    out = []
    first_a = None
    for m in range(5, 200):
        D = 50 * m
        if first_a is None and lcm_upto(D) > 2 ** (D + m):
            first_a = m
    theta = Fraction(5, 48)
    first_b = None
    for m in range(5, 400):
        N, J = 100 * m, 3 * m
        r = (1 + 40 * m * m) * (N + 1) * (J + 1)
        H = 2 * (r * (r - 1) // 2) * Fraction(10 * N, 4) ** 2
        p = 2 ** (m - 1)  # kleinste Primzahl mit ceil(log2 p) = m liegt ueber 2^(m-1)
        if 2 + 256 * math.sqrt(p) + 2 * float(H) <= float(theta) * p:
            first_b = m
            break
    print(f"P8 effektive Schwelle Satz 1: Gitterlemma (a) gilt ab m = {first_a} (p >= 2^{first_a - 1}); "
          f"(St*) mit theta = 5/48 aus Satz-1-Konstanten erst ab m = {first_b}, also p > 2^{first_b - 1}")
    return first_a is not None and first_b is not None


# ---------------------------------------------------------------- P9
def binom_cdf_table(n, rho):
    """log-stabile Binomialverteilung Bin(n, rho) als Liste der Wahrscheinlichkeiten."""
    lp = [0.0] * (n + 1)
    lr, l1 = math.log(rho), math.log(1 - rho)
    for k in range(n + 1):
        lp[k] = math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1) + k * lr + (n - k) * l1
    mx = max(lp)
    pr = [math.exp(v - mx) for v in lp]
    tot = sum(pr)
    return [v / tot for v in pr]


def p9():
    r"""Schwellenbeispiel in der Zwei-Blatt-Klasse (alle Spalten endlich):
    phi: F_p -> {0,1} mit (p-1)/2 Einsen, S(x) = sum_{i<=p-2} phi(x_i),
    B = {x in C : S <= tau}, A = {x in y+C : S <= tau+2}. Da y_ij hoechstens zwei
    Koordinaten aendert, gilt B + y_ij in A, T = (C\B) u A blockiert. Jede Konfliktkante
    hat einen C-Endpunkt mit tau < S <= tau+4, also tau(T) <= Q[F(tau+4)-F(tau)].
    tau wird so gewaehlt, dass c/Q moeglichst nahe 1/p liegt (Fenster [eta/p^3, K/p]).
    Verglichen wird mit den Kosten der Methode von Satz 1 (kleineren Blattteil loeschen)
    und mit L*beta(1-beta)/c (Satz 1: <= 128 sqrt(p) + H_p)."""
    rows = []
    ok = True
    for p in (101, 1009, 10007, 100003):
        n = p - 2
        pr = binom_cdf_table(n, (p - 1) / (2 * p))
        F = [0.0]
        for v in pr:
            F.append(F[-1] + v)  # F[k] = P(S < k) = P(S <= k-1)
        best = None
        for tau in range(0, n - 4):
            cQ = F[tau + 3] - F[tau + 1]
            if cQ <= 0:
                continue
            score = abs(math.log(cQ * p))
            if best is None or score < best[0]:
                best = (score, tau, cQ)
        _, tau, cQ = best
        cover = F[tau + 5] - F[tau + 1]
        beta = F[tau + 1]
        method = min(1 - beta, F[tau + 3])
        varterm = beta * (1 - beta)
        rows.append((p, cQ * p, cover / cQ, method / cQ, varterm / cQ, method / cQ / math.sqrt(p)))
        if not (cQ * p <= 1.5 and cover / cQ <= 4 and varterm / cQ <= 128 * math.sqrt(p)):
            ok = False
    print("P9 Schwellenbeispiel (Zwei Blaetter, Fenster c ~ Q/p):")
    for p, cqp, a, b, v, rr in rows:
        print(f"   p={p}: c*p/Q={cqp:.3f}, tau_cover/c <= {a:.3f}, "
              f"Kosten 'kleineren Blattteil loeschen'/c = {b:.1f} (= {rr:.3f} sqrt(p)), "
              f"beta(1-beta)Q/c = {v:.1f}")
    print("   ->", "ok" if ok else "FEHLER")
    return ok


if __name__ == "__main__":
    results = [p1(), p2(), p3(), p4(), p5(), p6(), p7(), p8(), p9()]
    print("GESAMT:", "ok" if all(results) else "FEHLER")
