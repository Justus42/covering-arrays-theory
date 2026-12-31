#!/usr/bin/env python3
"""Gegenlese Opus: kleine literale Kontrollen zu Satz MP, Zellkapazitaet und KP49-Zaehlung.
Nur Standardbibliothek, deterministisch (fester Seed)."""
import itertools, random, sys

def mats(p):
    return [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p)]
def mul(p, x, y):
    a, b, c, d = x; e, f, g, h = y
    return ((a*e+b*g) % p, (a*f+b*h) % p, (c*e+d*g) % p, (c*f+d*h) % p)
def det(p, x): return (x[0]*x[3]-x[1]*x[2]) % p
def inv(p, x):
    t = pow(det(p, x), p-2, p); a, b, c, d = x
    return (d*t % p, -b*t % p, -c*t % p, a*t % p)
def nonsq(p): return next(x for x in range(2, p) if pow(x, (p-1)//2, p) == p-1)

def mp_literal(p, trials, rng):
    """Satz MP literal: V/L_b = L_a (+) L_i, Koerperoperator diag(Ta,Ti) mit Ta^2=Ti^2=N.
    Loese T-invariante Graphen {(Ax,x)} durch Durchprobieren aller Matrizen; ebenso fuer V/L_a.
    Vergleiche: induzierter Koerper auf V/(L_a+L_b) (=Block auf L_i) und Groesse der Steigungsmenge."""
    N = nonsq(p); M = mats(p); GL = [x for x in M if det(p, x)]
    roots = [x for x in GL if mul(p, x, x) == (N, 0, 0, N)]
    field = lambda T: frozenset(((u+v*T[0]) % p, v*T[1] % p, v*T[2] % p, (u+v*T[3]) % p) for u in range(p) for v in range(p))
    seen = {0: 0, 1: 0}
    for t in range(trials):
        Ta, Ti_b, Tb, Ti_a = (rng.choice(roots) for _ in range(4))
        if t % 4 == 0: Ti_a = Ti_b          # erzwungen kompatibel (gleicher Koerper auf L_i)
        As = [A for A in GL if mul(p, A, Ti_b) == mul(p, Ta, A)]   # Graphen in R_b
        Bs = [B for B in GL if mul(p, B, Ti_a) == mul(p, Tb, B)]   # Graphen in R_a
        assert len(As) == p*p-1 and len(Bs) == p*p-1
        Kb, Ka = field(Ti_b), field(Ti_a)                         # induzierte Koerper auf dem Doppelquotienten
        A0 = As[0]; assert {mul(p, inv(p, A0), A) for A in As} == Kb - {(0, 0, 0, 0)}
        B0 = Bs[0]; assert {mul(p, inv(p, B0), B) for B in Bs} == Ka - {(0, 0, 0, 0)}
        Q = {mul(p, B, inv(p, A)) for A in As for B in Bs}
        comp = int(Ka == Kb)
        assert len(Q) == (p*p-1 if comp else (p-1)*(p+1)**2)
        # eindeutige projektive Richtung von A und B je Steigung (Darstellungszahl p-1 bzw. bei Kompatibilitaet q-1)
        cnt = {}
        for A in As:
            for B in Bs:
                s = mul(p, B, inv(p, A)); cnt[s] = cnt.get(s, 0)+1
        assert set(cnt.values()) == ({p*p-1} if comp else {p-1})
        seen[comp] += 1
    return seen

def no_orthomorphism(p):
    """Zellkapazitaet p-2: keine Bijektion s von F_p* mit x -> s(x)/x bijektiv."""
    U = list(range(1, p)); n = 0
    for s in itertools.permutations(U):
        if len({s[i]*pow(U[i], p-2, p) % p for i in range(p-1)}) == p-1: n += 1
    return n

def main():
    rng = random.Random(20261231)
    for p in (5, 7):
        r = mp_literal(p, 40, rng)
        print(f"MP literal p {p}: incompatible trials {r[0]} (|Q|=(p-1)(p+1)^2, Darstellungen p-1), compatible trials {r[1]} (|Q|=q-1)")
        print(f"cell capacity p {p}: orthomorphisms of F_p* = {no_orthomorphism(p)} -> at most p-2 per cell")
    p, q = 7, 49; d = 2*(p+1)
    common = (q-2) - 2*d
    pairs = q*(q-1)//2 - q*d
    print(f"KP49 count: d <= {d}, common good >= {common}, additional >= {common-1}, mutually good pairs >= {pairs}")
    # p=5-Nebenrechnung in Par. 5: b(q-d-b) <= q-b mit q=25,d=6 und b>=13
    bs = [b for b in range(13, 26) if b*(25-6-b) <= 25-b]
    print(f"p=5 side remark: admissible b in [13,25] under b(19-b)<=25-b: {bs}")
main()
