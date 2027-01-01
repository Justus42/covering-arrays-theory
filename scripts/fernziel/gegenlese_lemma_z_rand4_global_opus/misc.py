#!/usr/bin/env python3
"""Zusatzrechnungen der Gegenlese (eigener Code, nur Standardbibliothek).

PK  (Dot, Nachtrag 420, Par. 8): Kreuzglied K(C,D) = <1_C, (1-P) 1_D> ueber den
    Abstandskern (-1)^d (q-1)^(q-d) / q^q, direkt ueber alle Wortpaare
    (q=3,4 voll normalisiert, q=5,7 zyklische Umbenennung x -> x+i).
A_q (Par. 4/8): Top-Anteil einer Permutationskarte, exakt und gegen 1/2.
Astra 416/425: Knotenzahl N einer Schicht durch Aufzaehlung, Quotient H/N exakt.
"""
from fractions import Fraction as Fr
from itertools import permutations, product, combinations
from math import comb, factorial


def kernel(q):
    return [Fr((-1) ** d * (q - 1) ** (q - d), q ** q) for d in range(q + 1)]


def agreement_counts(y, masks, q, allbits):
    """Anzahl Permutationen x mit genau a Uebereinstimmungen mit y (bit-sliced Zaehler)."""
    bits = [0] * 4
    for i in range(q):
        carry = masks[i][y[i]]
        for b in range(4):
            nb = bits[b] ^ carry
            carry = bits[b] & carry
            bits[b] = nb
    res = []
    for a in range(q + 1):
        sel = allbits
        for b in range(4):
            sel &= bits[b] if (a >> b) & 1 else ~bits[b]
        res.append(bin(sel).count("1"))
    return res


def cross(q, shifts):
    """K(C,D): C alle Permutationswoerter, D = {(pi_i(sigma(i)))}, pi_i gegeben."""
    perms = list(permutations(range(q)))
    Cset = set(perms)
    masks = [[0] * q for _ in range(q)]
    for idx, x in enumerate(perms):
        for i in range(q):
            masks[i][x[i]] |= 1 << idx
    allbits = (1 << len(perms)) - 1
    ker = kernel(q)
    D = {tuple(shifts[i][s[i]] for i in range(q)) for s in perms}
    K = Fr(0)
    for y in D:
        cnt = agreement_counts(y, masks, q, allbits)
        pc = sum(cnt[a] * ker[q - a] for a in range(q + 1))
        K += (1 if y in Cset else 0) - pc
    return K


def main():
    # A_q
    for q in (4, 8, 16, 32, 64):
        A = sum(Fr((-1) ** k * factorial(q) // factorial(q - k), q ** k) for k in range(q + 1))
        print(f"PK A_q q={q}: A_q={float(A):.6f} (Grenzwert 1/2)")
    # volle Normalisierung q=3,4: Minimum von K ueber alle Umbenennungen mit pi_0 = id
    for q in (3, 4):
        perms = list(permutations(range(q)))
        best = None
        for rest in product(perms, repeat=q - 1):
            shifts = [tuple(range(q))] + list(rest)
            K = cross(q, shifts)
            best = K if best is None or K < best else best
        print(f"PK q={q}: min K ueber alle {len(perms)**(q-1)} normierten Umbenennungen = {best}")
    # zyklische Gegenzeugen
    for q in (5, 7, 9) if False else (5, 7):
        for off in (0, 1):
            shifts = [tuple((x + i + off) % q for x in range(q)) for i in range(q)]
            K = cross(q, shifts)
            norm = Fr(factorial(q) ** 2, q ** q)
            print(f"PK q={q} zyklisch pi_i(x)=x+{'i' if off == 0 else '(i+1)'}: K={K}, K/((q!)^2/q^q)={K / norm}")

    # Astra 416 Par. 3: Knotengeraden einer Schicht, Aufzaehlung fuer kleines m
    for m in (2, 3, 4):
        act = m + 2
        nodes = 0
        for i in range(act):
            for w in product(range(m), repeat=act - 1):
                cnt = [w.count(x) for x in range(m)]
                if sorted(cnt) == [1] * (m - 1) + [2]:
                    nodes += 1
        faces = 0
        for i, j in combinations(range(act), 2):
            for w in product(range(m), repeat=act - 2):
                if sorted(w) == list(range(m)):
                    faces += 1
        N = (m + 2) * comb(m + 1, 2) * factorial(m)
        print(f"Astra416 m={m}: Knotengeraden {nodes} (Formel {N}), ausgezeichnete Flaechen {faces} (N/m={N // m})")

    # Astra 425 Par. 5: H/N = p/(p+1) * 2/((r+1) lambda) exakt
    ok = True
    for p, g, r, K in ((2, 2, 3, 1), (4, 2, 3, 2), (6, 3, 4, 5), (8, 4, 5, 7)):
        m = g * r
        n = m + p + 2
        lam = Fr(K * factorial(r), r ** r)
        H = comb(n, p + 1) * p ** (p + 1) * g * Fr(factorial(m + 1), factorial(r + 1) * factorial(r) ** (g - 1)) \
            * r ** (r + 1) * (K * factorial(r)) ** (g - 1)
        N = comb(n, p) * p ** p * K ** g * (m + 2) * comb(m + 1, 2) * factorial(m)
        rhs = Fr(p, p + 1) * 2 / ((r + 1) * lam)
        ok &= (H / N == rhs)
    print(f"Astra425 H/N = p/(p+1) * 2/((r+1)lambda) exakt an 4 Parametersaetzen: {ok}")
    # Exponenten der Zaehlungen in 416/425 (q = s^5 bzw. s^10)
    print("Astra416 Exponenten: q=s^5, p=s^3: p^2 = q^(6/5), erste Momente 2p|M| = q^(3/5) B = o(qB)")
    print("Astra425 Exponenten: q=s^10, p=s^8, t=p/g=s^7, delta=s^-3: t^2 delta = s^11 = q^(11/10); "
          "D* >= q*s^11 B = q^(21/10) B; Btp*lambda ~ s^(7+8-12) B = s^3 B = o(qB)")


if __name__ == "__main__":
    main()
