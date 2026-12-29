"""Gegenlese Opus: Zahlen aus §2 (CB) und §4 (L)/(R) von STAERKE5_HALL_S9_DOT.md, unabhaengig nachgerechnet,
dazu die Homogenisierung von (C) und ihre Ordnung am Fernpunkt [0:1:0] (Koeffizienten in Z[theta] mod 3)."""
from math import comb
s = 9; q = s * s

print("== (CB) Sechser-/Siebener-/Achterblock, s = 9 ==")
for h in (0, 1, 2):
    n = q - s - h; t = s + 1 + h; bez = (2 * s - 1) * 2 * t
    for b in (6, 7, 8):
        fin = b * (n - s + b - 1); inf = (s - 1) + s
        print(f"h={h} b={b} n={n} T_fin={fin} I_inf>={inf} Summe={fin+inf} Bezout={bez} "
              f"ohne Fernpreis {'>' if fin > bez else '<='} , mit {'>' if fin+inf > bez else '<='}")

print("== (L)/(R) Schwellen ==")
def CD(D): return comb(D + 2, 2) - 2 * (s + 1)
for typ, h, b, D in (("dh",1,7,31),("dh",1,8,31),("hh",2,8,31),("hh",2,8,32),("hh",2,9,31),("hh",2,9,32),("hh",2,7,31)):
    r = s - 1 + h; d = 2 * (s + 1 + h); k = D - d
    L = b * (r - b + 2); a = comb(k + 2, 2) - L
    thr = CD(D) - a + 1 if a > 0 else None
    print(f"{typ} b={b} D={D} k={k} C_D={CD(D)} b(r-b+2)={L} a={a} Ausschluss ab Rang {thr} |U_b|={b*(q-b+1)}")

print("== (C) homogenisiert, lokale Ordnung bei [0:1:0] ==")
# Polynome als dict {(i,j,l): (c0,c1)} fuer c0 + c1*theta, Exponenten von x,y,z; Koeffizienten mod 3
def add(P, Q):
    R = dict(P)
    for k, (a, b) in Q.items():
        c = R.get(k, (0, 0)); R[k] = ((c[0] + a) % 3, (c[1] + b) % 3)
    return {k: v for k, v in R.items() if v != (0, 0)}
def mul(P, Q):  # theta^2 kommt nicht vor (hoechstens ein theta-Faktor), wird geprueft
    R = {}
    for k1, (a1, b1) in P.items():
        for k2, (a2, b2) in Q.items():
            assert b1 * b2 == 0
            k = tuple(x + y for x, y in zip(k1, k2)); c = R.get(k, (0, 0))
            R[k] = ((c[0] + a1 * a2) % 3, (c[1] + a1 * b2 + b1 * a2) % 3)
    return {k: v for k, v in R.items() if v != (0, 0)}
def mono(i, j, c=(1, 0)): return {(i, j, 0): c}
one = mono(0, 0); x8 = mono(s - 1, 0); th = mono(0, 0, (0, 1))
neg = lambda P: {k: ((-a) % 3, (-b) % 3) for k, (a, b) in P.items()}
inner = add(mul(x8, mono(0, 1)), neg(mono(0, s)))            # x^{s-1} y - y^s
F = add(mul(th, mul(add(one, x8), inner)), neg(mul(add(one, neg(x8)), add(one, neg(x8)))))
deg = max(i + j for (i, j, _) in F)
Fh = {(i, j, deg - i - j): v for (i, j, _), v in F.items()}
print("Grad", deg, "Terme", sorted(Fh.items()))
# Karte y = 1 bei [0:1:0]: Ordnung = minimale Summe der Exponenten von x und z
order = min(i + l for (i, j, l) in Fh)
low = sorted(((i, l), v) for (i, j, l), v in Fh.items() if i + l == order)
print("Ordnung bei [0:1:0]:", order, "niedrigste Form (x-Exp, z-Exp, Koeff a+b*theta):", low)
top = sorted(((i, j), v) for (i, j, l), v in Fh.items() if l == 0)
print("Fernform (z=0):", top, "; x-Vielfachheit", min(i for (i, j) , v in top))
