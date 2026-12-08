#!/usr/bin/env python3
"""Sonde GRUPPEN (Auftrag IDEEN-FERN, 08.12.2026): Gruppenfaerbungen S b S = G oberhalb der abelschen Marke q(q+1)/2.

Gruppen ohne GAP: metazyklisch Z_m x|_k Z_r ((a,b)(c,d) = (a + k^b c, b + d)); F_Q x| C_k fuer Q in {4, 8, 16} (Tafeln);
GL(2,3), SL(2,3) (Matrizen); direkte Produkte mit Z_2. Je (G, q) mit q(q+1)/2 < |G| <= q^2 - q + 1: simuliertes Abkuehlen
(Rechenkern gruppen_sonde.c), Zielfunktion f = Summe_b |G \\ S b S|. Positivkontrolle: SL(2,3), q = 7 (bekannt loesbar, M = 24);
abelsche Kontrolle: Z_21, q = 7. Jede Loesung wird in Python unabhaengig nachgeprueft; ausserdem werden an ihr die
Ungleichungen von Satz G (Konjugationsdefekt, Quadratwurzeln) ausgewertet.
Aufruf (Repo-Wurzel): python3 scripts/fernziel/fern/gruppen_sonde.py [neustarts] [zuege] > docs/fernziel/fern/gruppen_sonde.txt
"""
import itertools
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def table_from(elems, mul):
    idx = {g: i for i, g in enumerate(elems)}
    return [[idx[mul(a, b)] for b in elems] for a in elems]


def metacyclic(m, r, k):
    assert pow(k, r, m) == 1 % m
    el = [(a, b) for b in range(r) for a in range(m)]
    return table_from(el, lambda x, y: ((x[0] + pow(k, x[1], m) * y[0]) % m, (x[1] + y[1]) % r))


def gf2(e):
    """F_{2^e}: Multiplikation modulo x^2+x+1, x^3+x+1, x^4+x+1."""
    poly = {2: 0b111, 3: 0b1011, 4: 0b10011}[e]

    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a >> e & 1:
                a ^= poly
        return r
    return mul


