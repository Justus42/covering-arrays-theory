"""UEBERGANG-TQ: Methodenwert der Kette (D9 + offene Kreuzungen) bei n = t + 2.

Exakte Bruchrechnung, keine Zufallszahlen.  Fuer eine Konstante K (offene Kreuzungen
open <= K * L, L = qJd - C) ist der kleinste mit der Kette vertraegliche Ueberschuss

    d*(K) = (q-1) B (n-q-1) / (n-1 + lam_K q J),   lam_K = max_{2<=D<=n} 2K / (D (K+n-D)),

(K = 0: lam = 2/n, exakte Saettigung; K = oo: lam = 1, D9 linear).  Geprueft wird
(a) die Multiplikator-Ungleichung D-1 <= lam_K [C(D,2) + C(D,2)(n-D)/K] fuer alle D,
(b) die Schaerfe: ein Gradprofil mit Aussengraden 1 und D* erreicht d = d*(K) mit open = K L,
und ausgewertet fuer K in {0, 2, kappa(q), 120(n-2), oo}, kappa(q) = E[open]/E[L] der
Rang-Arrays (r = 2) auf q = s + 1 (unabhaengig von formeln_tq.py neu berechnet).
Aufruf: python3 scripts/fernziel/uebergang/methodengrenze_tq.py
"""
from fractions import Fraction as F
from math import comb

PP = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 64, 127, 128]


def lam(K, n):
    if K is None:
        return F(1)
    if K == 0:
        return F(2, n)
    return max(F(2) * K / (D * (K + n - D)) for D in range(2, n + 1))


def dstar(q, n, K):
    B = F(q) ** (n - 2)
    J = comb(n, 2)
    return F(q - 1) * B * (n - q - 1) / (n - 1 + lam(K, n) * q * J)


def check_mult(K, n):
    l = lam(K, n)
    for D in range(0, n + 1):
        c2 = F(comb(D, 2))
        rhs = l * (c2 + (c2 * (n - D) / K if (K not in (None, 0)) else 0))
        if K == 0 and 2 <= D < n:
            continue  # bei K = 0 sind diese Grade verboten (open = 0)
        if D - 1 > rhs:
            return False
    return True


def profile_ok(q, n, K):
    """Extremalprofil bei d = d*(K): Aussenpunkte mit D = 1 und gamma Punkte mit D = D*,
    D* = argmax des Multiplikators.  Geprueft: 0 <= gamma <= V, L >= 0 und open = K * L
    (Gleichheit, d. h. die Kette ist an d*(K) scharf).  Fuer K = 0 ist D* = n."""
    B = F(q) ** (n - 2); J = comb(n, 2); d = dstar(q, n, K)
    if K == 0:
        Dst = n
    else:
        l = lam(K, n)
        Dst = max(range(2, n + 1), key=lambda D: (F(2) * K / (D * (K + n - D)), -D))
        assert F(2) * K / (Dst * (K + n - Dst)) == l
    V = (q * q - 1) * B - d
    T0 = n * ((q - 1) * B - d)
    gamma = (T0 - V) / (Dst - 1)
    C = gamma * comb(Dst, 2)
    opn = C * (n - Dst)
    L = q * J * d - C
    tight = (opn == 0 and L == 0) if K == 0 else (opn == K * L)
    return 0 <= gamma <= V and L >= 0 and tight


def kappa(s, n):
    q = s + 1
    pi = F(1)
    for h in range(2, n + 2):
        pi *= 1 - F(1, s ** h)
    J = comb(n, 2)
    EN = F(q) ** n * (1 - pi)
    Ed = EN - F(q) ** (n - 2)
    EC = F(q) ** n * pi * J / s ** 2
    Eo = F(q) ** n * pi * J * (n - 2) * (1 - F(1, s)) / s ** 2
    return Eo / (q * J * Ed - EC)


def main():
    print("# Aufruf: python3 scripts/fernziel/uebergang/methodengrenze_tq.py")
    print("# n = q + 2 (t = q); Werte d*(K)/q^(q-2) (Methodenwert, keine CAN-Schranke)")
    print(f"{'s':>4} {'q':>4} {'kappa':>9} {'kappa/q':>8} {'K=0 /q^(t-1)':>13} {'K=2':>9} {'K=kappa':>9} {'K=120(n-2)':>11} {'K=oo':>8}  checks")
    for s in PP:
        q = s + 1; n = q + 2
        k = kappa(s, n)
        sc = F(q) ** (q - 2)
        vals = {'0': dstar(q, n, 0) / (sc * q), '2': dstar(q, n, 2) / sc, 'k': dstar(q, n, k) / sc,
                '120': dstar(q, n, 120 * (n - 2)) / sc, 'oo': dstar(q, n, None) / sc}
        ok = all(check_mult(K, n) for K in (0, 2, k, 120 * (n - 2), None)) and all(
            profile_ok(q, n, K) for K in (0, 2, k, 120 * (n - 2)))
        print(f"{s:>4} {q:>4} {float(k):9.4f} {float(k/q):8.5f} {float(vals['0']):13.6f} {float(vals['2']):9.4f} "
              f"{float(vals['k']):9.4f} {float(vals['120']):11.5f} {float(vals['oo']):8.5f}  {'ok' if ok else 'FEHLER'}")
    print()
    print("# kappa_n(q) / ((n-2)/2) fuer n in {q+2, 2q, 4q} (offene Kreuzungen je Verlust, Rang-Arrays)")
    for s in (2, 3, 4, 5, 7, 8, 16, 32, 64, 128):
        q = s + 1
        row = [float(kappa(s, n) / F(n - 2, 2)) for n in (q + 2, 2 * q, 4 * q)]
        print(f"s={s:>4} q={q:>4}  " + "  ".join(f"{v:.5f}" for v in row))


if __name__ == '__main__':
    main()
