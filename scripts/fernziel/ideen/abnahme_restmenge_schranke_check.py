"""Abnahme RESTMENGE-SCHRANKE (Fable, Gegenlese ChatGPT 10.12.2026): eigene Nachprüfung (Prüfer: Claude).

A) Satz H, Schärfe: Kegelschnitt (1,t,t^2,0), (0,0,1,0), Außenpunkt (0,0,0,1) bei q = 4, 8.
   ChatGPTs Zeugen (je Schicht s ein Tripel (x,z,b), Punkte (x,y,z,s) mit Tr(y) = b) direkt gegen K geprüft:
   #R = q^2/2 und keine Differenz in K. Dazu #K und H0 \\ K = <N> mit N = (0,1,0,0).
B) Gegenbeispiel zu P_K <= J m* delta: q = 5 FC, W = V: #K und P_K = q^4 (#K - 1) gegen J*5*600.
C) Satz Phi: die drei Summen und Phi für die Zeugengrößen (q,m) = (5,9), (9,27) aus der geschlossenen Formel.
Aufruf: python3 -I abnahme_restmenge_schranke_check.py
"""
import importlib.util
import itertools
import os
from fractions import Fraction

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("r", os.path.join(here, "abnahme_restmenge_check.py"))
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)

TRIPEL = {4: [(0,0,0),(0,1,1),(2,0,1),(2,1,0)],
          8: [(0,0,0),(0,1,1),(1,0,1),(1,3,0),(5,1,0),(5,7,1),(7,3,1),(7,7,0)]}


def satz_h(q):
    add, mul = r.k.field(q)
    lams = [(1, t, mul(t, t), 0) for t in range(q)] + [(0, 0, 1, 0), (0, 0, 0, 1)]
    _, _, vadd, vsub, planes, K, _ = r.setup(q, lams)
    h0 = [v for v in itertools.product(range(q), repeat=4) if v[3] == 0 and any(v)]
    frei = [v for v in h0 if v not in K]
    nuk = all(v[0] == 0 and v[2] == 0 for v in frei)
    h = q.bit_length() - 1
    def tr(y):  # Spur F_q -> F_2: y + y^2 + ... + y^(2^(h-1)), genau h Summanden
        s, z = 0, y
        for _ in range(h):
            s = add(s, z); z = mul(z, z)
        return s
    R = [(x, y, z, s) for s, (x, z, b) in enumerate(TRIPEL[q]) for y in range(q) if tr(y) == b]
    bad = sum(1 for u, v in itertools.permutations(R, 2) if vsub(u, v) in K)
    print(f"q={q}: L = {len(set(planes))}, #K = {len(K)}, H0\\K = {len(frei)} Vektoren, nur <N>: {nuk}; "
          f"Zeuge #R = {len(set(R))} (q^2/2 = {q*q//2}), Differenzen in K: {bad}")


def cap_gegenbeispiel():
    q = 5
    lams = [(1,0,0,0),(1,1,1,1),(1,2,4,3),(1,3,4,2),(1,4,1,4),(0,0,0,1),(0,1,0,0)]
    _, _, _, _, planes, K, _ = r.setup(q, lams)
    J, delta = 21, q**4 - q**2
    print(f"q=5 FC, W=V: #K = {len(K)}, P_K = {q**4*(len(K)-1)}, J*m*·delta = {J*5*delta}, J*b·delta = {J*25*delta}")


def phi(q, m):
    n = q + 2; J = n * (n - 1) // 2; a = q * (q + 1) // 2
    s1 = q**4 * m - m * m; s2 = n * (q**3 * m - m * m); s3 = J * (q * q * m - m * m)
    M0 = Fraction(q * (q * q - q + 2), q + 1)
    print(f"q={q}, m={m}: Summen {s1}, {s2}, {s3}; Phi = {s3 - s2 + s1}, a m (M0 - m) = {a*m*(M0-m)}, M0 = {M0}")


if __name__ == "__main__":
    satz_h(4); satz_h(8); cap_gegenbeispiel(); phi(5, 9); phi(9, 27)
