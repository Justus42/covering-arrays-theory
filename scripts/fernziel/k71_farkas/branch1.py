"""Tiefe 1 (Zusatz zu Schritt 3): Wurzelspalte c0 und Vertreterzeilen r wie in der Kette (sym.root_reduction).
Je Vertreter r: LP A x = 1, x >= 0, x_r = 1. Reduktion mit einer Untergruppe H <= Stab_G(r) (zufällige
Schreier-Erzeuger; Mitteln über eine Untergruppe genügt für die Äquivalenz). Meldet je r zulässig/unzulässig.
Aufruf: python3 branch1.py Zeitgrenze_je_LP_s Löser Index[:Anzahl Vertreter] ..."""
import json, os, sys, time, random
import numpy as np, highspy
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mds_q9_t7")
sys.path.insert(0, SRC)
from sym import word_actions, apply, root_reduction
from build import SUBS

def perms(i):
    sp = json.load(open(os.path.join(SRC, "species4.json"))); X = [tuple(w) for w in sp[i][1]]
    d = np.load(f"work/A_{i}.npz"); C = [tuple(map(int, w)) for w in d["C"]]; need = d["need"]
    cidx = {w: j for j, w in enumerate(C)}; pidx = {int(p): j for j, p in enumerate(need)}
    sidx = {S: s for s, S in enumerate(SUBS)}
    acts, _ = word_actions(X, 6, 9)
    gens = []
    for cm, sm in acts:
        cp = np.array([cidx[apply((cm, sm), w)] for w in C])
        pp = np.empty(len(need), int)
        for j, p in enumerate(need):
            s, v = divmod(int(p), 729); S = SUBS[s]; vals = (v // 81, (v // 9) % 9, v % 9)
            img = sorted((cm[c], sm[c][x]) for c, x in zip(S, vals))
            pp[j] = pidx[sidx[tuple(c for c, _ in img)] * 729 + img[0][1] * 81 + img[1][1] * 9 + img[2][1]]
        gens.append((cp, pp))
    return X, C, need, d, gens

def stab_gens(r, gens, nsg=60, seed=1):
    """Bahn von r mit Transversale, dann nsg zufällige Schreier-Erzeuger t_{g x}^-1 g t_x (alle in Stab(r))."""
    n = len(gens[0][0]); idc = (np.arange(n), np.arange(len(gens[0][1])))
    T = {r: idc}; queue = [r]
    while queue:
        x = queue.pop()
        for cp, pp in gens:
            y = int(cp[x])
            if y not in T: T[y] = (cp[T[x][0]], pp[T[x][1]]); queue.append(y)
    inv = lambda p: np.argsort(p)
    rnd = random.Random(seed); keys = list(T); out = []
    for _ in range(nsg):
        x = rnd.choice(keys); cp, pp = rnd.choice(gens)
        tx = T[x]; y = int(cp[tx[0][r]]); ty = T[y]
        # h = ty^-1 . g . tx  (Abbildung: erst tx, dann g, dann ty^-1)
        hc = inv(ty[0])[cp[tx[0]]]; hp = inv(ty[1])[pp[tx[1]]]
        assert hc[r] == r
        out.append((hc, hp))
    return out, len(T)

def orbits_of(gs, n):
    if not gs: return np.arange(n)
    a = np.concatenate([np.arange(n)] * len(gs)); b = np.concatenate(gs)
    return connected_components(coo_matrix((np.ones(len(a)), (a, b)), shape=(n, n)), directed=False)[1]

def solve_fixed(d, r, H, tl):
    rows, cols, m, n = d["rows"], d["cols"], int(d["npat"]), len(d["C"])
    corb = orbits_of([h[0] for h in H], n); porb = orbits_of([h[1] for h in H], m)
    nO, nP = corb.max() + 1, porb.max() + 1
    rep = np.full(nP, -1); first = np.unique(porb, return_index=True)[1]; rep[porb[first]] = first
    isrep = np.zeros(m, bool); isrep[first] = True; mask = isrep[rows]
    key = porb[rows[mask]].astype(np.int64) * nO + corb[cols[mask]]
    k, cnt = np.unique(key, return_counts=True); pr = (k // nO).astype(np.int32); oc = (k % nO).astype(np.int32)
    o = np.lexsort((pr, oc)); pr, oc, val = pr[o], oc[o], cnt[o].astype(float)
    start = np.searchsorted(oc, np.arange(nO + 1)).astype(np.int32)
    lb = np.zeros(nO); assert (corb == corb[r]).sum() == 1; lb[corb[r]] = 1
    h = highspy.Highs(); h.setOptionValue("output_flag", False)
    h.setOptionValue("time_limit", tl); h.setOptionValue("solver", SOLVER)
    h.addRows(nP, np.ones(nP), np.ones(nP), 0, np.array([], np.int32), np.array([], np.int32), np.array([]))
    h.addCols(nO, np.zeros(nO), lb, np.full(nO, highspy.kHighsInf), len(pr), start[:-1], pr, val)
    t0 = time.time(); h.run()
    return h.modelStatusToString(h.getModelStatus()), int(nP), int(nO), round(time.time() - t0, 1)

if __name__ == "__main__":
    TL, SOLVER = float(sys.argv[1]), sys.argv[2]
    for arg in sys.argv[3:]:
        i = int(arg.split(":")[0])
        X, C, need, d, gens = perms(i)
        _, _, c0, reps, weights, info = root_reduction(X, C, 9, 6, 3, log=lambda *a: None)
        if ":" in arg: reps = reps[:int(arg.split(":")[1])]
        out = []
        for r in reps:
            H, orb = stab_gens(r, gens)
            out.append((r, *solve_fixed(d, r, H, TL)))
            print(f"  {i} r={r}: {out[-1][1:]}", flush=True)
        print(json.dumps({"i": i, "name": str(d["name"]), "reps": len(reps), "infeasible": sum(o[1] == "Infeasible" for o in out), "feasible": sum(o[1] == "Optimal" for o in out),
                          "rows_max": max(o[2] for o in out), "sec": round(sum(o[4] for o in out), 1)}, ensure_ascii=False), flush=True)
