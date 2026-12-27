"""Formelkontrollen zu §3 (Quadrikfunktional, Cauchy-Matrix, Polkoeffizient)
und §6 (Ebenenschranke auf der Normkurve).  Standardbibliothek."""
import itertools
import random
from math import comb


def det_mod(M, p):
    M = [row[:] for row in M]
    n = len(M)
    det = 1
    for c in range(n):
        r = next((r for r in range(c, n) if M[r][c] % p), None)
        if r is None:
            return 0
        if r != c:
            M[c], M[r] = M[r], M[c]
            det = -det
        det = det * M[c][c] % p
        inv = pow(M[c][c], -1, p)
        for r2 in range(c + 1, n):
            f = M[r2][c] * inv % p
            for k in range(c, n):
                M[r2][k] = (M[r2][k] - f * M[c][k]) % p
    return det % p


def par3(p):
    def L(i, j):
        if i < 0 or j < 0:
            return 0
        return pow(comb(2 * i, i), -1, p) if i == j else 0
    # (2) fuer d/dx und d/dy auf allen Monomen x^a y^b mit a+b+1 <= p-2
    for a in range(p):
        for b in range(p):
            if a + b + 1 > p - 2:
                continue
            # Q d_x f - 2y f,  Q = 4xy - 1
            vx = ((4 * a - 2) * L(a, b + 1) - a * L(a - 1, b)) % p
            vy = ((4 * b - 2) * L(a + 1, b) - b * L(a, b - 1)) % p
            assert vx == 0 and vy == 0
    # A_k = L(Q^k) = (-1)^(k+1)/(2k-1), direkt aus der Binomialentwicklung
    for k in range((p - 3) // 2 + 1):
        Ak = sum(comb(k, j) * 4 ** j * (-1) ** (k - j) * L(j, j) for j in range(k + 1)) % p
        assert Ak == (-1) ** (k + 1) * pow(2 * k - 1, -1, p) % p
    # Hankel (A_{i+j}) invertierbar fuer 4s+2 < p; erstes s mit Determinante 0
    smax = -1
    for s in range(0, p):
        if 4 * s + 2 >= p:
            break
        H = [[(-1) ** (i + j + 1) * pow(2 * (i + j) - 1, -1, p) % p for j in range(s + 1)]
             for i in range(s + 1)]
        assert det_mod(H, p)
        smax = s
    # Polkoeffizient 2(alpha-beta)-3 != 0 mod p fuer |alpha-beta| <= (p-5)/2;
    # bei alpha-beta = -(p-3)/2 verschwindet er (Gradgrenze noetig)
    for a in range(-(p - 5) // 2, (p - 5) // 2 + 1):
        assert (2 * a - 3) % p
    assert (2 * (-(p - 3) // 2) - 3) % p == 0
    return smax


def norm_curve(p, trials=40):
    """§6: Zahl der Paare mit x in U_ij; verschiedene Loecher h_ij."""
    cols = [(1, t, t * t % p, pow(t, 3, p)) for t in range(p)]
    pairs = list(itertools.combinations(range(p), 2))
    def span(a, b):
        return {tuple((s * a[i] + t * b[i]) % p for i in range(4))
                for s in range(p) for t in range(p)}
    U = [span(cols[i], cols[j]) for i, j in pairs]
    hits = {}
    for u in U:
        for v in u:
            if any(v):
                hits[v] = hits.get(v, 0) + 1
    axis = {tuple(s * c[i] % p for i in range(4)) for c in cols for s in range(1, p)}
    assert all(hits[v] == p - 1 for v in axis)
    assert all(h == 1 for v, h in hits.items() if v not in axis)
    rng = random.Random(p)
    worst = None
    done = 0
    while done < trials:
        # zufaellige Ebene V = <v1, v2> mit V cap U_ij = 0 fuer alle Paare
        v1 = tuple(rng.randrange(p) for _ in range(4))
        v2 = tuple(rng.randrange(p) for _ in range(4))
        V = span(v1, v2)
        if len(V) != p * p or any(len(V & u) > 1 for u in U):
            continue
        Vl = list(V)
        a = tuple(rng.randrange(p) for _ in range(4))
        A = {tuple((a[i] + v[i]) % p for i in range(4)) for v in Vl}
        # x: einmal auf einer Achse, einmal allgemein, jeweils ausserhalb A
        for x in (tuple(rng.randrange(1, p) * c % p for c in cols[rng.randrange(p)]),
                  tuple(rng.randrange(p) for _ in range(4))):
            if x in A:
                continue
            holes = set()
            for (i, j), u in zip(pairs, U):
                if x in u:
                    continue
                cos = {tuple((x[k] + w[k]) % p for k in range(4)) for w in u}
                h = cos & A
                assert len(h) == 1
                holes |= h
            n = len(holes)
            worst = n if worst is None else min(worst, n)
        done += 1
    bound = comb(p, 2) - 2 * (p - 1)
    assert worst >= bound
    return worst, bound


for p in (11, 13, 17, 29, 43):
    fz = par3(p)
    print(f"p={p}: (2) fuer d/dx, d/dy, A_k, Hankel fuer 4s+2<p, Polkoeffizient OK; "
          f"Hankel invertierbar bis s={fz}")
for p in (7, 11, 13):
    w, b = norm_curve(p)
    print(f"p={p}: Normkurve: Achsenvektoren in p-1 Ebenen U_ij, sonst hoechstens 1; "
          f"kleinste Lochzahl in Stichproben {w} >= C(p,2)-2(p-1) = {b}")
