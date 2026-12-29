"""G4: Satz G und Satz U (Nachtrag 360, §§3-4).
(a) Konstantenkette von Satz G exakt in Q fuer q >= 1000, D <= q/10 (Monotonie in q: alle Terme fallen in q).
(b) Satz G strukturell: Beitragsmengen des Fermat-Baus (p = 5, 17): A_I = G fuer alle Achsenpaare, D = q^2-|G|,
    c_T >= D Q / q^2; Kollisionsidentitaet sum_g r_i r_j = sum_z s(s-1) <= D(D+1).
(c) Satz U: Lemma C(u,2) <= D_jk und Ungleichung (2) an zufaelligen Modellen (Z/N, F_n^2) und am Fermat-Modell; t_ij <= 3 dort.
(d) Lage des Fermat-Baus zum neuen Fenster: c / (C Q / q^2) fuer C = 8."""
import itertools
import math
import random
from fractions import Fraction as Fr
from feld import Bau


def konstanten():
    q = Fr(1000)
    D = q / 10
    s = (q ** 3 + q ** 2 * D * (D + 1)) / q ** 4
    ok = s <= Fr(12, 1000)
    # Markov: Achsen mit Einzelsumme > 0.016 q^3 sind < 0.012/0.016 q = 0.75 q
    ok &= Fr(12, 1000) / Fr(16, 1000) == Fr(3, 4)
    # ausserhalb U: r < 0.9q => q - r > 0.1 q; Masse <= 0.016 q^3 / (0.1 q) = 0.16 q^2
    ok &= Fr(16, 1000) / Fr(1, 10) == Fr(16, 100)
    U = 1 - Fr(16, 100)                     # |U| >= 0.84 q
    H = 1 / (1 - 2 * Fr(1, 10))             # r >= 0.8 q auf H  => |H| <= 1.25 q
    ok &= H == Fr(5, 4) and H < Fr(3, 2) * U
    ok &= U * U > Fr(1, 2)
    ok &= (D * (D + 1)) / q ** 2 < Fr(64, 100)
    # kein Quadrat in ((q-1)^2, q^2): D <= q/10 < 2q - 1
    ok &= D < 2 * q - 1
    return ok, float(s), float(Fr(3, 2) * U)


def beitragsmengen(B):
    """A_i = v_i([p]) normiert (A_i - v_i(0)) als Mengen in F_n^2 (codiert)."""
    A = []
    for ax in range(B.p):
        base = B.v[ax][0]
        A.append({B.addv(z, B.negv(base)) for z in B.v[ax]})
    return A


def sumset_counts(B, X, Y):
    cnt = {}
    for x in X:
        for y in Y:
            z = B.addv(x, y)
            cnt[z] = cnt.get(z, 0) + 1
    return cnt


def satz_g_fermat(n):
    B = Bau(n)
    q = B.p
    A = beitragsmengen(B)
    G = n * n
    ok = True
    for i, j in itertools.combinations(range(q), 2):
        cnt = sumset_counts(B, A[i], A[j])
        ok &= len(cnt) == G
        Dij = q * q - len(cnt)
        coll = sum(s * (s - 1) for s in cnt.values())
        rr = 0
        for g in range(G):
            if g == 0:
                continue
            ri = len(A[i] & {B.addv(a, g) for a in A[i]})
            rj = len(A[j] & {B.addv(a, g) for a in A[j]})
            rr += ri * rj
        ok &= rr == coll <= Dij * (Dij + 1)
    D = q * q - G
    Q = q ** (q - 2)
    T = 2 + (q ** q - 1 - q * n) // (n * n)
    c = T - Q
    return ok, D, c >= Fr(D * Q, q * q)


