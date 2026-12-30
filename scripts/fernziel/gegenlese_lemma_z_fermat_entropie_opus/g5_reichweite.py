"""G5: Reichweite (Nachtrag 357, §§5-6). Tabelle exakt in ganzen Zahlen (p = 17, 257, 65537), abgerundet auf 6 Stellen;
zusaetzlich die Faelle p mit p-1 Primzahlpotenz und p Primzahlpotenz: Fermat-Primzahlen, p = 9, p = 2^k mit 2^k-1 Mersenne-Primzahl.
Fuer grosse p (2^k) nur Hauptterme (Fehler O(1/Q))."""
import math
from fractions import Fraction as Fr


def trunc6(x):
    return f"{(x.numerator * 10**6 // x.denominator) / 10**6:.6f}"


def zeile(p):
    n = p - 1
    Q = p ** (p - 2)
    T = 2 + (p ** p - 1 - p * n) // (n * n)
    c = T - Q
    pcQ = Fr(p * c, Q)
    m_low = Fr(Q - Fr(3 * Q, p) - (p - 2) ** (p - 2), 2 * p * c)   # schwaechere rechte Seite von (1)
    h0 = n // 2 - 4
    R = Fr((n - 1) * (n - 2) * 2 * h0 * (p - h0), p ** 4)
    return pcQ, m_low, R


def haupt(p):
    n = p - 1
    pcQ = p * (2 * n + 1) / n ** 2
    e = math.exp((p - 2) * math.log1p(-2 / p))
    m_low = (1 - 3 / p - e) / (2 * pcQ)
    return pcQ, m_low


def main():
    print("== G5 Reichweite ==")
    print("p | pc/Q | M/(pc) >= | R_p")
    for p in (17, 257, 65537):
        pcQ, m, R = zeile(p)
        print(f"{p} | {trunc6(pcQ)} | {trunc6(m)} | {trunc6(R)}")
    print(f"Grenzwert (1-e^-2)/4 = {(1 - math.exp(-2)) / 4:.6f}")
    # Route A: theta*C + C/(2K) + eta/2 < 1/2 => theta < 1/(2C), K > C.
    for C in (3, 4, 8):
        print(f"C={C}: theta < 1/(2C) = {1/(2*C):.4f}; Beispiel theta < 5/(16C) = {5/(16*C):.4f}; Fermat-Schicht verletzt (St*) bei p=65537: {haupt(65537)[1] > 1/(2*C)}")
    # Primzahlpotenzen unter den Alphabetgroessen p = n+1 (n Primzahlpotenz)
    mers = [3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127]
    print("Primzahlpotenz-Alphabete (Hauptterme): p | pc/Q | M/(pc) >=")
    for p in [9] + [2 ** k for k in mers if 2 ** k - 1 >= 4]:
        pcQ, m = haupt(p)
        lab = "9 (n=8)" if p == 9 else f"2^{p.bit_length()-1} (n Mersenne)"
        print(f"{lab} | {pcQ:.6f} | {m:.6f}")


if __name__ == "__main__":
    main()
