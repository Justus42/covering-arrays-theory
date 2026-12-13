"""Bahnenbasierte Fassung des symmetrisierten LP (nur Zeilentyp LL), fuer groessere Primzahlen q.
Rechnet K[O, z] nur fuer Bahnenvertreter z (Punktbahnen unter S_(q+1) x F_q^*), Zeilen nur fuer
drei Vertreter w (w = v_0, w teilt einen Index mit v_0, w disjunkt).  Kontrolle: fuer q = 4, 5 muss
dasselbe herauskommen wie in lp_schranke.py.

Aufruf: python3 lp_bahnen.py q
"""
import sys
import time
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
import aq

q = int(sys.argv[1])
t0 = time.time()
F = aq.GF(q)
d = q; n = q ** q; A = q ** (q - 1); k = q * (q + 1) // 2
pw = q ** np.arange(q)


def digits(idx):
    return np.stack([(idx // q ** i) % q for i in range(q)], axis=1)


def full(X):  # letzte Koordinate: Formen -> 0, Punkte -> -sum
    return X


maps = F.affine_galois()                       # Wertabbildungen fuer Formen
scal = [F.mul[a] for a in range(1, q)]         # Skalierungen fuer Punkte (plus Galois)
gal = [np.arange(q)]
cur = np.arange(q)
for _ in range(F.e - 1):
    cur = F.frob[cur]; gal.append(cur.copy())
pscal = [s[g] for s in scal for g in gal]


def count_vec(Xfull):
    cnt = np.zeros((Xfull.shape[0], q), dtype=np.int64)
    for c in range(q):
        cnt[:, c] = (Xfull == c).sum(axis=1)
    return cnt


def canon(cnt, mps):
    """kanonischer Schluessel: min ueber Abbildungen g von (cnt[g^-1(c)])_c, als Ganzzahl kodiert."""
    best = None
    base = (q + 2) ** np.arange(q)[::-1]
    for g in mps:
        inv = np.argsort(g)
        key = (cnt[:, inv] * base).sum(axis=1)
        best = key if best is None else np.minimum(best, key)
    return best


# --- Formen: Bahnenlabel fuer alle n Formen (f_(q+1) = 0)
B = 200000
flab = np.empty(n, dtype=np.int64)
for s in range(0, n, B):
    idx = np.arange(s, min(n, s + B))
    X = np.concatenate([digits(idx), np.zeros((len(idx), 1), dtype=np.int64)], axis=1)
    flab[s:s + len(idx)] = canon(count_vec(X), maps)
fkeys, flab = np.unique(flab, return_inverse=True)
nO = len(fkeys)
osize = np.bincount(flab)
zero_o = flab[0]


def m_of_key(i):
    rep = np.flatnonzero(flab == i)[0]
    f = list(digits(np.array([rep]))[0]) + [0]
    from collections import Counter
    return sum(c * (c - 1) // 2 for c in Counter(f).values())


om = np.array([m_of_key(i) for i in range(nO)])
print(f"q={q} n={n} A={A} k={k} Formenbahnen={nO}  t={time.time()-t0:.1f}s", flush=True)

# --- Punkte: Bahnenlabel (letzte Koordinate -sum)
plab = np.empty(n, dtype=np.int64)
for s in range(0, n, B):
    idx = np.arange(s, min(n, s + B))
    D = digits(idx)
    last = np.zeros(len(idx), dtype=np.int64)
    for i in range(q):
        last = F.add[last, D[:, i]]
    X = np.concatenate([D, F.neg[last][:, None]], axis=1)
    plab[s:s + len(idx)] = canon(count_vec(X), pscal)
pkeys, prep_idx, plab = np.unique(plab, return_index=True, return_inverse=True)
nZ = len(pkeys)
print(f"Punktbahnen={nZ}  t={time.time()-t0:.1f}s", flush=True)

# --- K[O, zrep]
Fall = None
K = np.zeros((nO, nZ))
for j, zi in enumerate(prep_idx):
    z = digits(np.array([zi]))[0]
    val = np.zeros(n, dtype=np.int64)
    for s in range(0, n, B):
        idx = np.arange(s, min(n, s + B))
        D = digits(idx)
        v = np.zeros(len(idx), dtype=np.int64)
        for i in range(q):
            v = F.add[v, F.mul[D[:, i], z[i]]]
        val[s:s + len(idx)] = v
    K[:, j] = np.bincount(flab, weights=F.chi[val], minlength=nO)
Kr = np.rint(K); assert np.abs(K - Kr).max() < 1e-6
K = Kr.astype(np.int64)
print(f"K fertig  t={time.time()-t0:.1f}s", flush=True)


def vec(i, j):
    v = np.zeros(q, dtype=np.int64)
    if i < q: v[i] = 1
    if j < q: v[j] = F.neg[1]
    return v


v0 = vec(0, q)
reps_w = [vec(0, q), vec(0, 1), vec(1, 2)]
rows = []
allidx = np.arange(n)
for w in reps_w:
    acc = None
    labs = []
    for s_ in range(q):
        for t_ in range(q):
            u = F.add[F.mul[t_, w], F.neg[F.mul[s_, v0]]]
            labs.append(u)
    # Zeilen ueber alle b: Multimenge der Punktlabels
    L = np.empty((n, q * q), dtype=np.int32)
    for s in range(0, n, B):
        idx = np.arange(s, min(n, s + B))
        D = digits(idx)
        for c, u in enumerate(labs):
            L[s:s + len(idx), c] = plab[(F.add[D, u[None, :]] * pw).sum(axis=1)]
    L.sort(axis=1)
    U = np.unique(L, axis=0)
    for row in U:
        rows.append(K[:, row].sum(axis=1))
R = np.unique(np.array(rows), axis=0)
print(f"LL-Zeilen={len(R)}  t={time.time()-t0:.1f}s", flush=True)

# --- LP: wie lp_schranke.py, Fassung P und P+
Q = Fr(q) ** (2 * d)
others = [o for o in range(nO) if o != zero_o]


def lp_max(delta):
    C, b = [], []
    for r in R:
        r0, ry = r[zero_o], r[others]
        C.append(ry); b.append(float(Q * (q - 1) * Fr(delta) / A) - r0 * delta ** 2)
        C.append(-ry); b.append(r0 * delta ** 2)
    c = osize[others].astype(float)
    res = linprog(-c, A_ub=np.array(C, float), b_ub=np.array(b), bounds=(0, None), method="highs")
    return (delta ** 2 + c @ res.x) / n, res


def thresh(tgt, lo, hi):
    for _ in range(50):
        mid = (lo + hi) / 2
        EX, _ = lp_max(mid)
        if EX >= tgt(mid) - 1e-9: hi = mid
        else: lo = mid
    return hi


thP = thresh(lambda dl: (1 - 1 / q) * A, 0, A)
thPp = thresh(lambda dl: (1 - 1 / q) * A + (1 - 2 / q) * dl, 0, A)
EX, res = lp_max(thP * (1 + 1e-6))
c = osize[others].astype(float)
tot = (thP ** 2 + c @ res.x)
print(f"\nq={q}: Nr.78 A/k={A/k:.4f}  LP(P) delta*={thP:.5f}  LP(P+) delta*={thPp:.5f}")
print(f"  Verhaeltnis LP(P)/(A/k) = {thP/(A/k):.4f},  LP(P)/(A/q^2) = {thP/(A/q**2):.4f}")
print("  Energie je m an der Schwelle (P):")
byM = {}
byM[int(om[zero_o])] = thP ** 2 / tot
for j, o in enumerate(others):
    byM[int(om[o])] = byM.get(int(om[o]), 0) + res.x[j] * c[j] / tot
print("  ", {m: round(v, 4) for m, v in sorted(byM.items()) if v > 1e-6})
print(f"Laufzeit {time.time()-t0:.1f}s")

# --- exakte Dualpruefung (wie lp_schranke.certify): eine Dualloesung knapp unter der Schwelle,
#     rationalisiert, Dualzulaessigkeit exakt; Schranke q^d E X <= c1 delta + c2 delta^2 fuer alle delta.
for name, th, tl in (("P", thP, (Fr(q - 1, q) * A * n, Fr(0))), ("P+", thPp, (Fr(q - 1, q) * A * n, Fr(q - 2, q) * n))):
    d0 = th * (1 - 1e-4)
    _, res = lp_max(d0)
    lam = -res.ineqlin.marginals
    den = 10 ** 9
    lamF = [Fr(int(round(max(l, 0.0) * (1 + 1e-6) * den)), den) for l in lam]
    cO = [int(s) for s in osize[others]]
    agg = [Fr(0)] * len(others)
    c1 = Fr(0); c2 = Fr(1)
    for i, r in enumerate(R):
        r0, ry = int(r[zero_o]), [int(x) for x in r[others]]
        lu, ll = lamF[2 * i], lamF[2 * i + 1]
        if lu:
            for j in range(len(others)): agg[j] += lu * ry[j]
            c1 += lu * Q * (q - 1) / A; c2 -= lu * r0
        if ll:
            for j in range(len(others)): agg[j] -= ll * ry[j]
            c2 += ll * r0
    ok = all(agg[j] >= cO[j] for j in range(len(others)))
    f = lambda dl: c1 * dl + c2 * dl * dl - tl[0] - tl[1] * dl
    lo, hi = Fr(0), Fr(int(th * 10 ** 4) + 1, 10 ** 4)
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(mid) < 0: lo = mid
        else: hi = mid
    neg = f(Fr(0)) < 0 and f(lo) < 0
    if c2 < 0:
        v = -(c1 - tl[1]) / (2 * c2)
        if 0 < v < lo: neg = neg and f(v) < 0
    print(f"[{name}] Dualzulaessig exakt: {ok};  q^d E X <= {float(c1):.6g} d + {float(c2):.6g} d^2;  "
          f"Schranke < Ziel exakt fuer alle delta in [0, {float(lo):.4f}]: {neg}")
