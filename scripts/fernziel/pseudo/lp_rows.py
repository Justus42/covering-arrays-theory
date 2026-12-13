"""Zeilen des symmetrisierten Relaxations-LP in der Lage A_q.

Variablen: X_O >= 0 (Wert von X(f) = |F^(f)|^2 auf der Formenbahn O), X_0 = delta^2.
G(z) = q^(-2d) sum_O X_O K[O, z]  (translationsgemittelte Autokorrelation von F).
Zeilentypen (ganzzahlige Koeffizienten ueber den Bahnen, Faktor q^(-2d) separat):
  LL: M(l, l') = sum_(x in l, y in l') G(y - x), l = F_q v_0, l' = b + F_q w  (alle w, b)
  PL: S = sum_(y in l') G(y),                    l' = b + F_q w
  PP: G(z)                                       (alle z)
"""
import numpy as np


def dedup(R):
    R = np.asarray(R, dtype=np.int64)
    U = np.unique(R, axis=0)
    return U


def rows(a, kinds=("LL", "PL", "PP")):
    q, F = a.q, a.F
    K = a.K if hasattr(a, "K") else a.K_matrix()
    v0 = a.dirs[0]
    out = {}
    if "LL" in kinds:
        acc = []
        for w in a.dirs:
            S = np.zeros((K.shape[0], a.n), dtype=np.int64)
            for s in range(q):
                for t in range(q):
                    u = F.add[F.mul[t, w], F.neg[F.mul[s, v0]]]
                    pts = a.index(F.add[a.P, u[None, :]])
                    S += K[:, pts]
            acc.append(S.T)
        out["LL"] = dedup(np.concatenate(acc))
    if "PL" in kinds:
        acc = []
        for w in a.dirs:
            S = np.zeros((K.shape[0], a.n), dtype=np.int64)
            for t in range(q):
                u = F.mul[t, w]
                pts = a.index(F.add[a.P, u[None, :]])
                S += K[:, pts]
            acc.append(S.T)
        out["PL"] = dedup(np.concatenate(acc))
    if "PP" in kinds:
        out["PP"] = dedup(K.T)
    return out
