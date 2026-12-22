import sys, time
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'lean_export'))
import export as E
cl = E.classes()
for cid, t in [("n09k4-01",4),("n09k4-02",4),("n09k4-03",4),("n09k5-01",5),("n09k5-02",5),("n09k5-03",5)]:
    t0=time.time()
    X,_ = E.words(cid, cl)
    P, sizes = E.cand_levels_np(X, t)
    nodes = sum(sizes[2:])
    print(cid, cl[cid]['table_name'], "cands", len(P), "sizes", sizes, "dfs nodes (levels>=3)", nodes, f"{time.time()-t0:.0f}s", flush=True)
