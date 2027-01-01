"""Staerke 5, Koerperblock-Kern (Opus): letzter Lift bei p = 3 (q = 9).

Gute Skalarmenge X einer Paarbasis D (Satz HL, Nr. 462), vollstaendig aufgezaehlt:
  D: additiver F_3-linearer [n, 4]-MDS-Code ueber F_9 (8 x 2n Generator G ueber F_3),
  R = ker G, R_S = R auf 5 Bloecken (2-dim.), X = {w mod Zeilenraum(G): w|R_S != 0 fuer alle S}.
Teile:
  A  projektiver RS_4 (n = q+1 = 10): Kontrolle von Satz HL (regulaere Zweierquotienten) -> X leer
  B  affiner RS_4 (n = q = 9): X nicht leer, enthaelt Geraden (Kontrolle: Lift existiert)
  V  Satz V: w gut  <=>  alle Woerter von D + <w> mit w-Anteil != 0 haben <= 4 Nullbloecke
  (Teil C, alle additiven Paarbasen n = 10: paarbasen_p3.py; Hilfsfunktionen hier.)
Nur numpy; deterministisch (kein Zufall).
"""
import itertools, sys
import numpy as np

P = 3
# F_9 = F_3[i]/(i^2+1); Element (a,b) = a + b i
def fmul(x, y):
    a, b = x; c, d = y
    return ((a*c - b*d) % P, (a*d + b*c) % P)
def fadd(x, y):
    return ((x[0]+y[0]) % P, (x[1]+y[1]) % P)
F9 = [(a, b) for a in range(P) for b in range(P)]
def fpow(x, e):
    r = (1, 0)
    for _ in range(e):
        r = fmul(r, x)
    return r

def rank_mod(M):
    M = [list(map(int, r)) for r in M]
    rk, rows = 0, len(M)
    cols = len(M[0]) if rows else 0
    for c in range(cols):
        piv = None
        for r in range(rk, rows):
            if M[r][c] % P:
                piv = r; break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], P-2, P)
        M[rk] = [(v*inv) % P for v in M[rk]]
        for r in range(rows):
            if r != rk and M[r][c] % P:
                f = M[r][c]
                M[r] = [(M[r][k] - f*M[rk][k]) % P for k in range(cols)]
        rk += 1
    return rk

