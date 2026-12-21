#!/usr/bin/env python3
"""holes2.py -- Programm 2: tiefe Loecher von Y = RS(k') auf P = PG(1,p) ohne die affinen Punkte Z (|Z| = j-1),
und Abgleich mit Lemma E (Cand(Y) = Vereinigung der D_z ohne Y, z in Z, D_z = Y + <1/(x-z)>).

Unabhaengig von mu.c: Lagrange-Interpolation (statt Kern per Gauss), Nebenklassenvertreter null auf den LETZTEN
k' Positionen (statt den ersten), stufenweises Aussieben.  w ist tiefes Loch <=> kein Codewort stimmt mit w auf
k'+1 Stellen ueberein <=> fuer jede (k'+1)-Menge S trifft das Interpolationspolynom (Grad <= k'-1) durch die ersten
k' Punkte von S den letzten Punkt nicht.
Aufruf: python3 holes2.py p kprime nmiss
"""
import sys, itertools, time
import numpy as np

def rank_mod(A, p):
    A = [list(r) for r in A]; rk = 0; ncol = len(A[0])
    for c in range(ncol):
        pr = next((r for r in range(rk, len(A)) if A[r][c] % p), None)
        if pr is None: continue
        A[rk], A[pr] = A[pr], A[rk]
        iv = pow(A[rk][c], p - 2, p); A[rk] = [x * iv % p for x in A[rk]]
        for r in range(len(A)):
            if r != rk and A[r][c] % p:
                f = A[r][c]; A[r] = [(x - f * y) % p for x, y in zip(A[r], A[rk])]
        rk += 1
    return rk

def main():
    p, k, nmiss = map(int, sys.argv[1:4])
    Z = list(range(p - nmiss, p))
    pts = [x for x in range(p) if x not in Z] + ['oo']
    n = len(pts)
    inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]
    # Funktional fuer S = (s_1..s_k, s_{k+1}): w(s_{k+1}) - Interpolation(s_1..s_k)(s_{k+1}), bzw. mit oo als
    # Koordinate des x^{k-1}-Koeffizienten.  Lagrange: f(y) = sum_i w_i prod_{j != i} (y - x_j)/(x_i - x_j).
    rows = []
    for S in itertools.combinations(range(n), k + 1):
        vec = [0] * n
        aff = [i for i in S if pts[i] != 'oo']
        if len(aff) == k + 1:
            last = aff[-1]; base = aff[:-1]; y = pts[last]
            vec[last] = 1
            for i in base:
                num, den = 1, 1
                for jj in base:
                    if jj != i: num = num * (y - pts[jj]) % p; den = den * (pts[i] - pts[jj]) % p
                vec[i] = (-num * inv[den]) % p
        else:   # S enthaelt oo: k affine Punkte, Leitkoeffizient des Interpolationspolynoms = w(oo)
            ioo = n - 1; vec[ioo] = 1
            for i in aff:
                den = 1
                for jj in aff:
                    if jj != i: den = den * (pts[i] - pts[jj]) % p
                vec[i] = (-inv[den]) % p
        rows.append(vec)
    M = np.array(rows, dtype=np.float64).T          # n x NS
    free = list(range(n - k))                       # Vertreter: null auf den letzten k Positionen
    f = len(free)
    T0 = time.time(); holes = []; total = 0
    for lead in range(f):
        tail = f - 1 - lead; v = min(tail, 6); outer = tail - v
        inner = np.array(list(itertools.product(range(p), repeat=v)), dtype=np.float64).reshape(-1, v) if v else np.zeros((1, 0))
        for pre in itertools.product(range(p), repeat=outer):
            W = np.zeros((inner.shape[0], n)); W[:, lead] = 1
            for q, val in enumerate(pre): W[:, lead + 1 + q] = val
            if v: W[:, lead + 1 + outer: lead + 1 + outer + v] = inner
            total += W.shape[0]
            alive = W
            for a in range(0, M.shape[1], 24):          # stufenweises Aussieben
                Y = np.fmod(alive @ M[:, a:a + 24], p)
                alive = alive[(Y != 0).all(axis=1)]
                if alive.shape[0] == 0: break
            holes.extend(alive.astype(int).tolist())
    # Lemma E: jedes tiefe Loch liegt in genau einem D_z
    G = [[(pow(x, r, p) if x != 'oo' else int(r == k - 1)) for x in pts] for r in range(k)]
    perz = {z: 0 for z in Z}
    for w in holes:
        hit = [z for z in Z if rank_mod(G + [[inv[(x - z) % p] if x != 'oo' else 0 for x in pts], w], p) == k + 1]
        assert len(hit) == 1, (w, hit)
        perz[hit[0]] += 1
    print(f"holes2.py p={p} k'={k} |Z|={nmiss}: Y = RS auf {n} Punkten, {M.shape[1]} ({k+1})-Mengen, "
          f"normierte Vertreter {total} (erwartet {(p**(n-k)-1)//(p-1)}), tiefe Loecher (projektiv) {len(holes)}, "
          f"je z in D_z: {perz}")
    print(f"  Laufzeit {time.time()-T0:.0f} s", file=sys.stderr)
    print(f"  Lemma E: Cand(Y) hat {len(holes)*(p-1)*p**k} Woerter = (j-1)(p-1)p^k' = {nmiss*(p-1)*p**k}: "
          f"{'gleich' if len(holes) == nmiss else 'VERSCHIEDEN'}")

main()
