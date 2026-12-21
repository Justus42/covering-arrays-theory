#!/usr/bin/env python3
"""bounds.py -- CAN(t, p+2, p) >= p^t + c(p, t) unter (H) "jede Ebene der Ordnung p ist desarguessch"
im Bereich von Nr. 335 (4 <= t, p > p_B(t-4)).  Herleitung: docs/fernziel/R4_CA_PRIM_STABIL_OPUS.md.

Groessen (j Ankerspalten, 2 <= j <= t-2):
  G_j = (p-1) p^{t-j}                  (Lemma E: U_S liegt in Y_S und j-1 Hyperebenen D_z,S)
  B_j = C(p+2-j, t-j+1) - 1            (Satz B_j)
  Fall E (exakte Schicht):  D_ex(j) = kleinstes d mit d >= G_j - B_j floor(d / p^{j-1})   (Lemma A)
                            D1      = ceil(mu (p^t - p^{t-1}) / (C(p+1,t) - mu)), mu gerechnet (Lemma 1')
  Fall O (keine exakte Schicht): j = 2 exakter Gegenspieler (Zeilen-/Spaltensummen >= 1),
                            j >= 3 Mittelung mit Kantenterm.
  c = min(Fall E, Fall O).  Alle Gegenspielerbedingungen sind monoton in d: Bisektion.
"""
import sys
from math import comb, isqrt

MU = {(5, 4): 2, (7, 4): 5, (7, 5): 5, (11, 4): 15, (11, 5): 30,   # mu.c und mu2.py (output.txt)
      (13, 5): 55}                                                     # nur mu.c (mu13_5.txt)
if len(sys.argv) > 1:                                                  # z.B. "13:5:55" aus mu.c (ein Programm)
    for a in sys.argv[1:]:
        p_, t_, m_ = map(int, a.split(':')); MU[(p_, t_)] = m_