def affine2(e, k):
    """F_Q x| C_k, Q = 2^e, C_k = Untergruppe der Ordnung k von F_Q^*."""
    Q = 1 << e
    mul = gf2(e)
    g = next(x for x in range(2, Q) if len({pw(mul, x, i) for i in range(Q - 1)}) == Q - 1) if Q > 2 else 1
    h0 = pw(mul, g, (Q - 1) // k)
    H = [pw(mul, h0, i) for i in range(k)]
    el = [(0, 1)] + [(a, h) for h in H for a in range(Q) if (a, h) != (0, 1)]
    return table_from(el, lambda x, y: (x[0] ^ mul(x[1], y[0]), mul(x[1], y[1])))


def pw(mul, x, n):
    r = 1
    for _ in range(n):
        r = mul(r, x)
    return r


def matgroup(p, det1):
    def mul(A, B):
        return ((A[0] * B[0] + A[1] * B[2]) % p, (A[0] * B[1] + A[1] * B[3]) % p,
                (A[2] * B[0] + A[3] * B[2]) % p, (A[2] * B[1] + A[3] * B[3]) % p)
    G = [m for m in itertools.product(range(p), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % p == 1 or (not det1 and (m[0] * m[3] - m[1] * m[2]) % p)]
    G.remove((1, 0, 0, 1))
    return table_from([(1, 0, 0, 1)] + G, mul)


def times2(T):
    M = len(T)
    return [[T[a % M][b % M] + M * ((a // M) ^ (b // M)) for b in range(2 * M)] for a in range(2 * M)]


def check_group(T):
    M = len(T)
    assert all(T[0][a] == a == T[a][0] for a in range(M))
    assert all(sorted(row) == list(range(M)) for row in T)
    import random
    rng = random.Random(1)
    for _ in range(2000):
        a, b, c = rng.randrange(M), rng.randrange(M), rng.randrange(M)
        assert T[T[a][b]][c] == T[a][T[b][c]]


def verify(T, S):
    M = len(T)
    return all(len({T[T[x][b]][y] for x in S for y in S}) == M for b in range(M))


def satz_g(T, S):
    """Wertet Satz G an (G, S) aus: |SS|, Konjugationsdefekte, Quadratwurzel-Schranke."""
    M, q = len(T), len(S)
    inv = [next(b for b in range(M) if T[a][b] == 0) for a in range(M)]
    Sset = set(S)
    SS = {T[x][y] for x in S for y in S}
    d1 = sum(1 for x in S for y in S if T[T[inv[y]][x]][y] not in Sset)
    d2 = sum(1 for x in S for y in S if T[T[x][y]][inv[x]] not in Sset)
    d12 = sum(1 for x in S for y in S if T[T[inv[y]][x]][y] not in Sset and T[T[x][y]][inv[x]] not in Sset)
    sq = [0] * M
    for h in range(M):
        sq[T[h][h]] += 1
    wsum = sum(sq[T[inv[a]][b]] for a in S for b in S)
    diag = len({T[inv[a]][i] for a in S for i in range(M) if T[i][i] == 0})
    return dict(SS=len(SS), d1=d1, d2=d2, d12=d12, G1=(q * q + q + d12) // 2, inv=sq[0] - 1, wsum=wsum, diag=diag, G2=(wsum + diag) // 2)


def main():
    restarts = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    moves = int(sys.argv[2]) if len(sys.argv) > 2 else 60000
    exe = os.path.join(tempfile.gettempdir(), "gruppen_sonde_bin")
    subprocess.check_call(["gcc", "-O2", "-std=c99", "-o", exe, os.path.join(HERE, "gruppen_sonde.c"), "-lm"])
    groups = [
        ("Z21 (abelsche Kontrolle)", metacyclic(21, 1, 1)), ("SL(2,3) (Positivkontrolle)", matgroup(3, True)),
        ("Z13:Z3", metacyclic(13, 3, 3)), ("D20=Z20:Z2", metacyclic(20, 2, 19)), ("Z5:Z8", metacyclic(5, 8, 2)),
        ("AGL(1,7)=Z7:Z6", metacyclic(7, 6, 3)), ("D21", metacyclic(21, 2, 20)), ("Z7:Z3 x Z2", times2(metacyclic(7, 3, 2))),
        ("Z11:Z4", metacyclic(11, 4, 10)), ("D22", metacyclic(22, 2, 21)),
        ("GL(2,3)", matgroup(3, False)), ("SL(2,3) x Z2", times2(matgroup(3, True))), ("F16:C3", affine2(4, 3)),
        ("A4 x Z2 x Z2", times2(times2(affine2(2, 3)))), ("D24", metacyclic(24, 2, 23)), ("Z3:Z16", metacyclic(3, 16, 2)),
        ("Z13:Z4", metacyclic(13, 4, 5)), ("D26", metacyclic(26, 2, 25)), ("Z9:Z6", metacyclic(9, 6, 2)), ("D27", metacyclic(27, 2, 26)),
        ("Z11:Z5", metacyclic(11, 5, 3)), ("F8:C7", affine2(3, 7)), ("D28", metacyclic(28, 2, 27)), ("Z7:Z8", metacyclic(7, 8, 6)),
        ("Z19:Z3", metacyclic(19, 3, 7)), ("Z17:Z4", metacyclic(17, 4, 4)), ("F8:C7 x Z2", None), ("F16:C5", affine2(4, 5)),
        ("Z13:Z6", metacyclic(13, 6, 4)), ("Z7:Z6 x Z2", times2(metacyclic(7, 6, 3))),
    ]
    groups = [(n, T if T is not None else times2(affine2(3, 7))) for n, T in groups]
    print("# Sonde GRUPPEN: f = Summe_b |G \\ S b S|; %d Neustarts x %d Zuege je (G, q); Seed = |G|*100 + q" % (restarts, moves))
    for name, T in groups:
        check_group(T)
        M = len(T)
        ctrl = "kontrolle" in name.lower()
        qs = [7] if ctrl else [q for q in range(4, 20) if q * (q + 1) // 2 < M <= q * q - q + 1]
        for q in qs:
            inp = "%d %d %d %d %d\n" % (M, q, restarts, moves, M * 100 + q) + "\n".join(" ".join(map(str, r)) for r in T) + "\n"
            out = subprocess.run([exe], input=inp, capture_output=True, text=True).stdout.split()
            f, S = int(out[0]), [int(x) for x in out[1:]]
            line = "G=%s |G|=%d q=%d q(q+1)/2=%d q^2-q+1=%d | bestes f=%d" % (name, M, q, q * (q + 1) // 2, q * q - q + 1, f)
            if f == 0:
                ok = verify(T, S)
                g = satz_g(T, S)
                line += " | LOESUNG S=%s Gegenprobe(Python)=%s | Satz G: |SS|=%d <= (q^2+q+delta_2)/2=%d (delta_2=%d; einseitig %d, %d); 2|G|=%d <= Summe sq + diag=%d (inv=%d)" % (
                    S, ok, g["SS"], g["G1"], g["d12"], g["d1"], g["d2"], 2 * M, g["wsum"] + g["diag"], g["inv"])
            print(line, flush=True)


if __name__ == "__main__":
    main()
