#!/usr/bin/env python3
"""Zeugenfilter zu den R3/R4-Ideen von ChatGPT und Gemini (07.12.2026, Pruefer: Claude).

Exakte Rechnung, nur Standardbibliothek, nur Primkoerper F_s. Deterministisch (feste Seeds).
Aufruf: python3 scripts/fernziel/ideen/r3r4_zeugen.py > docs/fernziel/ideen/r3r4_zeugen.txt

Teile:
  A  Zylinder-Identitaet  S(C) = Summe_b (s^d(b)-1)/(s-1)  und  S(C) >= S_min   (Gemini §2, ChatGPT §5, Fable §3.2)
  B  Kriterium fuer unentbehrliche Zeilen gegen direkte Zaehlung                 (ChatGPT, Chattext 07.12.)
  C  Tensor-Beispiel n = 5, T_i(x,y) = (x p_i, y p_i)                             (Gemini A1.1)
  D  B2-Folgerung f_q(t) und Bereich t >= (1+eps) q                               (ChatGPT §4)
  E  kleinste |A_T| in der Rang-Klasse, r = 2: Stichprobe und lokale Suche        (ChatGPT §5, Gemini A1.1)
  F  Starrheit der Zylindersumme: S_min / E[S]                                    (Zusatz Claude)
"""
import itertools
import random
from fractions import Fraction as F
from math import comb, ceil


def points(s):
    return [(1, a) for a in range(s)] + [(0, 1)]


def second(u):
    return (0, 1) if u[0] else (1, 0)


