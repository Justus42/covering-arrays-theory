"""Gegenlese Opus: unabhaengige zweite Stufe zu Dot §9.3/§9.4 (s = 7).
Eigene F49-Arithmetik F7[i]/(i^2+1), theta = 2i. Eingabe: Zeilen 'maske spalten...'
(Spalten = Offsets (x,y) der Nichtanker-Richtungen, Ausgabe von kappen.c)."""
import sys
import numpy as np
from itertools import combinations
P, Q = 7, 49
a = np.arange(Q)
A, B = a[:, None], a[None, :]
ADD = ((A % P + B % P) % P) + P * ((A // P + B // P) % P)
MUL = ((A % P) * (B % P) - (A // P) * (B // P)) % P + P * (((A % P) * (B // P) + (A // P) * (B % P)) % P)
NEG = np.array([(-(x % P)) % P + P * ((-(x // P)) % P) for x in range(Q)])
INV = np.array([0] + [int(np.where(MUL[x] == 1)[0][0]) for x in range(1, Q)])
def elt(u, w): return (u % P) + P * ((2 * w) % P)
def re(x): return x % P
def im(x): return ((x // P) * 4) % P
def ell(t, x): return re(x) if t == 7 else (im(x) - t * re(x)) % P
def coset(t, a0, a1):
    out = []
    for u in range(P):
        for v in range(P):
            if t == 7: out.append((elt(a0, u), elt(a1, v)))
            else: out.append((elt(u, t * u + a0), elt(v, t * v + a1)))
    return out
REAL = [x for x in range(Q) if x // P == 0]
NONREAL = [x for x in range(Q) if x // P != 0]

def rref_null(M):
    """Basis des Kerns {v : M v = 0} als Spalten."""
    M = M.copy() % Q; n, C = M.shape; r = 0; piv = []
    for j in range(C):
        if r == n: break
        nz = np.flatnonzero(M[r:, j])
        if len(nz) == 0: continue
        k = r + nz[0]; M[[r, k]] = M[[k, r]]
        M[r] = MUL[INV[M[r, j]], M[r]]
        others = [i for i in np.flatnonzero(M[:, j]) if i != r]
        for i in others:
            M[i] = ADD[M[i], MUL[NEG[M[i, j]], M[r]]]
        piv.append(j); r += 1
    free = [j for j in range(C) if j not in piv]
    K = np.zeros((C, len(free)), dtype=np.int64)
    for c, f in enumerate(free):
        K[f, c] = 1
        for i, pj in enumerate(piv): K[pj, c] = NEG[M[i, f]]
    return K

def matmul(X, Y):
    out = np.zeros((X.shape[0], Y.shape[1]), dtype=np.int64)
    for k in range(X.shape[1]):
        out = ADD[out, MUL[X[:, k, None], Y[None, k, :]]]
    return out

def basis_eval(pts, D):
    """Q_D: Monome Grad < D und Bform * x^i y^(D-16-i)."""
    rows = []
    for (x, y) in pts:
        xp = [1]; yp = [1]
        for _ in range(D): xp.append(MUL[xp[-1], x]); yp.append(MUL[yp[-1], y])
        b = ADD[MUL[xp[7], y], NEG[MUL[x, yp[7]]]]; b = MUL[b, b]
        row = [MUL[xp[i], yp[j]] for i in range(D) for j in range(D - i)]
        row += [MUL[b, MUL[xp[i], yp[D - 16 - i]]] for i in range(D - 15)]
        rows.append(row)
    return np.array(rows, dtype=np.int64)

def check(mask, cols, h, use_lines=True):
    L = [t for t in range(8) if mask >> t & 1]; r = len(L); n = Q - P - h
    offs = [(0, 0), (0, 0)] + [(int(c[0]), int(c[1])) for c in cols]
    cnt = {}
    for t, (a0, a1) in zip(L, offs):
        for z in coset(t, a0, a1): cnt[z] = cnt.get(z, 0) + 1
    assert max(cnt.values()) == 2
    UA = [z for z, v in cnt.items() if v == 1]
    OUT = [(x, y) for x in range(Q) for y in range(Q) if (x, y) not in cnt]
    D = 2 * (P + 1 + h) + 5; a_ = 21 - 2 * r; T = D - 16
    K = rref_null(basis_eval(UA, D)); e = K.shape[1]
    Ktop = K[-(T + 1):]                       # Koeffizienten c_i von B * x^i y^(T-i)
    EO = matmul(basis_eval(OUT, D), K)        # Auswertung des Kerns ausserhalb
    # maxfactor: groesstes j mit C(5-j+2,2) >= a
    maxf = max([j for j in range(6) if (5 - j + 1) * (5 - j + 2) // 2 >= a_] or [-1])
    def lines(vals):
        zero = set(UA) | {z for z, v in zip(OUT, vals) if not v.any()}
        nl = 0
        for m in range(Q):
            c = {}
            for (x, y) in zero:
                k = ADD[y, NEG[MUL[m, x]]]; c[k] = c.get(k, 0) + 1
            nl += sum(1 for v in c.values() if v > D)
        c = {}
        for (x, y) in zero: c[x] = c.get(x, 0) + 1
        nl += sum(1 for v in c.values() if v > D)
        return nl
    stats = {}
    if use_lines and a_ > 0:
        nl = lines(EO)
        if nl > 2 + h + maxf:
            return 'gemeinsame_geraden_stufe1', {'geraden': nl, 'schranke': 2 + h + maxf, 'kern': e}
    surv = []
    for lab in combinations(NONREAL, h):
        rows = []
        for m in lab:  # G(1,m) = sum c_i m^(T-i), dG/dy(1,m) = sum c_i (T-i) m^(T-i-1)
            pw = [1]
            for _ in range(T): pw.append(MUL[pw[-1], m])
            rows.append([pw[T - i] for i in range(T + 1)])
            rows.append([0 if T - i == 0 else MUL[elt((T - i) % P, 0), pw[T - i - 1]] for i in range(T + 1)])
        if rows:
            Z = rref_null(matmul(np.array(rows, dtype=np.int64), Ktop))
        else:
            Z = np.eye(e, dtype=np.int64)
        er = Z.shape[1]; codim = er - a_
        if codim < 0: stats['codim<0'] = stats.get('codim<0', 0) + 1; continue
        if a_ > 0 and not matmul(Ktop, Z).any(): stats['top0'] = stats.get('top0', 0) + 1; continue
        V = matmul(EO, Z)
        nz = V.any(axis=1); z0 = int((~nz).sum())
        Vn = V[nz]; first = np.argmax(Vn != 0, axis=1)
        Vn = MUL[Vn, INV[Vn[np.arange(len(Vn)), first]][:, None]]
        _, mult = np.unique(Vn, axis=0, return_counts=True) if len(Vn) else (None, np.array([], dtype=int))
        k = (Q ** codim - 1) // (Q - 1) if codim else 0
        upper = z0 + int(sum(sorted(mult.tolist(), reverse=True)[:k]))
        if upper < 2 * n: stats['bilanz'] = stats.get('bilanz', 0) + 1; stats['max_obere'] = max(stats.get('max_obere', 0), upper); continue
        if use_lines and a_ > 0 and lines(V) > 2 + h + maxf: stats['geraden'] = stats.get('geraden', 0) + 1; continue
        surv.append((lab, codim, upper))
    return ('ueberlebt' if surv else 'ausgeschlossen'), dict(stats, kern=e, ueberlebende=len(surv), beispiel=surv[:2])

if __name__ == '__main__':
    h = int(sys.argv[1])
    for line in sys.stdin:
        w = line.split()
        if not w: continue
        mask = int(w[0]); cols = w[1:]
        res, st = check(mask, cols, h)
        print(mask, ' '.join(cols), res, sorted(st.items(), key=str), flush=True)