def cdiv(a, b): return -(-a // b)
def pB(x): return (x**4 + 2 * x**3 + 2 * x**2 + 3 * x) / 2        # Bruck: 1/2 x^4 + x^3 + x^2 + 3/2 x

def in_range(p, t):
    """Bereich von Nr. 335 (Dot): t >= 4, p > p_B(t-4); dazu die dort geprueften Nebenbedingungen."""
    if t < 4 or not p > pB(t - 4): return False
    m = p + 5 - t
    ok = t <= p - 1 and (t - 3)**2 + 1 < p and t - 2 < (p + 3) / 2
    if t >= 6: ok = ok and m > p - p**0.5 + 3.5          # Ball-Lavrauw Satz 3
    return ok

def G(p, t, j): return (p - 1) * p**(t - j)
def B(p, t, j): return comb(p + 2 - j, t - j + 1) - 1

def bisect(feasible, hi):
    """kleinstes d in [0, hi] mit feasible(d) (monoton); hi falls keins."""
    lo = 0
    if feasible(0): return 0
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if feasible(mid): hi = mid
        else: lo = mid
    return hi

def D_ex(p, t, j):
    g, b, L = G(p, t, j), B(p, t, j), p**(j - 1)
    return bisect(lambda d: d >= g - b * (d // L), g)

def adv2(d, p, s):
    """j = 2, keine exakte Schicht: Gibt es Zeilensummen e, Spaltensummen f (je Summe d, alle >= 1) und E >= 0
    mit E_ab >= 1 auf allen Zellen mit e_a + f_b < s?  (Reduktion wie MDS_Q9_TABELLE_CA_OPUS.md §3.4.)"""
    if s <= 0: return True
    def need(a, b):     # kleinste Summe eines Vektors mit Minimum a und mindestens p-b Eintraegen >= s-b
        if b >= p or a >= s - b: return p * a
        return b * a + (p - b) * (s - b)
    for x in range(1, d // p + 1):
        for y in range(1, d // p + 1):
            if max(need(x, y), need(y, x)) <= d: return True
    return False

def D_no2(p, t):
    g, b = G(p, t, 2), B(p, t, 2)
    return bisect(lambda d: adv2(d, p, cdiv(g - d, b)), g)

def emin(m, p, j):
    L = p**(j - 1); q0, r = divmod(m, L)
    return j * ((L - r) * comb(q0, 2) + r * comb(q0 + 1, 2))

def D_noj(p, t, j, edge=True):
    """Mittelung: zulaessig nur, wenn (p^j - m) s(d) <= j(p-1)d - 2 e_min(m) fuer ein m <= min(d, p^j)."""
    g, b, L = G(p, t, j), B(p, t, j), p**(j - 1)
    def feas(d):
        s = cdiv(g - d, b)
        if s <= 0: return True
        mmax = min(d, p**j)
        if not edge: return (p**j - mmax) * s <= j * (p - 1) * d
        # (p^j - m)s + 2 e_min(m) ist konvex in m; Steigung -s + 2 j floor(m/L): Minimum bei m* = L ceil(s/(2j))
        cands = {0, mmax, min(mmax, L * cdiv(s, 2 * j)), max(0, min(mmax, L * cdiv(s, 2 * j) - 1))}
        return any((p**j - m) * s + 2 * emin(m, p, j) <= j * (p - 1) * d for m in cands)
    return bisect(feas, g)

def row(p, t):
    js = list(range(2, t - 1))
    ex = {j: D_ex(p, t, j) for j in js}
    D1 = None
    if (p, t) in MU:
        mu = MU[(p, t)]; D1 = cdiv(mu * (p**t - p**(t - 1)), comb(p + 1, t) - mu)
    Dex = max(list(ex.values()) + ([D1] if D1 else []))
    no = {2: D_no2(p, t)}
    for j in js[1:]: no[j] = D_noj(p, t, j)
    Dno = max(no.values())
    cap = max(min(p**j, G(p, t, j)) for j in js)
    return ex, D1, Dex, no, Dno, min(Dex, Dno), cap

def main():
    print("Kontrolle q = 9 (MDS_Q9_TABELLE_CA_OPUS.md): G, B wie dort, D1 = 262 (t = 4)")
    G9, B9 = 648, 83
    print("  t = 4, j = 2:", bisect(lambda d: adv2(d, 9, cdiv(G9 - d, B9)), G9), "(dort 36)")
    print("  t = 5, j = 3:", bisect(lambda d: (lambda s: s <= 0 or any((729 - m) * s + 2 * emin(m, 9, 3) <= 24 * d
          for m in range(min(d, 729) + 1)))(cdiv(648 - d, 55)), 648), "(dort 210)")
    print()
    print("p   t  | Fall E: D_ex(j) [Lemma A]        D1 [Lemma 1', mu] | Fall O: j=2 exakt, j>=3 Mittelung | c = min | CAN >= p^t + c | Grenze")
    for p in (5, 7, 11, 13, 17, 19, 23, 101):
        for t in range(4, 12):
            if not in_range(p, t): continue
            ex, D1, Dex, no, Dno, c, cap = row(p, t)
            exs = ", ".join(f"j={j}: {v}" for j, v in ex.items())
            nos = ", ".join(f"j={j}: {v}" for j, v in no.items())
            mus = f"mu={MU[(p,t)]}: {D1}" if D1 else "mu nicht gerechnet"
            print(f"{p:<3} {t:<2} | {exs:<32} {mus:<18} | {nos:<34} | {c:<8} | {p**t + c:<12} | {cap}")
    print()
    print("Folgerung F (geschlossen): c >= max_j min(B_j, ceil(sigma p^j / (j(p-1) + sigma))), sigma = (t-j+1)!")
    from math import factorial
    for p in (5, 7, 11, 13, 17, 19, 23, 101):
        for t in range(4, 12):
            if not in_range(p, t): continue
            vals = {}
            for j in range(2, t - 1):
                sg = factorial(t - j + 1)
                assert G(p, t, j) >= sg * B(p, t, j)   # G_j >= sigma B_j, also s(d) >= sigma fuer d < B_j (Text)
                vals[j] = min(B(p, t, j), cdiv(sg * p**j, j * (p - 1) + sg))
            F = max(vals.values()); c = row(p, t)[5]
            print(f"  p={p} t={t}: F = {F} {vals}  <= c = {c}: {F <= c}")
    print()
    print("Zum Vergleich ohne Kantenterm (j >= 3):")
    for p in (7, 11, 13, 101):
        for t in range(5, 12):
            if in_range(p, t):
                print(f"  p={p} t={t}:", {j: D_noj(p, t, j, edge=False) for j in range(3, t - 1)})

main()