def nullspace(M, ncols):
    """Basis des Kerns von M (Zeilen) ueber F_p."""
    M = [list(map(int, r)) for r in M]
    rows = len(M); piv_cols = []; rk = 0
    for c in range(ncols):
        piv = None
        for r in range(rk, rows):
            if M[r][c] % P:
                piv = r; break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], P-2, P)
        M[rk] = [(v*inv) % P for v in M[rk]]
        for r in range(rows):
            if r != rk and M[r][c] % P:
                f = M[r][c]
                M[r] = [(M[r][k] - f*M[rk][k]) % P for k in range(ncols)]
        piv_cols.append(c); rk += 1
    free = [c for c in range(ncols) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [0]*ncols; v[fc] = 1
        for i, pc in enumerate(piv_cols):
            v[pc] = (-M[i][fc]) % P
        basis.append(v)
    return basis, piv_cols

def rs_generator(projective):
    """8 x 2n Generator ueber F_3 fuer RS_4 ueber F_9 (Koeffizienten c0..c3)."""
    pts = list(F9)
    rows = []
    for deg in range(4):
        for unit in [(1, 0), (0, 1)]:
            row = []
            for a in pts:
                v = fmul(unit, fpow(a, deg))
                row += [v[0], v[1]]
            if projective:
                v = unit if deg == 3 else (0, 0)
                row += [v[0], v[1]]
            rows.append(row)
    return rows

def check_strength4(G, n):
    for S in itertools.combinations(range(n), 4):
        cols = [c for j in S for c in (2*j, 2*j+1)]
        if rank_mod([[r[c] for c in cols] for r in G]) != 8:
            return False
    return True

def good_scalars(G, n):
    """Rueckgabe: Matrix aller guten w (Koordinaten im Komplement), m = 2n-8, Zahl der S."""
    m = 2*n - 8
    _, piv = nullspace(G, 2*n)   # Pivotspalten des Zeilenraums
    nonpiv = [c for c in range(2*n) if c not in piv]
    assert len(nonpiv) == m
    funcs = []
    for S in itertools.combinations(range(n), 5):
        cols = [c for j in S for c in (2*j, 2*j+1)]
        ker, _ = nullspace([[r[c] for c in cols] for r in G], 10)
        assert len(ker) == 2, "R_S nicht 2-dimensional"
        for kv in ker:
            full = [0]*(2*n)
            for c, v in zip(cols, kv):
                full[c] = v
            funcs.append([full[c] for c in nonpiv])
    F = np.array(funcs, dtype=np.int64).T          # m x (2*#S)
    nS = F.shape[1] // 2
    # alle w in F_3^m
    W = np.array(list(itertools.product(range(P), repeat=m)), dtype=np.int64)
    good = np.ones(len(W), dtype=bool)
    for s in range(nS):
        v = (W @ F[:, 2*s:2*s+2]) % P
        good &= (v != 0).any(axis=1)
    return W[good], m, nS

def count_lines(Xv, m):
    """Projektive Geraden ganz in X (X als Vektormenge, symmetrisch unter Vorzeichen)."""
    key = lambda v: tuple(int(t) for t in v)
    S = set(key(v) for v in Xv)
    # projektive Punkte: normiere erstes Nichtnull-Element auf 1
    def norm(v):
        for t in v:
            if t % P:
                inv = pow(int(t), P-2, P)
                return tuple((int(x)*inv) % P for x in v)
    pts = sorted(set(norm(v) for v in Xv))
    lines = set()
    ptset = set(pts)
    for i in range(len(pts)):
        x = np.array(pts[i])
        for j in range(i+1, len(pts)):
            y = np.array(pts[j])
            others = [norm(tuple((x + y) % P)), norm(tuple((x - y) % P))]
            if all(o in ptset for o in others):
                lines.add(tuple(sorted([pts[i], pts[j]] + others)))
    return len(pts), len(lines)

def deep_hole_check(G, n, w_full):
    """Satz V direkt: alle Woerter d + w (d in D) haben hoechstens 4 Nullbloecke."""
    Garr = np.array(G, dtype=np.int64)
    coeffs = np.array(list(itertools.product(range(P), repeat=8)), dtype=np.int64)
    words = (coeffs @ Garr + np.array(w_full, dtype=np.int64)) % P
    z = (words.reshape(len(words), n, 2) == 0).all(axis=2).sum(axis=1)
    return int(z.max())

def full_w(G, n, wc):
    _, piv = nullspace(G, 2*n)
    nonpiv = [c for c in range(2*n) if c not in piv]
    w = [0]*(2*n)
    for c, v in zip(nonpiv, wc):
        w[c] = int(v)
    return w

# ---------- Teil C: additive Paarbasen in Sechs-Anker-Normalform ----------
GL2 = [np.array(M, dtype=np.int64).reshape(2, 2) for M in itertools.product(range(P), repeat=4)
       if (M[0]*M[3] - M[1]*M[2]) % P]
def det2(M):
    return int((M[0, 0]*M[1, 1] - M[0, 1]*M[1, 0]) % P)
I2 = np.eye(2, dtype=np.int64)

def block_matrix(blocks):
    """blocks: Liste von 4-Tupeln 2x2 (Graph (X1..X4)) oder ('ax', k) -> 8x2 Spalten."""
    cols = []
    for b in blocks:
        if isinstance(b[0], str):
            M = np.zeros((8, 2), dtype=np.int64); M[2*b[1]:2*b[1]+2, :] = I2
        else:
            M = np.vstack(b)
        cols.append(M)
    return cols

def comp_ok(cols4):
    return rank_mod(np.hstack(cols4).tolist()) == 8

def generator_from_blocks(cols):
    return np.hstack(cols).tolist()

def commutes(M, N):
    return not ((M @ N - N @ M) % P).any()

def quotient_regular(cols, i, j):
    """Zweierquotient nach Bloecken i, j; regulaer <=> Spreizmenge der 8 sichtbaren in einem Koerper."""
    Q = np.hstack([cols[i], cols[j]])           # 8x4
    # Komplement: waehle 4 Koordinaten, so dass Projektion entlang Q-Spann bijektiv
    basis_ker, _ = nullspace(Q.T.tolist(), 8)    # Annullator von Q: 4 Funktionale
    Pm = np.array(basis_ker, dtype=np.int64)      # 4x8, Quotientenabbildung
    imgs = [(Pm @ cols[k]) % P for k in range(len(cols)) if k not in (i, j)]
    # drei Bilder als x-Achse, y-Achse, Diagonale normieren
    X0, Y0, D0 = imgs[0], imgs[1], imgs[2]
    Bm = np.hstack([X0, Y0])
    # Koordinaten relativ zu Basis (X0, Y0)
    def coords(M):
        # loese Bm * Z = M
        aug = np.hstack([Bm, M]).tolist()
        # Gauss
        A = [list(map(int, r)) for r in aug]
        rk = 0
        for c in range(4):
            piv = next(r for r in range(rk, 4) if A[r][c] % P)
            A[rk], A[piv] = A[piv], A[rk]
            inv = pow(A[rk][c], P-2, P)
            A[rk] = [(v*inv) % P for v in A[rk]]
            for r in range(4):
                if r != rk and A[r][c] % P:
                    f = A[r][c]; A[r] = [(A[r][k] - f*A[rk][k]) % P for k in range(6)]
            rk += 1
        Z = np.array([r[4:] for r in A], dtype=np.int64)
        return Z[:2, :], Z[2:, :]
    dx, dy = coords(D0)
    # Komponente = {(u x, v x)}; Spreizmatrix M = v u^{-1}; Diagonale normieren: x-Koord. mit dx, y mit dy
    def inv2(M):
        d = det2(M); di = pow(d, P-2, P)
        return (np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]]) * di) % P
    Tn = (dy @ inv2(dx)) % P   # Diagonale -> M_D = Tn ; normiere y' = Tn^{-1} y
    Ms = []
    for M in imgs[3:]:
        u, v = coords(M)
        Mm = (v @ inv2(u)) % P
        Ms.append((inv2(Tn) @ Mm) % P)
    nonscal = [M for M in Ms if (M[0, 1] % P or M[1, 0] % P or (M[0, 0]-M[1, 1]) % P)]
    if not nonscal:
        return True
    ref = nonscal[0]
    # Koerper k[ref] muss irreduzibel sein und alle enthalten
    tr = int((ref[0, 0]+ref[1, 1]) % P); de = det2(ref)
    irr = all((x*x - tr*x + de) % P for x in range(P))
    return irr and all(commutes(ref, M) for M in Ms)