def elim(rows, p, D):
    """Rang und Basis des Linkskerns (Koeffizientenvektoren) von Zeilenvektoren der Laenge D ueber F_p."""
    n = len(rows)
    M = [list(r) + [1 if i == j else 0 for j in range(n)] for i, r in enumerate(rows)]
    rk = 0
    for c in range(D):
        piv = next((i for i in range(rk, n) if M[i][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p) if p > 2 else 1
        M[rk] = [(x * inv) % p for x in M[rk]]
        for i in range(n):
            if i != rk and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
        if rk == n:
            break
    return rk, [M[i][D:] for i in range(rk, n)]


def rank(rows, p, D):
    M = [list(r) for r in rows]
    n = len(M)
    rk = 0
    for c in range(D):
        piv = next((i for i in range(rk, n) if M[i][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p) if p > 2 else 1
        pr = [(x * inv) % p for x in M[rk]]
        M[rk] = pr
        for i in range(rk + 1, n):
            f = M[i][c]
            if f:
                M[i] = [(x - f * y) % p for x, y in zip(M[i], pr)]
        rk += 1
        if rk == n:
            break
    return rk


def random_T(rng, s, n, D):
    return [(tuple(rng.randrange(s) for _ in range(D)), tuple(rng.randrange(s) for _ in range(D))) for _ in range(n)]


def vectors(T, s):
    P = points(s)
    V = [[tuple((u[0] * a + u[1] * b) % s for a, b in zip(c0, c1)) for u in P] for c0, c1 in T]
    W = [[tuple((second(u)[0] * a + second(u)[1] * b) % s for a, b in zip(c0, c1)) for u in P] for c0, c1 in T]
    return V, W


def s_min(s, n, r):
    e = n - r + 1
    return sum(comb(n, j) * s**j * (s ** (e - 2 * j) - 1) // (s - 1) for j in range(n + 1) if e - 2 * j >= 1)


def exp_S(s, n, r):
    # exakt fuer gleichverteiltes T: jedes v != 0 liegt mit Wahrscheinlichkeit s^-D im Kern
    return F((s + 1) ** n * (s**n - 1), s ** (n + r - 1) * (s - 1))


def exp_A(s, n, r):
    pr = F(1)
    for h in range(r, n + r):
        pr *= 1 - F(1, s**h)
    return (s + 1) ** n * (1 - pr)


def analyse(T, s, n, r):
    """Vollstaendige Auswertung eines Rang-Arrays. Liefert ein dict mit allen Kennzahlen."""
    D, q, t = n + r - 1, s + 1, n - r
    V, W = vectors(T, s)
    A = {}
    for b in itertools.product(range(q), repeat=n):
        rk, ker = elim([V[i][b[i]] for i in range(n)], s, D)
        if rk < n:
            A[b] = (n - rk, ker)
    Nd = {}
    for d, _ in A.values():
        Nd[d] = Nd.get(d, 0) + 1
    S_direct = sum((s**d - 1) // (s - 1) * c for d, c in Nd.items())
    # Kerncode ker(Phi), Phi: (K^2)^n -> K^D
    rk2, ker2 = elim([c for pair in T for c in pair], s, D)
    tot = 0
    for coef in itertools.product(range(s), repeat=len(ker2)):
        if not any(coef):
            continue
        v = [sum(c * k[j] for c, k in zip(coef, ker2)) % s for j in range(2 * n)]
        z = sum(1 for i in range(n) if not v[2 * i] and not v[2 * i + 1])
        tot += q**z
    assert tot % (s - 1) == 0
    S_code = tot // (s - 1)
    # direkte Zaehlung: Zeugen je t-Tupel
    subsets = list(itertools.combinations(range(n), t))
    cnt = [dict() for _ in subsets]
    for b in A:
        for k, I in enumerate(subsets):
            key = tuple(b[i] for i in I)
            cnt[k][key] = cnt[k].get(key, 0) + 1
    cover_ok = all(len(c) == q**t for c in cnt)
    mism = 0
    disp = 0
    for b, (d, ker) in A.items():
        direct = any(cnt[k][tuple(b[i] for i in I)] == 1 for k, I in enumerate(subsets))
        if d >= 2:
            crit = False
        else:
            supp = [i for i in range(n) if ker[0][i]]
            crit = rank([V[i][b[i]] for i in range(n)] + [W[i][b[i]] for i in supp], s, D) == D
        mism += direct != crit
        disp += not direct
    removed = 0
    for b in sorted(A):
        keys = [(k, tuple(b[i] for i in I)) for k, I in enumerate(subsets)]
        if all(cnt[k][key] >= 2 for k, key in keys):
            for k, key in keys:
                cnt[k][key] -= 1
            removed += 1
    return dict(size=len(A), Nd=Nd, S_direct=S_direct, S_code=S_code, cover_ok=cover_ok, rows=len(A),
                mism=mism, disp=disp, removed=removed, rankPhi=rk2)


def count_A(T, s, n, D):
    q = s + 1
    V, _ = vectors(T, s)
    if s == 2:  # Bitmasken
        B = [[sum(x << j for j, x in enumerate(v)) for v in Vi] for Vi in V]
        c = 0
        for b in itertools.product(range(q), repeat=n):
            basis = []
            for i in range(n):
                v = B[i][b[i]]
                for x in basis:
                    v = min(v, v ^ x)
                if not v:
                    c += 1
                    break
                basis.append(v)
        return c
    return sum(1 for b in itertools.product(range(q), repeat=n) if rank([V[i][b[i]] for i in range(n)], s, D) < n)


def main():
    print("# r3r4_zeugen: Zeugenfilter R3/R4-Ideen (scripts/fernziel/ideen/r3r4_zeugen.py), exakt, Seeds fest")
    # ---------------- Teil A + B ----------------
    print("\n## A+B  Zufaellige T: Zylinder-Identitaet, S_min, Kriterium unentbehrlicher Zeilen")
    print("# s n r seed | |A| N1 N2 N3+ | S_direct S_code S_min | E[S] E|A| | Ueberdeckung | Zeilen Kriterium-Abweichungen | entbehrlich(direkt) N>=2 gierig-gestrichen")
    tot_rows = tot_mism = 0
    for s, n, r in [(2, 5, 2), (2, 6, 2), (2, 7, 2), (3, 5, 2), (3, 6, 2), (5, 5, 2), (2, 6, 3), (2, 7, 3), (3, 6, 3)]:
        for seed in (1, 2, 3):
            rng = random.Random(1000 * s + 100 * n + 10 * r + seed)
            T = random_T(rng, s, n, n + r - 1)
            R = analyse(T, s, n, r)
            Nd = R["Nd"]
            n3 = sum(c for d, c in Nd.items() if d >= 3)
            assert R["S_direct"] == R["S_code"], "Identitaet verletzt"
            assert R["S_code"] >= s_min(s, n, r), "S_min verletzt"
            tot_rows += R["rows"]
            tot_mism += R["mism"]
            print(s, n, r, seed, "|", R["size"], Nd.get(1, 0), Nd.get(2, 0), n3, "|", R["S_direct"], R["S_code"], s_min(s, n, r),
                  "|", "%.1f" % float(exp_S(s, n, r)), "%.1f" % float(exp_A(s, n, r)), "|", "ok" if R["cover_ok"] else "FEHLT",
                  "|", R["rows"], R["mism"], "|", R["disp"], R["size"] - Nd.get(1, 0), R["removed"])
    print("# Summe: Zeilen", tot_rows, "Abweichungen Kriterium gegen direkte Zaehlung", tot_mism)

    # ---------------- Teil C ----------------
    print("\n## C  Tensor-Beispiel n=5, r=2, D=6: T_i(x,y) = (x p_i, y p_i), p_i in allgemeiner Lage in PG(2,s)")
    print("# s q | |A_T| q^3+2q^2-2q | N1 N2 N3+ | S_code S_min=q^3+3q^2-3q | Ueberdeckung | Kriterium-Abweichungen entbehrlich gierig")
    for s in (5, 7):
        q = s + 1
        pts = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 2, 3)]
        for tr in itertools.combinations(pts, 3):
            assert rank(tr, s, 3) == 3
        T = [(p + (0, 0, 0), (0, 0, 0) + p) for p in pts]
        R = analyse(T, s, 5, 2)
        Nd = R["Nd"]
        print(s, q, "|", R["size"], q**3 + 2 * q * q - 2 * q, "|", Nd.get(1, 0), Nd.get(2, 0), sum(c for d, c in Nd.items() if d >= 3),
              "|", R["S_code"], s_min(s, 5, 2), q**3 + 3 * q * q - 3 * q, "|", "ok" if R["cover_ok"] else "FEHLT",
              "|", R["mism"], R["disp"], R["removed"])

    # ---------------- Teil D ----------------
    print("\n## D  B2-Folgerung (D2): f_q(t) = (q-1)(u-q)/(q C(u,2)+u-q), u=t+1")

    def fq(q, t):
        u = t + 1
        return F((q - 1) * (u - q), q * comb(u, 2) + u - q)

    for q in range(2, 201):
        vals = [fq(q, t) for t in range(q, 4 * q + 1)]
        m = max(vals)
        assert m == F(q - 1, 2 * q * q - q + 1) == fq(q, 2 * q - 2) == fq(q, 2 * q - 1)
        assert all(fq(q, t) < fq(q, t + 1) for t in range(q, 2 * q - 2))
    print("# q=2..200: Maximum (q-1)/(2q^2-q+1) genau bei t in {2q-2,2q-1}; f_q streng wachsend auf [q,2q-2]: bestaetigt")
    print("# eps | q: q*f_q(ceil((1+eps)q)) ... | Grenzwert 2 eps/(1+eps)^2")
    for eps in (F(1), F(1, 2), F(1, 10), F(1, 100)):
        row = ["%.5f" % float(q * fq(q, ceil((1 + eps) * q))) for q in (10, 100, 1000, 10000)]
        print(eps, "|", " ".join(row), "|", "%.5f" % float(2 * eps / (1 + eps) ** 2))
    print("# h | q: q^2 f_q(q+h) / (2(h+1)) fuer q = 10, 100, 1000")
    for h in (0, 1, 5):
        print(h, "|", " ".join("%.5f" % float(q * q * fq(q, q + h) / (2 * (h + 1))) for q in (10, 100, 1000)))

    # ---------------- Teil E ----------------
    print("\n## E  Rang-Klasse r=2: kleinstes |A_T| (Stichprobe + lokale Suche, ein Lauf je Zelle; nicht erschoepfend)")
    print("# s q n t | q^t RG(b) | S_min E|A| | Stichprobe-Min (Anzahl) | lokale Suche (Zuege) | bestes/q^t-1 in Einheiten 1/q | S_min ebenso")
    for s, n, nsamp, moves in [(2, 5, 300, 1500), (2, 6, 200, 1000), (2, 7, 100, 400), (3, 5, 100, 500), (3, 6, 30, 100)]:
        q, D, t = s + 1, n + 1, n - 2
        rng = random.Random(77 * s + n)
        best, bestT = None, None
        for _ in range(nsamp):
            T = random_T(rng, s, n, D)
            c = count_A(T, s, n, D)
            if best is None or c < best:
                best, bestT = c, T
        smp = best
        cur, curT = best, bestT
        for _ in range(moves):
            i, j, k = rng.randrange(n), rng.randrange(2), rng.randrange(D)
            col = list(curT[i][j])
            col[k] = (col[k] + 1 + rng.randrange(s - 1)) % s if s > 2 else 1 - col[k]
            newT = list(curT)
            newT[i] = (tuple(col), curT[i][1]) if j == 0 else (curT[i][0], tuple(col))
            c = count_A(newT, s, n, D)
            if c <= cur:
                cur, curT = c, newT
        R = analyse(curT, s, n, 2)
        assert R["cover_ok"] and R["size"] == cur
        sm = s_min(s, n, 2)
        print(s, q, n, t, "|", q**t, q**t + (q - 1) * q ** (t - 2), "|", sm, "%.1f" % float(exp_A(s, n, 2)), "|", smp, "(%d)" % nsamp,
              "|", cur, "(%d)" % moves, "|", "%.3f" % float(F(cur - q**t, q ** (t - 1))), "|", "%.3f" % float(F(sm - q**t, q ** (t - 1))),
              "| N2+ =", R["size"] - R["Nd"].get(1, 0), "S =", R["S_code"])

    # ---------------- Teil F ----------------
    print("\n## F  Starrheit: S_min(s,n,r) / E_T[S]  (E_T[S] = q^n (s^n - 1) / (s^D (s-1)) exakt)")
    print("# r s | n: Verhaeltnis ...")
    for r, s, ns in [(2, 2, (5, 10, 20, 40, 80)), (2, 3, (5, 10, 20, 40)), (2, 4, (5, 6, 10, 20, 40)), (2, 9, (5, 11, 20, 40)),
                     (3, 4, (6, 7, 10, 20)), (3, 9, (11, 12, 20))]:
        print(r, s, "|", " ".join("%d: %.6f" % (n, float(s_min(s, n, r) / exp_S(s, n, r))) for n in ns))


if __name__ == "__main__":
    main()
