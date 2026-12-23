"""Exponenten- und Konstantenbuchhaltung fuer R3_TQ_ZT_RANG8_CODEX.md (Satz, (1)).

Teil A: exakte Exponenten (Fraction). Jede Bedingung "L^a << q^b" der Kette wird
mit L = q^eps zu eps < b/a. Ausgegeben wird die bindende Bedingung.
Teil B: dieselbe Kette mit den expliziten Konstanten des Texts (2^-47 usw.),
in log2. Bestimmt das kleinste log2 q, ab dem alle Ungleichungen bei
L = q^(1/300) gelten. Python 3, keine Zusatzpakete.
"""
from fractions import Fraction as Fr
import math

# ---------------- Teil A: Exponenten -----------------
# beta ~ L^-14 (p = L^-3, M >= p^4 delta, delta >= R/L^2)
B = 14
cond = []  # (Name, Exponent von L, Exponent von q): Bedingung L^a = o(q^b)
cond.append(("§3: q+1 < p n_v/4 (n_v ~ q^2/L^2, p ~ L^-3)", 5, 1))
cond.append(("§3: R/q = o(p M), M ~ beta R", 3 + B, 1))
cond.append(("(3): L/q = o(beta^3)", 1 + 3 * B, 1))
cond.append(("(5): R/q < a0 = beta^2 R/(2L)", 1 + 2 * B, 1))
cond.append(("(5): Hilfsrechnung, L/q = o(beta^4/L^2)", 3 + 4 * B, 1))
cond.append(("(4): Tschebyschow, z/q >= q^(1/2) >> L", 1, Fr(1, 2)))
# Familiengroessen: g ~ q^2/L, Faktor je Durchgang beta^4/L^4 = L^-60
pass_loss = 4 * B + 4
n1 = 1 + pass_loss          # n1 ~ q^2 / L^61
n2 = 1 + 2 * pass_loss      # n2 ~ q^2 / L^121
N3 = 2 + 2 * B              # (3): O(L/beta^2) Raeume, je <= 4L: L^30
N4 = 9                      # (4): L^9 q^(3/2)
assert (pass_loss, n1, n2, N3) == (60, 61, 121, 30)
cond.append(("(5): Kodim.-2-Paare n L^30 = o(n^2 beta^2/L^2), n >= q^2/L^61", n1 + N3 + 2 + 2 * B, 2))
cond.append(("Schluss: q^2/L^121 >> L^9 q^(3/2)", n2 + N4, Fr(1, 2)))
cond.append(("Schluss: q^2/L^121 >> L^30", n2 + N3, 2))
# Ausreisserversion: (3R) = q L^30
cond.append(("Ausr. (5): n q L^30 = o(n^2 beta^2/L^2), n >= q^2/L^61", n1 + N3 + 2 + 2 * B, 1))
cond.append(("Ausr. §3: q L^30 = o(q^2/L^61)", n1 + N3, 1))
cond.append(("Ausr. §3: L^9 q^(3/2) = o(q^2/L^61)", n1 + N4, Fr(1, 2)))
cond.append(("Ausr. Schluss: q^2/L^121 >> q L^30", n2 + N3, 1))

print("Teil A: Bedingungen L^a = o(q^b), mit L = q^eps also eps < b/a")
best = None
for name, a, b in cond:
    lim = Fr(b) / a
    print(f"  eps < {str(lim):>7}  ({name}; a = {a}, b = {b})")
    if best is None or lim < best[0]:
        best = (lim, name)
print(f"  bindend: eps < {best[0]}  [{best[1]}]")
assert best[0] == Fr(1, 260)
assert Fr(1, 300) < best[0]
print("  1/300 < 1/260: Exponent des Texts zulaessig; jeder Exponent < 1/260 geht mit demselben Beweis.")
# Rang 8 aus §6: Momentbedingung gibt O(q^5) < 16 L q^5 (nur L -> infinity noetig)
# Ausreisser: Verlust u*theta <= R/L^20 gegen beta R ~ R/L^14: braucht nur Exponent > 14
print("  Ausreisser (R): Exponent 20 in u <= R/(theta L^20) noetig nur > 14 (Verlust gegen beta R ~ R L^-14).")

