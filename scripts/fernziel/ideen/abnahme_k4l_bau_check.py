"""Erste eigene Prüfung zweier Lieferungen (Prüfer: Claude, Orchestrator R3/R4, 09.12.2026).

A) ChatGPT KORANG4-BAU: die sechs (Lambda, W) aus der Rohausgabe (Anhang B) mit eigener
   Arithmetik und eigenem Nebenklassen-Test nachprüfen; L, #W, delta, Stabilisator.
B) Fable K4L: Bilanz K4' an W34 (q = 5, F0): X2 = sum_{i<j} sum_F m_F(m_F-1), E1, und
   Ungleichung q^2(q-1) + (q^2+q-1) d <= J d(d+1) -> kleinstes d je q.
Aufruf: python3 -I abnahme_k4l_bau_check.py <R3_TQ_KORANG4_BAU_CHATGPT.md>
Körper (wie im Auftrag): F_p; F_4 = F_2[x]/(x^2+x+1); F_8 = F_2[x]/(x^3+x+1); F_9 = F_3[x]/(x^2+1);
Element = sum c_i p^i.
"""
import itertools
import re
import sys
from collections import Counter

MODS = {4: (2, [1, 1, 1]), 8: (2, [1, 1, 0, 1]), 9: (3, [1, 0, 1])}  # Koeff. aufsteigend, monisch


