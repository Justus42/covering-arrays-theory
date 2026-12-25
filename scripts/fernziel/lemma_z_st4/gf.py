"""Kleine endliche Koerper GF(q), q in {3,4,5,7,8,9,11,13}: Tabellen add/mul."""
PRIMPOLY = {4: (2, 2, [1, 1]), 8: (2, 3, [1, 1, 0]), 9: (3, 2, [1, 2])}  # x^n = sum c_i x^i
def field(q):
    if q in PRIMPOLY:
        p, n, red = PRIMPOLY[q]
        els = []
        for k in range(q):
            v = []; t = k
            for _ in range(n): v.append(t % p); t //= p
            els.append(tuple(v))
        idx = {e: i for i, e in enumerate(els)}
        def padd(a, b): return tuple((x + y) % p for x, y in zip(a, b))
        def pmul(a, b):
            r = [0] * (2 * n)
            for i, x in enumerate(a):
                for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
            for d in range(2 * n - 1, n - 1, -1):
                co = r[d]; r[d] = 0
                if co:
                    for i, ci in enumerate(red): r[d - n + i] = (r[d - n + i] + co * ci) % p
            return tuple(r[:n])
        A = [[idx[padd(els[a], els[b])] for b in range(q)] for a in range(q)]
        M = [[idx[pmul(els[a], els[b])] for b in range(q)] for a in range(q)]
    else:
        A = [[(a + b) % q for b in range(q)] for a in range(q)]
        M = [[(a * b) % q for b in range(q)] for a in range(q)]
    neg = [next(b for b in range(q) if A[a][b] == 0) for a in range(q)]
    inv = [None] + [next(b for b in range(q) if M[a][b] == 1) for a in range(1, q)]
    # Koerperaxiome kurz pruefen
    for a in range(q):
        assert A[a][0] == a and M[a][1] == a
        for b in range(q):
            assert A[a][b] == A[b][a] and M[a][b] == M[b][a]
            for c in range(q):
                assert M[a][A[b][c]] == A[M[a][b]][M[a][c]]
    return A, M, neg, inv