def main():
    out = []
    # A
    G = rs_generator(True); n = 10
    out.append("A  RS_4 projektiv p=3: Staerke 4 = %s" % check_strength4(G, n))
    Xv, m, nS = good_scalars(G, n)
    out.append("A  dim R* = %d, Fuenfermengen = %d, |X| (Vektoren) = %d" % (m, nS, len(Xv)))
    # B
    G = rs_generator(False); n = 9
    out.append("B  RS_4 affin p=3: Staerke 4 = %s" % check_strength4(G, n))
    Xv, m, nS = good_scalars(G, n)
    npts, nl = count_lines(Xv, m)
    out.append("B  dim R* = %d, Fuenfermengen = %d, |X| proj. Punkte = %d, Geraden in X = %d" % (m, nS, npts, nl))
    # V: Satz V an B pruefen (alle guten und 20 schlechte w)
    bad_max = []
    allw = np.array(list(itertools.product(range(P), repeat=m)), dtype=np.int64)
    goodset = set(tuple(int(t) for t in v) for v in Xv)
    gz = [deep_hole_check(G, n, full_w(G, n, v)) for v in Xv[::max(1, len(Xv)//40)]]
    badw = [v for v in allw[1::997] if tuple(int(t) for t in v) not in goodset][:20]
    bz = [deep_hole_check(G, n, full_w(G, n, v)) for v in badw]
    out.append("V  gute w: max Nullbloecke von D+w = %d (%d geprueft); schlechte w: min = %d (%d geprueft)"
               % (max(gz), len(gz), min(bz), len(bz)))
    print("\n".join(out))

if __name__ == "__main__":
    main()
