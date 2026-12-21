"""Kurze Prüfung einfacher Verschärfungen am Bahnen-LP (Schritt 3): Cliquen-Schnitte im Konfliktgraphen.
Zwei Kandidaten stehen in Konflikt, wenn sie ein 3-Muster teilen (Übereinstimmung >= 3). Jede Clique K erfüllt
sum_{c in K} x_c <= 1 für jede exakte Überdeckung. Separation: gierig je Trägerknoten (nach Gewicht), Schnitte mit
Verletzung > 1e-6 werden G-symmetrisiert (sum_{c in K} z_{O(c)} <= 1) ins Bahnen-LP aufgenommen, bis zu R Runden.
Aufruf: python3 cuts.py Runden Index [Index ...]."""
import sys, json, time
import numpy as np, highspy
from olp import orbit_matrix

def run(i, R):
    d = np.load(f"work/A_{i}.npz"); rows, cols, n = d["rows"], d["cols"], len(d["C"])
    patc = {}  # Muster -> Kandidaten
    order = np.argsort(rows, kind="stable"); r_s, c_s = rows[order], cols[order]
    pstart = np.searchsorted(r_s, np.arange(int(d["npat"]) + 1))
    cpat = [[] for _ in range(n)]
    for r, c in zip(rows, cols): cpat[c].append(r)
    nP, nO, pr, oc, val, porb, corb, grp = orbit_matrix(i)
    order = np.lexsort((pr, oc)); pr, oc, val = pr[order], oc[order], val[order]
    start = np.searchsorted(oc, np.arange(nO + 1)).astype(np.int32)
    h = highspy.Highs(); h.setOptionValue("output_flag", False)
    h.addRows(nP, np.ones(nP), np.ones(nP), 0, np.array([], np.int32), np.array([], np.int32), np.array([]))
    h.addCols(nO, np.zeros(nO), np.zeros(nO), np.full(nO, highspy.kHighsInf), len(pr), start[:-1], pr, val)
    log = []
    for rnd in range(R + 1):
        h.run(); st = h.modelStatusToString(h.getModelStatus())
        if st != "Optimal":
            log.append(f"Runde {rnd}: {st}"); break
        z = np.array(h.getSolution().col_value); x = z[corb]
        sup = np.flatnonzero(x > 1e-9)
        nbr = lambda c: set(c_s[pstart[p]:pstart[p + 1]].tolist() for p in cpat[c]) if False else set(np.concatenate([c_s[pstart[p]:pstart[p + 1]] for p in cpat[c]]).tolist())
        cuts, seen = [], set()
        for v in sup[np.argsort(-x[sup])][:3000]:
            K = [int(v)]; cand = nbr(int(v)) - {int(v)}
            cand = {c for c in cand if x[c] > 1e-9}
            while cand:
                c = max(cand, key=lambda u: x[u]); K.append(c); cand &= nbr(c); cand.discard(c)
            w = x[K].sum()
            if w > 1 + 1e-6:
                # Clique in einem Muster? Dann ist sie schon eine Gleichung
                common = set(cpat[K[0]])
                for c in K[1:]: common &= set(cpat[c])
                key = tuple(sorted(np.unique(corb[K]).tolist()))
                if not common and key not in seen:
                    seen.add(key); cuts.append((K, w))
        log.append(f"Runde {rnd}: Träger {len(sup)}, verletzte Cliquen {len(cuts)}, max Gewicht {max([w for _, w in cuts], default=0):.4f}")
        if not cuts or rnd == R: break
        for K, _ in cuts[:500]:
            o, cnt = np.unique(corb[K], return_counts=True)
            h.addRow(-highspy.kHighsInf, 1, len(o), o.astype(np.int32), cnt.astype(float))
    return {"i": i, "name": str(d["name"]), "log": log}

if __name__ == "__main__":
    R = int(sys.argv[1])
    for i in map(int, sys.argv[2:]):
        t0 = time.time(); r = run(i, R); r["sec"] = round(time.time() - t0, 1); print(json.dumps(r, ensure_ascii=False), flush=True)
