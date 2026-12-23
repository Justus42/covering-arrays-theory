"""Lineare Algebra der Kreuzung, R3_TQ_ZT_RANG8_CODEX.md §5 und R3_TQ_ZT_AUSREISSER_CODEX.md §3.

(a) Dualer Schlussschritt, vollstaendig: a1, a2 feste 3-Raeume (= A_i^perp) mit
    Schnittdimension 0, 1, 2; u laeuft ueber ALLE 3-Raeume von F_p^d.
    Behauptung: dim(u n a_i) >= 2 fuer i = 1, 2  ==>
      Schnitt 0: unmoeglich;  Schnitt 1: u in a1 + a2;  Schnitt 2: u in a1 + a2 oder a1 n a2 in u.
(b) Zweiter Durchgang mit K in A_1 (Ausreisser §3): versagen alle drei Tests, so gilt
    dim(U n A_2) >= d - 4 fuer den festen Raum A_2 in P = K + <c_1, c_2, c_3> mit c_1 in A_2;
    vollstaendig ueber alle U der Kodimension drei.
(c) Lochabsorption und Ereignis "x - c mod U in Gerade": Stichproben.
Python 3, keine Zusatzpakete.
"""
import random
from itertools import product, combinations


def rank(rows, p):
    m = [list(r) for r in rows]
    if not m:
        return 0
    n = len(m[0])
    r = 0
    for col in range(n):
        piv = next((i for i in range(r, len(m)) if m[i][col] % p), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = pow(m[r][col], p - 2, p)
        m[r] = [(x * inv) % p for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][col] % p:
                f = m[i][col]
                m[i] = [(a - f * b) % p for a, b in zip(m[i], m[r])]
        r += 1
        if r == len(m):
            break
    return r


def subspaces(d, k, p):
    """Alle k-dim. Unterraeume von F_p^d als RREF-Basen."""
    for piv in combinations(range(d), k):
        free = [(i, j) for i in range(k) for j in range(d) if j > piv[i] and j not in piv]
        for vals in product(range(p), repeat=len(free)):
            rows = [[0] * d for _ in range(k)]
            for i in range(k):
                rows[i][piv[i]] = 1
            for (i, j), v in zip(free, vals):
                rows[i][j] = v
            yield [tuple(r) for r in rows]


def e(d, *idx):
    return [tuple(1 if j == i else 0 for j in range(d)) for i in idx]


def dim_cap(a, b, p):
    return rank(a, p) + rank(b, p) - rank(a + b, p)


def dual_check(d, p):
    a1 = e(d, 0, 1, 2)
    cases = {2: e(d, 0, 1, 3), 1: e(d, 0, 3, 4), 0: e(d, 3, 4, 5)}
    out = {}
    total = 0
    for u in subspaces(d, 3, p):
        total += 1
        for s, a2 in cases.items():
            if dim_cap(u, a1, p) >= 2 and dim_cap(u, a2, p) >= 2:
                in_sum = rank(u + a1 + a2, p) == rank(a1 + a2, p)
                cap = [x for x in a1 if x in a2]  # a1 n a2 wird von gemeinsamen e_i aufgespannt
                contains_cap = rank(u + cap, p) == 3
                if s == 0:
                    raise AssertionError("Schnitt 0 mit Mitglied")
                if s == 1:
                    assert in_sum, (d, p, u)
                    key = (s, "u in a1+a2")
                else:
                    assert in_sum or contains_cap, (d, p, u)
                    key = (s, "u in a1+a2" if in_sum else "a1 n a2 in u")
                    if in_sum and contains_cap:
                        key = (s, "beides")
                out[key] = out.get(key, 0) + 1
    return total, out


print("(a) dualer Schlussschritt, alle 3-Raeume u")
for d, p in ((6, 2), (7, 2), (6, 3)):
    total, out = dual_check(d, p)
    print(f"  F_{p}^{d}: {total} Raeume u; Mitglieder je Fall: {dict(sorted(out.items()))}; Schnitt 0: keine")


def null_space(rows, d, p):
    """Basis von {x : <r, x> = 0 fuer alle r}."""
    # ueber RREF der Zeilen
    m = [list(r) for r in rows]
    piv = []
    r = 0
    for col in range(d):
        pr = next((i for i in range(r, len(m)) if m[i][col] % p), None)
        if pr is None:
            continue
        m[r], m[pr] = m[pr], m[r]
        inv = pow(m[r][col], p - 2, p)
        m[r] = [(x * inv) % p for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][col] % p:
                f = m[i][col]
                m[i] = [(a - f * b) % p for a, b in zip(m[i], m[r])]
        piv.append(col)
        r += 1
    basis = []
    for fc in [c for c in range(d) if c not in piv]:
        v = [0] * d
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-m[i][fc]) % p
        basis.append(tuple(v))
    return basis


