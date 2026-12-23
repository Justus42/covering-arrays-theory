#!/usr/bin/env python3
"""Gegenprobe zu konsistenz.cpp: Algorithmus 1 der Notiz 000141 woertlich, im Primalraum.

Unbekannte mu_U(y) fuer |U| <= k und y in Z_U (Traegerbedingung (2) durch Weglassen der Fehler);
Gleichungen (1) fuer |U| < k, alle y in D^U, v nicht in U. Basis N des Loesungsraums des homogenen
Systems (1)+(2) mod p; (T, z) ist genau dann fixierbar (3), wenn e_z im Spaltenraum der auf die
Koordinaten von T eingeschraenkten Basis liegt. Kein Polynomraum, kein Lemma "global", keine Symmetrie.
Gleichzeitiges Streichen je Runde, bis zum Fixpunkt. Vergleich mit konsistenz --dump (beide Modi).

Instanzen: kleine Zufallsgraphen und Spezialfaelle, d = 2, 3, 4, k = 2, 3.
"""
import itertools, random, subprocess, sys, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "konsistenz")


def nullspace_mod(A, p):
    """Basis des Kerns von A (m x N) ueber F_p, als Matrix N x r."""
    A = A.copy() % p
    m, N = A.shape
    piv_cols = []
    r = 0
    for c in range(N):
        if r == m: break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0: continue
        i = r + nz[0]
        if i != r: A[[r, i]] = A[[i, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        col = A[:, c].copy(); col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr):
            A[nzr] = (A[nzr] - np.outer(col[nzr], A[r])) % p
        piv_cols.append(c); r += 1
    free = [c for c in range(N) if c not in set(piv_cols)]
    B = np.zeros((N, len(free)), dtype=np.int64)
    for j, f in enumerate(free):
        B[f, j] = 1
        for i, c in enumerate(piv_cols):
            B[c, j] = (-A[i, f]) % p
    return B


def rank_mod(M, p):
    M = M.copy() % p
    m, N = M.shape
    r = 0
    for c in range(N):
        if r == m: break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        i = r + nz[0]
        if i != r: M[[r, i]] = M[[i, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = (M[r] * inv) % p
        col = M[:, c].copy(); col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr): M[nzr] = (M[nzr] - np.outer(col[nzr], M[r])) % p
        r += 1
    return r


def run_direct(n, d, edges, k, primes):
    E = set(map(frozenset, edges))
    sets = [U for s in range(k + 1) for U in itertools.combinations(range(n), s)]
    Z = {}
    for U in sets:
        Z[U] = set(y for y in itertools.product(range(d), repeat=len(U))
                   if not any(y[i] == y[j] and frozenset((U[i], U[j])) in E
                              for i in range(len(U)) for j in range(i + 1, len(U))))
    while True:
        idx = {}
        for U in sets:
            for y in sorted(Z[U]): idx[(U, y)] = len(idx)
        rows = []
        for U in sets:
            if len(U) >= k: continue
            for y in itertools.product(range(d), repeat=len(U)):
                for v in range(n):
                    if v in U: continue
                    W = tuple(sorted(U + (v,))); pos = W.index(v)
                    row = {}
                    for a in range(d):
                        yy = y[:pos] + (a,) + y[pos:]
                        if (W, yy) in idx: row[idx[(W, yy)]] = row.get(idx[(W, yy)], 0) + 1
                    if (U, y) in idx: row[idx[(U, y)]] = row.get(idx[(U, y)], 0) - 1
                    if row: rows.append(row)
        A = np.zeros((len(rows), len(idx)), dtype=np.int64)
        for i, r in enumerate(rows):
            for j, c in r.items(): A[i, j] = c
        dele = set()
        for p in primes:
            Nb = nullspace_mod(A, p)
            for U in sets:
                ys = sorted(Z[U])
                if not ys: continue
                P = np.array([Nb[idx[(U, y)]] for y in ys], dtype=np.int64).reshape(len(ys), Nb.shape[1])
                rP = rank_mod(P, p)
                for t, y in enumerate(ys):
                    e = np.zeros((len(ys), 1), dtype=np.int64); e[t, 0] = 1
                    if rank_mod(np.hstack([P, e]), p) != rP:
                        dele.add((U, y))
        if not dele: break
        for (U, y) in dele: Z[U].discard(y)
        if not Z[()]: break
    return {(U, y) for U in sets for y in Z[U]}


def run_cpp(path, k, primes, nosym):
    dump = path + ".dump"
    cmd = [BIN, path, str(k), ",".join(map(str, primes)), "--dump", dump] + (["--nosym"] if nosym else [])
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    res = set()
    for line in open(dump):
        parts = line.split()
        s = int(parts[0])
        U = tuple(int(x.split(":")[0]) for x in parts[1:])
        y = tuple(int(x.split(":")[1]) for x in parts[1:])
        res.add((U, y))
    os.remove(dump)
    return res, out


def graph_auts(n, edges):
    adj = [[False] * n for _ in range(n)]
    for a, b in edges: adj[a][b] = adj[b][a] = True
    res = []
    img = [-1] * n; used = [False] * n
    def rec(i):
        if len(res) > 200: return
        if i == n: res.append(tuple(img)); return
        for c in range(n):
            if used[c]: continue
            if all(adj[i][j] == adj[c][img[j]] for j in range(i)):
                img[i] = c; used[c] = True; rec(i + 1); used[c] = False
    rec(0)
    return res


def write_inst(path, n, d, edges, gens):
    with open(path, "w") as fh:
        fh.write("# gegenprobe\n%d %d %d %d\n" % (n, d, len(edges), len(gens)))
        for a, b in edges: fh.write("%d %d\n" % (a, b))
        for g in gens: fh.write(" ".join(map(str, g)) + "\n")


def main():
    rnd = random.Random(141)
    cases = []
    cases.append(("C5, d=2", 5, 2, [(i, (i + 1) % 5) for i in range(5)]))
    cases.append(("C7, d=2", 7, 2, [(i, (i + 1) % 7) for i in range(7)]))
    cases.append(("K4, d=3", 4, 3, list(itertools.combinations(range(4), 2))))
    cases.append(("K5, d=4", 5, 4, list(itertools.combinations(range(5), 2))))
    cases.append(("Rad W5 (ungerades Rad), d=3", 6, 3, [(i, (i + 1) % 5) for i in range(5)] + [(i, 5) for i in range(5)]))
    cases.append(("K_{2,2,2} (Oktaeder), d=3", 6, 3, [e for e in itertools.combinations(range(6), 2) if e[1] - e[0] != 3]))
    for t in range(4):
        n = 6; d = 4
        E = [e for e in itertools.combinations(range(n), 2) if rnd.random() < 0.7]
        cases.append(("Zufall d=4 %d (n=%d, %d Kanten)" % (t, n, len(E)), n, d, E))
    for t in range(8):
        n = rnd.choice([5, 6, 7]); d = rnd.choice([2, 3])
        pr = 0.35 if d == 2 else 0.55
        E = [e for e in itertools.combinations(range(n), 2) if rnd.random() < pr]
        cases.append(("Zufall %d (n=%d, d=%d, %d Kanten)" % (t, n, d, len(E)), n, d, E))
    tmp = os.path.join(HERE, "inst", "_gegenprobe.txt")
    allok = True
    for name, n, d, E in cases:
        pr_all = [p for p in (2, 3) if p <= d]
        for k, primes in [(2, pr_all), (3, pr_all), (3, [2]), (3, [3])]:
            ref = run_direct(n, d, E, k, primes)
            gens = []
            auts = graph_auts(n, E)
            gens = [g for g in auts[1:6]]
            write_inst(tmp, n, d, E, gens)
            a, outa = run_cpp(tmp, k, primes, nosym=True)
            b, outb = run_cpp(tmp, k, primes, nosym=False)
            verdict = [l for l in outa.splitlines() if l.startswith("ERGEBNIS")][0].split(":")[1].split(" nach")[0].strip()
            ok = (a == ref and b == ref)
            allok &= ok
            print("%-42s k=%d p=%s: direkt %5d uebrig, konsistenz %5d/%5d (ohne/mit Symmetrie) -> %s | %s"
                  % (name, k, ",".join(map(str, primes)), len(ref), len(a), len(b), "gleich" if ok else "ABWEICHUNG", verdict))
    os.remove(tmp)
    print("Gegenprobe:", "alle Faelle gleich" if allok else "ABWEICHUNGEN")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()
