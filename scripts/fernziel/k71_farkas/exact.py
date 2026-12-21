"""Exakte Bestätigung des Bahnen-LP-Ergebnisses (python-flint, rationale Arithmetik).
Zulässig: Träger S = {O : z_O > 1e-9} der HiGHS-Lösung; das System sum_{O in S} a_PO z_O = 1 (alle Musterbahnen P)
wird exakt per rref gelöst (freie Variablen 0) und z >= 0 geprüft. Gelingt das, wird x_c = z_O(c) gesetzt;
die unabhängige Prüfung auf der vollen Matrix macht verify.py. Ausgabe: work/exact_{i}.json (Zähler/Nenner je Bahn).
Unzulässig: Strahl Y -> Y + delta*1, auf Nenner D gerundet, siehe verify.py.
Aufruf: python3 exact.py Index [Index ...]."""
import sys, json, time
import numpy as np, flint
from olp import orbit_matrix

def exact_feasible(i):
    nP, nO, pr, oc, val, porb, corb, grp = orbit_matrix(i)
    z = np.load(f"work/ox_{i}.npy"); zo = np.zeros(nO); zo[corb] = z
    S = np.flatnonzero(zo > 1e-9); pos = {o: j for j, o in enumerate(S)}
    M = flint.fmpq_mat(nP, len(S) + 1)
    for p, o, v in zip(pr, oc, val):
        if o in pos: M[int(p), pos[o]] = int(v)
    for p in range(nP): M[p, len(S)] = 1
    R, rank = M.rref()
    sol = [flint.fmpq(0)] * len(S)
    for r in range(rank):
        lead = next(c for c in range(len(S) + 1) if R[r, c] != 0)
        if lead == len(S): return {"i": i, "exact": "inkonsistent auf dem Träger"}
        sol[lead] = R[r, len(S)]
    # Probe auf allen Gleichungen, Nichtnegativität
    lhs = [flint.fmpq(0)] * nP
    for p, o, v in zip(pr, oc, val):
        if o in pos: lhs[int(p)] += int(v) * sol[pos[o]]
    ok = all(x == 1 for x in lhs) and all(s >= 0 for s in sol)
    if not ok: return {"i": i, "exact": "Träger-Lösung verletzt z >= 0", "neg": sum(1 for s in sol if s < 0)}
    zq = {int(S[j]): (int(s.p), int(s.q)) for j, s in enumerate(sol) if s != 0}
    json.dump({"i": i, "z": zq}, open(f"work/exact_{i}.json", "w"))
    den = max(q for _, q in zq.values())
    return {"i": i, "exact": "zulässig", "support_orbits": len(zq), "rank": rank, "maxden": den}

if __name__ == "__main__":
    for i in map(int, sys.argv[1:]):
        t0 = time.time(); r = exact_feasible(i); r["sec"] = round(time.time() - t0, 1); print(json.dumps(r), flush=True)