# ---------------- Teil B: explizite Konstanten -----------------
# Alle Groessen in log2; Q = log2 q, l = log2 L = eps*Q.
def checks(Q, eps):
    l = eps * Q
    lb = -47 - 14 * l                    # beta = 2^-47 L^-14  (p^4/(128*256 L^2), p = 1/(256 L^3))
    res = {}
    # §2: g >= q^2/(16L), n_v >= q^2/(16 L^2)
    lg = 2 * Q - 4 - l
    # §3: q+1 < p n_v / 4 = q^2/(2^14 L^5)
    res["§3 Spann"] = (2 * Q - 14 - 5 * l) - (Q + 1)      # q+1 <= 2q
    # §3: R/q <= (p/4) M, M = beta R: -Q <= -10 - 3l + lb
    res["§3 vierte Normale"] = (-10 - 3 * l + lb) + Q
    # (3): 2(1+1/beta) L <= beta^2 q   [(1+1/beta) <= 2/beta]
    res["(3) Hilfsrechnung"] = (2 * lb + Q) - (2 - lb + l)
    lN3 = 4 + 2 * l - 2 * lb             # N3 = 4L * 2(1+1/beta)L/beta <= 16 L^2/beta^2
    # (4): Tschebyschow q^(1/2) >= 8L; N4 = 2^26 L^9 q^(3/2)
    res["(4) Tschebyschow"] = Q / 2 - (3 + l)
    lN4 = 26 + 9 * l + 1.5 * Q
    # (5): a0 = beta^2 R/(2L) > R/q
    res["(5) a0 > R/q"] = (2 * lb - 1 - l) + Q
    # (5): 8 L^3 <= beta^4 q
    res["(5) Hilfsrechnung"] = (4 * lb + Q) - (3 + 3 * l)
    # Durchgaenge: Faktor beta^4/(16 L^4)
    lf = 4 * lb - 4 - 4 * l
    ln1 = lg + lf
    ln2 = ln1 + lf
    # Kodim.-2-Paare: n >= 4 L^2 N3 / beta^2  (fuer n = g und n = n1)
    res["(5) Kodim. 2, Durchgang 1"] = lg - (2 + 2 * l + lN3 - 2 * lb)
    res["(5) Kodim. 2, Durchgang 2"] = ln1 - (2 + 2 * l + lN3 - 2 * lb)
    # Schluss: n2 > N3 + N4
    res["Schluss n2 > N3 + N4"] = ln2 - (max(lN3, lN4) + 1)
    # §6, d = 6: k/q >= 8L mit k >= q^2/(2L)
    res["§6 Rang 7 Tschebyschow"] = (Q - 1 - l) - (3 + l)
    return res

def q0(eps):
    lo, hi = 1.0, 1e6
    assert min(checks(hi, eps).values()) > 0
    for _ in range(200):
        mid = (lo + hi) / 2
        if min(checks(mid, eps).values()) > 0:
            hi = mid
        else:
            lo = mid
    return hi

print("\nTeil B: explizite Konstanten des Texts (beta = 2^-47 L^-14), Schwelle in log2 q")
for eps in (Fr(1, 300), Fr(1, 1000)):
    Q = q0(float(eps))
    r = checks(Q * 1.0000001, float(eps))
    worst = min(r, key=r.get)
    print(f"  L = q^{eps}: alle Ungleichungen ab log2 q > {Q:.1f}  (zuletzt erfuellt: {worst})")
    # Monotonie stichprobenhaft
    for t in (1.01, 1.5, 3.0, 10.0):
        assert min(checks(Q * t, float(eps)).values()) > 0
Q300 = q0(1 / 300)
assert 6200 < Q300 < 6250
print(f"  also q > 2^{math.ceil(Q300)} ~ 10^{math.ceil(Q300 * math.log10(2))} fuer den Satz mit 1/300.")
print("Ende exponenten.py")