def field(q):
    if q in (2, 3, 5, 7):
        return (lambda a, b: (a + b) % q), (lambda a, b: (a * b) % q)
    p, mod = MODS[q]
    m = len(mod) - 1

    def dig(x):
        return [(x // p ** i) % p for i in range(m)]

    def pack(c):
        return sum((v % p) * p ** i for i, v in enumerate(c))

    def add(a, b):
        return pack([x + y for x, y in zip(dig(a), dig(b))])

    def mul(a, b):
        t = [0] * (2 * m - 1)
        for i, x in enumerate(dig(a)):
            for j, y in enumerate(dig(b)):
                t[i + j] += x * y
        for k in range(2 * m - 2, m - 1, -1):
            c = t[k] % p
            if c:
                for i in range(m + 1):
                    t[k - m + i] -= c * mod[i]
        return pack(t[:m])

    A = [[add(a, b) for b in range(q)] for a in range(q)]
    B = [[mul(a, b) for b in range(q)] for a in range(q)]
    # Selbsttest: Körperaxiome
    for x in range(1, q):
        assert sum(1 for y in range(q) if B[x][y] == 1) == 1
    for x, y, z in itertools.product(range(q), repeat=3):
        assert B[x][A[y][z]] == A[B[x][y]][B[x][z]]
    return (lambda a, b: A[a][b]), (lambda a, b: B[a][b])


def setup(q):
    add, mul = field(q)
    vadd = lambda u, v: tuple(add(a, b) for a, b in zip(u, v))
    smul = lambda c, v: tuple(mul(c, a) for a in v)
    return vadd, smul


def planes_of(q, lams, vadd, smul):
    out = {}
    for i, j in itertools.combinations(range(len(lams)), 2):
        U = frozenset(vadd(smul(s, lams[i]), smul(t, lams[j])) for s in range(q) for t in range(q))
        out.setdefault(U, []).append((i, j))
    return out


def coset_counts(q, W, U, vadd):
    cnt = Counter(min(vadd(w, u) for u in U) for w in W)
    return cnt


def check(q, lams, W):
    vadd, smul = setup(q)
    P = planes_of(q, lams, vadd, smul)
    dep = sum(1 for U in P if len(U) < q * q)
    missing = 0
    for U in P:
        missing += q ** 4 // len(U) - len(coset_counts(q, W, U, vadd))
    # Translationsstabilisator
    Ws = set(W)
    w0 = min(Ws)
    stab = 0
    for w in Ws:
        # v = w - w0: finde v mit w0 + v = w
        v = next(v for v in itertools.product(range(q), repeat=4) if vadd(w0, v) == w)
        if all(vadd(x, v) in Ws for x in Ws):
            stab += 1
    return len(P), dep, missing, stab


def parse_bau(path):
    txt = open(path).read()
    raw = txt.split("## Anhang B")[1]
    rows = re.findall(r"^(\d) \| (.+?) \| (\d+) \| (\d+) \| (\d+) \|.*\n  Lambda = (.+)\n  W = (.+)$", raw, re.M)
    out = []
    for q, tag, L, nW, d, lam, W in rows:
        q = int(q)
        dec = lambda s: tuple(int(c) for c in s)
        out.append((q, tag, int(L), int(nW), int(d), [dec(s) for s in lam.split()], [dec(s) for s in W.split()]))
    return out


def main():
    print("== A) ChatGPT KORANG4-BAU, eigene Nachprüfung")
    print("q | Bau | L geliefert/eigen | #W geliefert/eigen | delta | abh. Paare | fehlende Nebenklassen | Stabilisator")
    for q, tag, L, nW, d, lams, W in parse_bau(sys.argv[1]):
        Le, dep, miss, stab = check(q, lams, W)
        print(f"{q} | {tag} | {L}/{Le} | {nW}/{len(set(W))} | {len(set(W)) - q*q} | {dep} | {miss} | {stab}")
    print("== B) Fable K4': Bilanz an W34 (q = 5, F0)")
    q = 5
    F0 = [(4, 2, 0, 0), (3, 3, 0, 0), (2, 4, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    W34 = [tuple(int(c) for c in t) for t in (
        "0000 0023 0042 0113 0201 0344 0430 1010 1043 1111 1204 1334 1420 1442 2041 2104 2231 "
        "2322 2340 2413 3014 3133 3202 3221 3240 3313 3401 4032 4120 4142 4203 4212 4301 4424").split()]
    vadd, smul = setup(q)
    X2 = 0
    for i, j in itertools.combinations(range(7), 2):
        U = frozenset(vadd(smul(s, F0[i]), smul(t, F0[j])) for s in range(q) for t in range(q))
        X2 += sum(m * (m - 1) for m in coset_counts(q, W34, U, vadd).values())
    E1 = 0
    for l in F0:
        Lline = frozenset(smul(s, l) for s in range(q))
        E1 += len(W34) - len({min(vadd(w, u) for u in Lline) for w in W34})
    d = len(W34) - q * q
    # h(x) = #{i : x in W + L_i}
    D = [set(vadd(w, smul(s, l)) for w in W34 for s in range(q)) for l in F0]
    Ws = set(W34)
    extra = sum(((h := sum(x in Di for Di in D)) - 1) * (h - 2) // 2
                for x in itertools.product(range(q), repeat=4) if x not in Ws)
    rhs = q * q * (q - 1) + (q * q + q - 1) * d + E1 + extra
    print(f"X2 = {X2}, E1 = {E1}, delta = {d}, sum C(h-1,2) = {extra}, rechte Seite = {rhs}, Gleichheit: {X2 == rhs}")
    print("Kleinstes delta nach K4 / K4':")
    for q in (3, 4, 5, 7, 8, 9):
        J = (q + 2) * (q + 1) // 2
        k4 = next(d for d in range(1, 999) if q*q*(q-1) <= (q+1)*d + J*d*(d+1))
        k4p = next(d for d in range(1, 999) if q*q*(q-1) + (q*q+q-1)*d <= J*d*(d+1))
        print(f"  q = {q}: K4 {k4}, K4' {k4p}")


if __name__ == "__main__":
    main()


def zeugen():
    """Nachtrag: Zeugen aus der ChatGPT-Gegenlese (q = 3) und W35 nachprüfen."""
    print("== C) Zeugen der Gegenlese")
    fa3 = [(1, t, 0, 0) for t in range(3)] + [(0, 0, 1, 0), (0, 0, 0, 1)]
    fb3 = [(1, 0, 0, 0), (1, 2, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 1, 1)]
    dec = lambda s: [tuple(int(c) for c in t) for t in s.split()]
    cases = [
        ("FA q=3, 12", 3, fa3, dec("0000 0100 0202 1011 1020 1101 1120 1221 2012 2112 2210 2222")),
        ("FB1 q=3, 11", 3, fb3, dec("0000 0101 0120 0202 0210 1012 1122 1221 2021 2112 2211")),
    ]
    for name, q, lams, W in cases:
        vadd, smul = setup(q)
        P = planes_of(q, lams, vadd, smul)
        hist = Counter()
        miss = 0
        for U in P:
            for _ in range(len(P[U])):  # je Paar zählen
                c = coset_counts(q, W, U, vadd)
                miss += q ** 4 // len(U) - len(c)
                hist.update(c.values())
        d = len(W) - q * q
        J = len(lams) * (len(lams) - 1) // 2
        X2 = sum(m * (m - 1) * k for m, k in hist.items())
        print(f"{name}: delta {d}, fehlend {miss}, Belegung je Paar {dict(sorted(hist.items()))}, "
              f"X2 {X2}, Mittel ||mu||^2 = {(X2 - J*d)}/{J}, Fable-Behauptung 2q+delta = {2*q+d}")


if __name__ == "__main__":
    zeugen()
