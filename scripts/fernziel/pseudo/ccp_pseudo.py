"""Obere Schranken fuer delta_pseudo: Pseudoloesungen F in A_q durch sequentielle Linearisierung
(konvex-konkav): ||F||^2 >= 2<F_k,F> - ||F_k||^2, also ist jede Iterierte zulaessig und delta faellt.

Aufruf: python3 ccp_pseudo.py q fassung(P|P+) starts seed [W-Datei]
Startpunkte: F_0 = 1_W - 1/q fuer greedy-zufaellige blockierende Mengen W (zulaessig fuer P und P+),
oder W aus Datei (eine Zeile Punktindizes).
Am Ende: exakte rationale Pruefung der besten Loesung (F auf Raster 1/den gerundet und nachjustiert).
"""
import sys
import time
from fractions import Fraction as Fr
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
import aq

q = int(sys.argv[1]); fass = sys.argv[2]; starts = int(sys.argv[3]); seed = int(sys.argv[4])
wfile = sys.argv[5] if len(sys.argv) > 5 else None
rng = np.random.default_rng(seed)
a = aq.Aq(q)
n, A = a.n, a.A
Lall = np.concatenate(a.lines)                       # (kA, q)
nl = Lall.shape[0]
M = sp.csr_matrix((np.ones(nl * q), (np.repeat(np.arange(nl), q), Lall.ravel())), shape=(nl, n))
target = lambda dl: (1 - 1 / q) * A + ((1 - 2 / q) * dl if fass == "P+" else 0.0)


def greedy_W():
    hit = np.zeros(nl, dtype=bool)
    inW = np.zeros(n, dtype=bool)
    order = rng.permutation(nl)
    for li in order:
        if not hit[li]:
            x = rng.choice(Lall[li])
            inW[x] = True
            hit |= (M[:, x].toarray().ravel() > 0)
    # Redundanz entfernen
    for x in rng.permutation(np.flatnonzero(inW)):
        inW[x] = False
        if not ((M @ inW.astype(float)) >= 1).all():
            inW[x] = True
    return inW


def ccp(F0, iters=200, tol=1e-7):
    F = F0.copy()
    hist = [F.sum()]
    for it in range(iters):
        nf2 = F @ F
        # min 1.F  s.t. 0 <= M F <= q-1,  -2 F_k.F <= -(target + ||F_k||^2)  (target mit aktuellem delta)
        dl = F.sum()
        A_ub = sp.vstack([M, -M, sp.csr_matrix(-2 * F[None, :])])
        b_ub = np.concatenate([np.full(nl, q - 1.0), np.zeros(nl), [-(target(dl) + nf2)]])
        res = linprog(np.ones(n), A_ub=A_ub, b_ub=b_ub, bounds=(None, None), method="highs")
        if res.status != 0:
            break
        Fn = res.x
        if fass == "P+" and Fn @ Fn < target(Fn.sum()) - 1e-6:
            break
        if F.sum() - Fn.sum() < tol:
            F = Fn
            break
        F = Fn
        hist.append(F.sum())
    return F, hist


def exact_check(F, den):
    """F rational auf Raster 1/den, exakte Pruefung aller Bedingungen."""
    # um 1 + 1e-6 hochskaliert (Norm steigt, E bleibt weit unter q-1), dann auf Raster gerundet
    Fq = [Fr(int(round(v * (1 + 1e-6) * den)), den) for v in F]
    E_ok = True
    for row in Lall:
        e = sum(Fq[i] for i in row)
        if e < 0 or e > q - 1:
            E_ok = False
            break
    dl = sum(Fq)
    nrm = sum(v * v for v in Fq)
    tgt = Fr(q - 1, q) * A + (Fr(q - 2, q) * dl if fass == "P+" else 0)
    return E_ok, dl, nrm, tgt, Fq


best = None
t0 = time.time()
if wfile:
    W = np.array([int(t) for t in open(wfile).read().split()])
    inits = [W]
else:
    inits = []
for s in range(starts):
    if s < len(inits):
        inW = np.zeros(n, dtype=bool); inW[inits[s]] = True
    else:
        inW = greedy_W()
    F0 = inW.astype(float) - 1 / q
    assert ((M @ inW.astype(float)) >= 1).all()
    F, hist = ccp(F0)
    print(f"start {s}: |W|={inW.sum()} delta0={inW.sum()-A}  ->  delta={F.sum():.6f}  ||F||^2={F@F:.4f} "
          f"Ziel {target(F.sum()):.4f}  Iterationen {len(hist)}  t={time.time()-t0:.1f}s", flush=True)
    if best is None or F.sum() < best.sum():
        best = F
np.save(f"roh/ccp_best_q{q}_{fass}_s{seed}.npy", best)
E = M @ best
print(f"\nbestes delta = {best.sum():.6f}  (Nr. 78: A/k = {A/a.k:.4f})")
vals, cnts = np.unique(np.round(E, 6), return_counts=True)
print("Werte der Geradenueberschuesse E (gerundet):", dict(zip(vals.tolist(), cnts.tolist())))
fv, fc = np.unique(np.round(best, 6), return_counts=True)
print("Anzahl verschiedener F-Werte:", len(fv), " min/max F:", best.min(), best.max())
# Spektrum nach m
fh = np.zeros(n)
FV = a.form_values(a.P, a.P)
chi = np.exp(2j * np.pi * a.F.chi.size * 0)  # Platzhalter
if a.F.e == 1:
    ch = np.exp(2j * np.pi * FV / q)
else:
    ch = a.F.chi[FV]
X = np.abs(ch @ best) ** 2
ms = np.array([a.m_of(a.P[i]) for i in range(n)])
print("Energieanteil nach m(f):", {int(m): round(float(X[ms == m].sum() / X.sum()), 4) for m in np.unique(ms)})
for den in (10 ** 6, 10 ** 9):
    ok, dl, nrm, tgt, _ = exact_check(best, den)
    print(f"exakt (Raster 1/{den}): E in [0,q-1]: {ok}, delta = {float(dl):.6f}, ||F||^2 - Ziel = {float(nrm - tgt):.3e}")