def t_und_D(A, add, q):
    m = len(A)
    t = {}
    D = {}
    fib = {}
    for i in range(m):
        for j in range(m):
            if i == j:
                continue
            cnt = {}
            for x in A[i]:
                for y in A[j]:
                    z = add(x, y)
                    cnt[z] = cnt.get(z, 0) + 1
            t[(i, j)] = max(cnt.values())
            D[(i, j)] = q * q - len(cnt)
            fib[(i, j)] = cnt
    return t, D


def lemma_u_und_2(A, add, sub, q):
    """prueft C(u,2) <= D_jk fuer maximierende Fasern und (2) fuer jedes i."""
    m = len(A)
    t, D = t_und_D(A, add, q)
    Dbar = Fr(sum(D.values()), len(D))
    ok = True
    for i in range(m):
        U = {}
        for j in range(m):
            if j == i:
                continue
            best = None
            for z in {add(x, y) for x in A[i] for y in A[j]}:
                Uj = {x for x in A[i] if sub(z, x) in A[j]}
                if best is None or len(Uj) > len(best):
                    best = Uj
            U[j] = best
        for j, k in itertools.permutations(U, 2):
            u = len(U[j] & U[k])
            ok &= u * (u - 1) // 2 <= D[(j, k)]
        s = sum(t[(i, j)] for j in range(m) if j != i)
        ok &= s / (q - 1) <= q ** 1.5 / (q - 1) * math.sqrt(2 + math.sqrt(2 * Dbar)) + 1e-12
    return ok, max(t.values()), float(Dbar)


def main():
    print("== G4 Satz G, Satz U ==")
    ok, s, schranke = konstanten()
    print(f"Konstanten Satz G (q>=1000, D<=q/10): {ok}; Summe/q^4 <= {s:.5f}; 1.5*0.84 = {schranke:.2f} > 1.25")
    for n in (4, 16):
        ok, D, cg = satz_g_fermat(n)
        print(f"Fermat p={n+1}: alle Zweiersummen = G, Kollisionsidentitaet: {ok}; D = q^2-|G| = {D} = 2q-1; c >= DQ/q^2: {cg}")
    # Satz U am Fermat-Modell p = 5 (alle Achsen) und p = 17 (8 Achsen)
    for n, nax in ((4, 5), (16, 8)):
        B = Bau(n)
        A = beitragsmengen(B)[:nax]
        ok, tmax, Dbar = lemma_u_und_2(A, B.addv, lambda z, x: B.addv(z, B.negv(x)), B.p)
        print(f"Satz U, Fermat p={n+1} ({nax} Achsen): C(u,2)<=D und (2): {ok}; max t_ij = {tmax}; mittleres D = {Dbar:.1f}")
    rng = random.Random(360)
    allok = True
    for q in (6, 7, 9, 11):
        for N in (q * q, q * q - q, q * q - 1):
            for _ in range(3):
                A = [set(rng.sample(range(N), q)) for _ in range(6)]
                ok, _, _ = lemma_u_und_2(A, lambda a, b: (a + b) % N, lambda z, x: (z - x) % N, q)
                allok &= ok
        # strukturiert: Nebenklassen einer Untergruppe von Z/q^2 der Ordnung q, verschoben
        N = q * q
        A = [{(q * k + r * s) % N for k in range(q)} for r, s in zip(range(6), (0, 1, 2, 3, 4, 5))]
        ok, _, _ = lemma_u_und_2(A, lambda a, b: (a + b) % N, lambda z, x: (z - x) % N, q)
        allok &= ok
    print(f"Satz U an 40 Zufalls- und Strukturmodellen (q = 6, 7, 9, 11): C(u,2)<=D und (2): {allok}")
    # Lage des Fermat-Baus zum neuen Fenster
    for p in (17, 257, 65537):
        n = p - 1
        ratio = Fr(p * (2 * n + 1), n * n) * p / 8     # c / (8 Q / p^2) bis auf O(1/Q)
        print(f"p={p}: c_T / (8 Q/p^2) ~ {float(ratio):.1f} (neues Fenster: <= 1)")


if __name__ == "__main__":
    main()
