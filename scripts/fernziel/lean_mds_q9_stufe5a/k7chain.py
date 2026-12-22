"""K7.2 / K7.3 of the t = 7 chain: candidates, union search tree and layer trees, as the Lean
checker ecRun/ecTo would see them (rule of export.ec_np_rec), with chain and segment statistics.
Usage: python3 k7chain.py <step: 2|3> [class ids...]"""
import sys, time, json, itertools
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'lean_export'))
import export as E

def tree_stats(recs, seg=300):
    nrec = len(recs); ch = [len(us) for _, us in recs]
    branching = sum(c >= 2 for c in ch); dead = sum(c == 0 for c in ch)
    # segments: a segment follows single children; it ends after `seg` records, at a branching
    # record, at a dead record (these close the branch) or before a leaf.
    segs = 0; cur = 0
    for c in ch:
        cur += 1
        if c != 1 or cur >= seg:
            segs += 1; cur = 0
    if cur: segs += 1
    return {"records": nrec, "children": sum(ch), "branching": branching, "dead": dead,
            "max_children": max(ch) if ch else 0, "segments": segs,
            "root_children": ch[0] if ch else 0, "chain_below_root": all(c <= 1 for c in ch[1:])}

def run(cid, t, cl):
    t0 = time.time()
    X, _ = E.words(cid, cl); X = sorted(X, key=E.enc)
    n = len(X[0])
    P, sizes = E.cand_levels_np(X, t)
    res = {"id": cid, "name": cl[cid]["table_name"], "n": n, "t": t, "words": len(X),
           "cands": int(len(P)), "need": 9 ** (t + 1) - 9 ** t, "cand_nodes": int(sum(sizes[2:]))}
    if len(P) == 0:
        res["union"] = None; res["sec"] = round(time.time() - t0); return res
    L = sorted((E.enc(tuple(int(v) for v in w)) for w in P), key=lambda e: E.skey(e, n))
    C = np.array([E.dec(e, n) for e in L], dtype=np.int64)
    PX, NP = E.pat_ids(np.array(X, dtype=np.int64), t + 1)
    adm = np.ones(NP, bool); adm[PX.ravel()] = False
    res["patterns_open"] = int(adm.sum())
    recs, sl = E.ec_np_rec(C, t + 1, adm)
    res["union"] = tree_stats(recs); res["union"]["solutions"] = len(sl)
    res["union_sec"] = round(time.time() - t0)
    lay = []
    for s in sl:
        t1 = time.time()
        lrecs, lsl = E.ec_np_rec(C[s], t)
        st = tree_stats(lrecs); st["layers"] = len(lsl); st["sizes"] = sorted(set(len(x) for x in lsl))
        st["sec"] = round(time.time() - t1)
        lay.append(st)
    res["layer_trees"] = lay
    res["sec"] = round(time.time() - t0)
    return res

if __name__ == "__main__":
    step = int(sys.argv[1]); cl = E.classes()
    pre, t = {2: ("n07k3-", 3), 3: ("n08k4-", 4)}[step]
    ids = sys.argv[2:] or sorted(c for c in cl if c.startswith(pre))
    for cid in ids:
        r = run(cid, t, cl)
        print(json.dumps(r), flush=True)
