"""Welche Geradenpaare (l, l') traegt das Dualzertifikat?  Fuer jede benutzte Zeile LL >= 0 bzw.
LL <= (q-1)mu ein Vertreter: l = F_q v_0 (v_0 = e_0 - e_1), l' = b + F_q w; erster gefundener Vertreter w
und Hamming-Abstand der Geraden (min. Abstand zweier Punkte, in q+1 Koordinaten), Lambda-Gewicht."""
import sys
import numpy as np
import aq, lp_schranke as L

for q in (3, 4, 5):
    a = aq.Aq(q); K = a.K_matrix()
    rows = L.build(a, ("LL",))
    th = L.threshold(a, rows, lambda d: (1 - 1 / q) * a.A, 0, a.A)
    _, lam = L.lp_max(a, rows, th * (1 - 1e-4))
    F = a.F
    v0 = a.dirs[0]
    full = lambda X: np.concatenate([X, a.F.neg[np.bitwise_xor.reduce(X, axis=1) if q == 4 else (-X.sum(axis=1)) % q][:, None]], axis=1)
    reps = {}
    for wi, w in enumerate(a.dirs):
        for b in range(a.n):
            S = np.zeros(K.shape[0], dtype=np.int64)
            pts = []
            for s in range(q):
                for t in range(q):
                    u = F.add[F.mul[t, w], F.neg[F.mul[s, v0]]]
                    z = F.add[a.P[b], u]
                    S += K[:, a.index(z)]
            key = tuple(S[1:].tolist())
            if key not in reps:
                l1 = np.stack([F.mul[s, v0] for s in range(q)])
                l2 = np.stack([F.add[a.P[b], F.mul[t, w]] for t in range(q)])
                X1, X2 = full(l1), full(l2)
                dist = min(int((x != y).sum()) for x in X1 for y in X2)
                reps[key] = (a.pairs[wi], dist)
    print(f"q={q}: v_0 = {a.pairs[0]} (Koordinaten 0..{q}), Schwelle {th:.4f}")
    for i in np.flatnonzero(lam > 1e-9):
        r = rows[i]
        key = tuple((r[0] if r[4].startswith("LL<=") else -r[0]).tolist())
        w, dist = reps.get(key, ("?", "?"))
        print(f"   lam={lam[i]:.5f}  {r[4]:12s}  w={w}  Abstand der Geraden={dist}")
