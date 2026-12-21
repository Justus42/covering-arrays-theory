"""Kette für t = 7 (m = 4): Stufe 2 = 96 Spezies von 4-MOLS(9) (species4.json), dann Schichtschritte
(6,9^2,5) -> (7,9^3,5) -> ... -> (11,9^7,5), parallel über die Klassen einer Stufe (multiprocessing).
Je Klasse wird ein Ergebnis in work/L{t}/{i}.json abgelegt (fortsetzbar). Danach Klassen per Traces-Hash.
Aufruf: chain7.py q m t_ziel [Prozesse] [Startdatei]; Standard: Start species4.json (q=9, m=4).
Für Kontrollen (q=7,8; m=2,3) wird die Startstufe aus nets.py (+ EW-Daten bei q=9, m=3) gebildet."""
import sys, json, os, time, multiprocessing as mp
from step import layer_step2, layer_step_sym, check_oa_np
from species import code_graph
from nautyutil import canon_hash

def work(args):
    t, i, name, X, q, out = args[:6]
    method = args[6] if len(args) > 6 else "plain"
    if os.path.exists(out):
        return json.load(open(out))
    k = len(X[0]); t0 = time.time(); logs = []
    if method == "sym":
        codes, info = layer_step_sym([tuple(w) for w in X], q, k, t, log=logs.append)
    else:
        codes, info = layer_step2([tuple(w) for w in X], q, k, t, log=logs.append)
    hs = {}
    for c in codes:
        assert check_oa_np(c, q, t), "kein OA"
        h = canon_hash(*code_graph(c, k + 1, q))
        hs.setdefault(h, c)
    res = {"name": name, "labelled": info["labelled_weighted"] if method == "sym" else len(codes), "info": info, "log": logs, "classes": [[h, c] for h, c in hs.items()],
           "sec": round(time.time() - t0, 1)}
    json.dump(res, open(out + ".tmp", "w")); os.replace(out + ".tmp", out)
    return res

def start_level(q, m):
    if q == 9 and m == 4:
        return [(n, X) for n, X in json.load(open("species4.json"))]
    from nets import net_species
    lev = net_species(q, m, log=lambda *a: None)
    if q == 9 and m == 3:
        from ew_mols import load
        lev += load("data/maxMOLS9.5.txt", 5)
    return lev

def main(q, m, tmax, procs):
    base = f"work_q{q}_m{m}"
    level = start_level(q, m)
    k = q + 1 - m
    print(f"Stufe t=2: ({k}, {q}^2, {k-1})_{q}: {len(level)} Klassen", flush=True)
    R = {"q": q, "m": m, "levels": [{"t": 2, "k": k, "classes": [[n, X] for n, X in level], "labelled": {}}]}
    t = 2
    while t < tmax and level:
        t += 1; k += 1; T0 = time.time()
        d = f"{base}/L{t}"; os.makedirs(d, exist_ok=True)
        jobs = [(t, i, n, X, q, f"{d}/{i}.json") for i, (n, X) in enumerate(level)]
        classes, labelled = {}, {}
        with mp.Pool(procs) as P:
            for res in P.imap_unordered(work, jobs):
                labelled[res["name"]] = res["labelled"]
                inf = res["info"]
                print(f"  {res['name']}: Kandidaten {inf['cands']}, U {inf['unions']}, Partitionen {sum(inf['partitions'])}, "
                      f"Klassen {len(res['classes'])}; {inf.get('dlx', '')} [{res['sec']} s]", flush=True)
                for h, c in res["classes"]:
                    classes.setdefault(h, c)
        hs = sorted(classes)
        level = [(f"t{t}c{j}", classes[h]) for j, h in enumerate(hs)]
        print(f"Stufe t={t}: ({k}, {q}^{t}, {k-t+1})_{q}: {len(level)} Klassen  [{time.time()-T0:.1f} s Wanduhr]", flush=True)
        R["levels"][-1]["labelled"] = labelled
        R["levels"].append({"t": t, "k": k, "classes": [[n, c] for n, c in level], "labelled": {}})
        json.dump(R, open(f"chain_q{q}_m{m}_v2.json", "w"))

if __name__ == "__main__":
    a = sys.argv[1:]
    main(int(a[0]), int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 4)
