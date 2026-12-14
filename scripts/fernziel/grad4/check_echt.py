"""Kontrolle des Aufbaus: symmetrisierte Momente einer echten blockierenden Menge W muessen
alle Bedingungen erfuellen (PSD-Bloecke psd, Gleichungen 0, LP-Zeilen >= 0).
Aufruf: python3 check_echt.py q mode [maxw]   (W per MILP, HiGHS, Zeitlimit 60 s)"""
import itertools, sys
import numpy as np
import scipy.sparse as sp
from scipy.optimize import milp, LinearConstraint, Bounds
from g4sdp import Modell
from g4solve import assemble

q, mode = int(sys.argv[1]), sys.argv[2]
maxw = None if len(sys.argv) < 4 else int(sys.argv[3])
m = Modell(q, mode, 0, maxw)
L = m.L; n = L.n
# alle Geraden
lines = set()
for i in range(q + 1):
    for j in range(i + 1, q + 1):
        v = L.index(L.dir_vec(i, j)[None, :])[0]
        vs = [L.index(L.F.mul[t, L.dir_vec(i, j)][None, :])[0] for t in range(q)]
        for a in range(n):
            lines.add(tuple(sorted(L.padd[a, vs])))
lines = list(lines)
Aineq = sp.lil_matrix((len(lines), n))
for r, l in enumerate(lines):
    for p in l: Aineq[r, p] = 1
res = milp(np.ones(n), constraints=LinearConstraint(Aineq.tocsr(), lb=1), integrality=np.ones(n),
           bounds=Bounds(0, 1), options=dict(time_limit=60))
W = np.rint(res.x).astype(bool)
delta = int(W.sum()) - L.A
print(f"W: |W| = {W.sum()}, delta = {delta}, MILP-Status {res.status}")
m = Modell(q, mode, delta, maxw)
# Gruppe ohne Translationen: Permutationen x Skalare/Galois als Punktabbildungen
lin = []
for perm in itertools.permutations(range(q + 1)):
    Pp = L.P[:, perm]
    for mp in L.F.lin_maps():
        lin.append(L.index(mp[Pp]))
lin = np.array(lin)                         # |K| x n
reps = {u: m.reps[u] for u in range(m.U)}
missing = []
print(f"Vertreter gefunden: {len(reps)}/{m.U}")
y = np.zeros(m.U)
for u, T in reps.items():
    pts = T[T >= 0]
    if len(pts) == 0:
        y[u] = 1.0; continue
    img = lin[:, pts]                       # |K| x m
    tot = 0.0
    for t in range(n):
        tot += np.all(W[L.padd[t][img]], axis=1).mean()
    y[u] = tot / n
worst = {}
for art, name, dim, M in assemble(m):
    v = M @ y
    if art == "psd":
        Mm = v.reshape(dim, dim); Mm = (Mm + Mm.T) / 2
        val = np.linalg.eigvalsh(Mm).min()
    elif art == "eq":
        val = -abs(v).max()
    else:
        val = v.min()
    key = art if art != "psd" else name.split()[0] + " " + name.split()[1]
    worst[key] = min(worst.get(key, np.inf), val)
for k_, v_ in worst.items():
    print(f"  {k_:12s} min = {v_:.3e}")
ok = all(v_ > -1e-8 for v_ in worst.values()) and not missing
print("KONTROLLE BESTANDEN" if ok else f"KONTROLLE FEHLGESCHLAGEN (fehlend {len(missing)})")
