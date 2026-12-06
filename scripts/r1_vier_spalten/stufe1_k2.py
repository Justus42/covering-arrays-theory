#!/usr/bin/env python3
"""R1-VIER-SPALTEN Stufe 1, Teil 3: Kontrolle K_2 (g unbeschraenkt).

Fuer die Einblock-Familie bei d = q M:
  M_lb: kleinstes ganzes M, bei dem die notwendigen Summenbedingungen
        O1-O4 (einblock_lp.outer) und die Momentgleichungen vereinbar
        sind. Fuer M < M_lb erfuellt kein Mitglied (F)+(L), bei keinem
        g >= 0 (exakt).
  M_ub: ein M, zu dem ein Mitglied samt g exakt angegeben wird
        (Feinklassenmodell; Kandidat per HiGHS, Bestaetigung exakt).
Selbsttest: Zulaessigkeitslemma der Feinklassen per Aufzaehlung fuer q = 5.
"""
import sys
import itertools
from fractions import Fraction as F
from math import isqrt
from einblock import moments, check_member, dec
from einblock_lp import (outer_ok, fzul, k2_system, k2_float, k2_exakt)


def lemma_q5():
    q, k = 5, 7

    def rows_of(L):
        out = []
        for B in itertools.combinations(range(k), L):
            rest = [i for i in range(k) if i not in B]
            for perm in itertools.permutations(range(1, q), k - L):
                r = [0] * k
                for i, x in zip(rest, perm):
                    r[i] = x
                out.append((frozenset(B), tuple(r)))
        return out
    allrows = {L: rows_of(L) for L in range(3, k + 1)}
    bad = tot = 0
    for L in range(3, k + 1):
        B, r = allrows[L][0]
        Rr = set(r[i] for i in range(k) if i not in B)
        for L2 in range(3, k + 1):
            seen = set()
            for B2, s in allrows[L2]:
                I = B & B2
                if len(I) < 3:
                    continue
                O = [i for i in range(k) if i not in B and i not in B2]
                if any(r[i] == s[i] for i in O):
                    continue
                Rs = set(s[i] for i in range(k) if i not in B2)
                u = sum(1 for j in B - B2 if s[j] in Rr)
                e = sum(1 for j in O if s[j] not in Rr)
                u2 = sum(1 for j in B2 - B if r[j] in Rs)
                e2 = sum(1 for j in O if r[j] not in Rs)
                assert u - e == u2 - e2
                seen.add((len(I), u - e, e, e2))
            pred = set()
            for t in range(3, min(L, L2) + 1):
                n = k - L - L2 + t
                for d in range(-k, k + 1):
                    for e in range(0, max(n, 0) + 1):
                        for f in range(0, max(n, 0) + 1):
                            if fzul(q, L, L2, t, d, e, f):
                                pred.add((t, d, e, f))
            tot += len(pred)
            bad += int(seen != pred)
    return bad, tot


def hull(q, M, Lmin):
    """Gibt es p auf Lmin..k mit beiden Momenten? (exakt)"""
    k = q + 2
    A, B = moments(q, M)
    x = lambda L: L * (L - 1)
    y = lambda L: L * (L - 1) * (L - 2)
    if A < x(Lmin) or A > x(k):
        return False
    if Lmin < k and B > y(Lmin) + (A - x(Lmin)) * F(y(k) - y(Lmin),
                                                    x(k) - x(Lmin)):
        return False
    L = (1 + isqrt(1 + 4 * (A.numerator // A.denominator))) // 2
    while x(L) > A:
        L -= 1
    while L < k and x(L + 1) <= A:
        L += 1
    if L == k:
        return B >= y(k)
    return B >= y(L) + (A - x(L)) * F(y(L + 1) - y(L), x(L + 1) - x(L))


def lmin_outer(q, M):
    L = 3
    while L <= q + 2 and not outer_ok(q, M, L):
        L += 1
    return L


def grid(q, M, L0):
    k = q + 2
    s = isqrt(q)
    g = set(range(L0, L0 + 5))
    for f in (F(11, 10), F(5, 4), F(3, 2), 2, 3, 5, 8, 12):
        g.add(int(f * max(L0, s)))
    g |= {k // 8, k // 4, k // 2, k - L0, k - L0 + 3, k - 3, k - 1, k}
    return sorted(L for L in g if L0 <= L <= k)


def versuch(q, M):
    """Mitglied + g zu (q, M) suchen und exakt bestaetigen."""
    L0 = lmin_outer(q, M)
    if L0 > q + 2 or not hull(q, M, L0):
        return None
    Ls = grid(q, M, L0)
    sysm = k2_system(q, M, Ls)
    xf = k2_float(*sysm)
    if xf is None:
        return None
    sup = [Ls[a] for a in range(len(Ls)) if xf[a] > 1e-9]
    if len(sup) < 3:
        return None
    sysm = k2_system(q, M, sup)
    xf = k2_float(*sysm)
    if xf is None:
        return None
    mx = max(xf[len(sup):]) if len(xf) > len(sup) else 0
    keep = [j for j, x in enumerate(xf)
            if (j < len(sup) and x > 1e-12) or (j >= len(sup) and x > 1e-12 * mx)]
    sol = k2_exakt(*sysm, keep)
    if sol is None:
        sol = k2_exakt(*sysm, range(len(sysm[0]))) if len(sysm[0]) < 1500 else None
    if sol is None:
        return None
    idx = [a for a in range(len(sup)) if sol.get(a, 0) > 0]
    Lm = [sup[a] for a in idx]
    p = [sol[a] for a in idx]
    check_member(q, M, Lm, p)
    return Lm, p, len([j for j in sol if j >= len(sup)])


def main():
    print("R1-VIER-SPALTEN Stufe 1, Kontrolle K_2 an der Einblock-Familie")
    bad, tot = lemma_q5()
    print(f"Selbsttest Feinklassen q=5: {tot} Klassen, Abweichungen: {bad}")
    assert bad == 0
    print("q | M_lb (notwendig, exakt) M_lb/sqrt q L_min | "
          "M_ub (Mitglied exakt) M_ub/sqrt q | Mitglied")
    for q in (151, 1001, 10001, 100001):
        M = 0
        while True:
            L0 = lmin_outer(q, M)
            if L0 <= q + 2 and hull(q, M, L0):
                break
            M += 1
        Mlb, Llb = M, L0
        res = None
        tried = 0
        while res is None and tried < 400:
            res = versuch(q, M)
            if res is None:
                M += 1
                tried += 1
        if res is None:
            print(f"{q} | {Mlb} {Mlb/q**0.5:.4f} {Llb} | kein Mitglied "
                  f"gefunden bis M={M}")
        else:
            Lm, p, nz = res
            print(f"{q} | {Mlb} {Mlb/q**0.5:.4f} {Llb} | {M} "
                  f"{M/q**0.5:.4f} | L={Lm} p="
                  + " ".join(dec(x, 6) for x in p) + f" ({nz} Feinklassen)")
        sys.stdout.flush()
    print("GESAMT FERTIG")


if __name__ == '__main__':
    main()
