"""P3 (zu Teil 2): Normkurve, W = U ∪ E mit exakter Transversale U.
Jeder Punkt von PG(4,q) ausserhalb der Kurve liegt auf hoechstens einer Sekante.  Daher
  Sum_{i<j} Sum_z e_ij(z)(e_ij(z)-1) = #{geordnete E-E-Paare mit Differenz auf einer Sekante} <= |E|(|E|-1)
und P2/Q <= (delta^2 + delta q(q-1)) / (2 q^3).  Geprueft:
  (a) Sekanten-Eindeutigkeit vollstaendig fuer q = 5, 7, 11,
  (b) die Ungleichung und die P2-Schranke fuer zufaellige E und fuer E aus Sekantengeraden, q = 7, 11, 13.
"""
import itertools
import numpy as np
import schicht as S
from p2_quotient import Lift


def sekanten_eindeutig(q):
    cols = [np.array(c) for c in S.normkurve(q)]
    seen = {}
    for i, j in itertools.combinations(range(q), 2):
        for a in range(1, q):  # Punkte a v_i + v_j, projektiv, ausser den Kurvenpunkten
            p = tuple(int(x) for x in (a * cols[i] + cols[j]) % q)
            piv = next(x for x in p if x)
            inv = pow(piv, q - 2, q)
            p = tuple(x * inv % q for x in p)
            assert p not in seen, (q, p)
            seen[p] = (i, j)
    return len(seen)


def sekantengeraden(q, anzahl, rng):
    """E als Vereinigung affiner Geraden in {x0 = 0} in Sekantenrichtungen v_j - v_i (ohne U-Punkte)."""
    cols = [np.array(c) for c in S.normkurve(q)]
    E = set()
    for _ in range(anzahl):
        i, j = rng.choice(q, 2, replace=False)
        d = (cols[j] - cols[i]) % q
        base = np.array([0, 0, *rng.integers(0, q, 3)])
        for c in range(q):
            p = tuple(int(x) for x in (base + c * d) % q)
            if p[1] != 0:
                E.add(p)
    return sorted(E)


def main():
    rng = np.random.default_rng(3640)
    for q in (5, 7, 11):
        print(f"q={q}: Sekantenpunkte ausserhalb der Kurve {sekanten_eindeutig(q)} = C(q,2)(q-1), jeder auf genau einer Sekante")
    for q in (7, 11, 13):
        faelle = [("E_Astra", S.E_astra(q))]
        for f in (1, 2, 4):
            faelle.append((f"zufaellig |E|={f}q", S.E_zufall(q, f * q, rng)))
        faelle.append(("Sekantengeraden x2", sekantengeraden(q, 2, rng)))
        faelle.append(("Sekantengeraden x4", sekantengeraden(q, 4, rng)))
        for name, E in faelle:
            L = Lift(S.normkurve(q), S.W_familie(q, E), q)
            d = L.delta
            P2, tot = L.P2()
            ee = tot - 2 * d * q * (q - 1) // 2
            assert ee <= d * (d - 1)
            Q = q ** (q - 2)
            schranke = (d * d + d * q * (q - 1)) / (2 * q ** 3)
            assert P2 / Q <= schranke + 1e-12
            print(f"q={q} {name}: delta={d} Sum e(e-1)={ee} <= {d * (d - 1)}; P2/Q={P2 / Q:.4f} <= {schranke:.4f}"
                  f" (delta/(2q)={d / (2 * q):.4f})")


if __name__ == "__main__":
    main()