def second_pass_check(d, p, kdim):
    # A_1 = <e_0..e_{d-4}> (Kodim. 3), K = <e_0..e_{kdim-1}> in A_1, x_0 = 0,
    # c_j = e_{d-3}, e_{d-2}, e_{d-1} (Basis modulo A_1).
    A1 = e(d, *range(d - 3))
    K = e(d, *range(kdim))
    c = e(d, d - 3, d - 2, d - 1)
    P = K + c
    assert rank(P, p) == kdim + 3 and kdim + 3 >= d - 3
    # A_2: (d-3)-Raum in P mit c_1 in A_2
    A2 = ([c[0]] + K + c[1:])[:d - 3]
    assert rank(A2, p) == d - 3 and rank(A2 + A1, p) > d - 3  # A_2 != A_1
    for x in A2:
        assert rank(P + [x], p) == rank(P, p)               # A_2 in P
    hits = 0
    total = 0
    for ud in subspaces(d, 3, p):            # U = ud^perp, Kodimension 3
        U = null_space(ud, d, p)
        total += 1
        dU = rank(U, p)
        dKU = rank(K + U, p)
        if dKU == dU:                          # K in U: von 16L ausgeschlossen
            continue
        # Test j versagt <=> Bilddimension von K ist 1 und c_j in K + U
        fails = dKU == dU + 1 and all(rank(K + U + [cj], p) == dKU for cj in c)
        if fails:
            hits += 1
            assert dim_cap(U, A2, p) >= d - 4
    return total, hits


print("(b) zweiter Durchgang mit K in A_1")
for d, p in ((6, 2), (7, 2), (6, 3)):
    for kdim in (1, 2):
        total, hits = second_pass_check(d, p, kdim)
        print(f"  F_{p}^{d}, dim K = {kdim}: {total} Raeume U, davon {hits} mit drei Fehlschlaegen; "
              f"dort stets dim(U n A_2) >= d-4")

print("(c) Lochabsorption und Geradenereignis, Stichproben")
rng = random.Random(20261223)


def rand_subspace(d, k, p):
    while True:
        rows = [tuple(rng.randrange(p) for _ in range(d)) for _ in range(k)]
        if rank(rows, p) == k:
            return rows


def in_span(x, rows, p):
    return rank(rows + [x], p) == rank(rows, p)


def sub(x, y, p):
    return tuple((a - b) % p for a, b in zip(x, y))


def add(x, y, p):
    return tuple((a + b) % p for a, b in zip(x, y))


def scal(t, x, p):
    return tuple((t * a) % p for a in x)


n_abs = n_ev = 0
for d, p in ((5, 3), (6, 2), (5, 5)):
    for _ in range(3000):
        U = rand_subspace(d, d - 3, p)
        v = U[0]
        x = tuple(rng.randrange(p) for _ in range(d))
        y = tuple(rng.randrange(p) for _ in range(d))
        if in_span(sub(y, x, p), U, p):
            continue
        w = tuple(rng.randrange(p) for _ in range(d))
        if not any(w):
            continue
        # direkt: alle Punkte y + t v in x + U + <w> ?
        Uw = U + [w]
        direct = all(in_span(sub(add(y, scal(t, v, p), p), x, p), Uw, p) for t in range(p))
        # Text: w mod U liegt in der Geraden <y - x mod U> (und w nicht in U)
        crit = (not in_span(w, U, p)) and in_span(w, U + [sub(y, x, p)], p)
        assert direct == crit
        n_abs += 1
    # Geradenereignis (Ausreisser §3, zweite Bedingung): fuer K mit Bilddimension >= 2
    # oder c ausserhalb x0 + K + U ist {x in x0 + K : x - c mod U in Gerade} echt oder leer.
    for _ in range(600):
        U = rand_subspace(d, d - 3, p)
        kd = rng.randrange(1, d)
        K = rand_subspace(d, kd, p)
        if rank(K + U, p) == rank(U, p):
            continue
        x0 = tuple(rng.randrange(p) for _ in range(d))
        cpt = tuple(rng.randrange(p) for _ in range(d))
        img = rank(K + U, p) - rank(U, p)
        outside = not in_span(sub(cpt, x0, p), K + U, p)
        if not (img >= 2 or outside):
            continue
        g = tuple(rng.randrange(p) for _ in range(d))
        if in_span(g, U, p):
            continue
        Ug = U + [g]
        flat = set()
        for coef in product(range(p), repeat=kd):
            pt = x0
            for t, b in zip(coef, K):
                pt = add(pt, scal(t, b, p), p)
            flat.add(pt)
        hit = [pt for pt in flat if in_span(sub(pt, cpt, p), Ug, p)]
        assert len(hit) < len(flat)
        n_ev += 1
print(f"  {n_abs} Absorptionsfaelle: Kriterium des Texts == direkte Pruefung")
print(f"  {n_ev} Geradenereignisse: Urbild in x0 + K stets echt oder leer")
print("Ende geometrie.py")
