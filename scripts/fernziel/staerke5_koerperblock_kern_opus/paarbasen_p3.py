"""Vollstaendige Aufzaehlung additiver [10,4]-MDS-Codes ueber F_9 (Paarbasen, p = 3) in der
Normalform vier Achsen + Diagonale + fuenf Graphen (I, A, B, C).  Nur numpy, deterministisch.
Ausgabe: Zahl der Normalformen, Zahl mit nicht regulaerem Zweierquotienten, gute Skalarmenge X."""
import itertools, sys
import numpy as np
import lift_p3 as L

P = 3
I2 = np.eye(2, dtype=np.int64)
GL = [np.array(M, dtype=np.int64).reshape(2, 2) for M in itertools.product(range(P), repeat=4)
      if (M[0]*M[3] - M[1]*M[2]) % P]
def d2(M): return int((M[0, 0]*M[1, 1] - M[0, 1]*M[1, 0]) % P)

cand = []
for A in GL:
    if d2(A - I2) == 0: continue
    for B in GL:
        if d2(B - I2) == 0 or d2(A - B) == 0: continue
        for C in GL:
            if d2(C - I2) == 0 or d2(A - C) == 0 or d2(B - C) == 0: continue
            cand.append(np.stack([I2, A, B, C]))        # 4 x 2 x 2
X = np.stack(cand)                                      # N x 4 x 2 x 2
N = len(X)

def det_mod(M):
    """Determinanten eines Stapels ganzzahliger Quadratmatrizen mod P (exakt ueber Rundung)."""
    return np.rint(np.linalg.det(M.astype(np.float64))).astype(np.int64) % P

def pair_ok_block(i0, i1):
    """Vertraeglichkeit aller Paare (a in [i0,i1), b beliebig) mit je zwei Ankern."""
    Xa = X[i0:i1][:, None]          # n x 1 x 4 x 2 x 2
    Xb = X[None, :]                 # 1 x N x 4 x 2 x 2
    ok = np.ones((i1 - i0, N), dtype=bool)
    # zwei Achsen k,l fehlen -> restliche Koordinaten i,j
    for (i, j) in itertools.combinations(range(4), 2):
        top = np.concatenate([np.broadcast_to(Xa[..., i, :, :], (i1-i0, N, 2, 2)),
                              np.broadcast_to(Xa[..., j, :, :], (i1-i0, N, 2, 2))], axis=-1)
        bot = np.concatenate([np.broadcast_to(Xb[..., i, :, :], (i1-i0, N, 2, 2)),
                              np.broadcast_to(Xb[..., j, :, :], (i1-i0, N, 2, 2))], axis=-1)
        ok &= det_mod(np.concatenate([top, bot], axis=-2)) != 0
    # eine Achse k + Diagonale -> drei Koordinaten i<j<m, Differenzen zu i
    for k in range(4):
        i, j, m = [t for t in range(4) if t != k]
        ta = np.concatenate([Xa[..., j, :, :] - Xa[..., i, :, :], Xa[..., m, :, :] - Xa[..., i, :, :]], axis=-1)
        tb = np.concatenate([Xb[..., j, :, :] - Xb[..., i, :, :], Xb[..., m, :, :] - Xb[..., i, :, :]], axis=-1)
        ta = np.broadcast_to(ta, (i1-i0, N, 2, 4)); tb = np.broadcast_to(tb, (i1-i0, N, 2, 4))
        ok &= det_mod(np.concatenate([ta, tb], axis=-2)) != 0
    return ok

def cols_of(idx):
    anchors = [('ax', 0), ('ax', 1), ('ax', 2), ('ax', 3), (I2, I2, I2, I2)]
    return L.block_matrix(anchors + [tuple(X[t]) for t in idx])

def main():
    adj = np.zeros((N, N), dtype=bool)
    step = 97
    for i0 in range(0, N, step):
        adj[i0:min(N, i0+step)] = pair_ok_block(i0, min(N, i0+step))
    np.fill_diagonal(adj, False)
    assert (adj == adj.T).all()
    nbrs = [np.nonzero(adj[a])[0] for a in range(N)]
    print("Kandidaten (Graphen mit 5 Ankern vertraeglich):", N)
    print("vertraegliche Paare:", int(adj.sum()) // 2)
    sols = []
    def full_ok(idx):
        cols = cols_of(idx)
        # alle Vierermengen mit mindestens drei Graphen (der Rest ist schon geprueft)
        for T in itertools.combinations(range(10), 4):
            if sum(1 for t in T if t >= 5) >= 3:
                if L.rank_mod(np.hstack([cols[t] for t in T]).tolist()) != 8:
                    return False
        return True
    def dfs(cl, cands):
        if len(cl) == 5:
            if full_ok(cl):
                sols.append(tuple(cl))
            return
        for t in cands:
            dfs(cl + [t], [u for u in cands if u > t and adj[t, u]])
    for a in range(N):
        dfs([a], [u for u in nbrs[a] if u > a])
    print("Normalformen (volle Staerke 4):", len(sols))
    nonreg = 0; regcounts = {}
    xsizes = {}
    for s in sols:
        cols = cols_of(s)
        reg = sum(L.quotient_regular(cols, i, j) for i, j in itertools.combinations(range(10), 2))
        regcounts[reg] = regcounts.get(reg, 0) + 1
        if reg < 45:
            nonreg += 1
    print("Verteilung: regulaere Zweierquotienten -> Zahl der Normalformen:", dict(sorted(regcounts.items())))
    # X fuer je einen Vertreter jeder Regularitaetsklasse
    done = set()
    for s in sols:
        cols = cols_of(s)
        reg = sum(L.quotient_regular(cols, i, j) for i, j in itertools.combinations(range(10), 2))
        if reg in done: continue
        done.add(reg)
        Xv, m, nS = L.good_scalars(np.hstack(cols).tolist(), 10)
        print("Vertreter mit %d/45 regulaeren Zweierquotienten: |X| (Vektoren) = %d" % (reg, len(Xv)))

if __name__ == "__main__":
    main()
