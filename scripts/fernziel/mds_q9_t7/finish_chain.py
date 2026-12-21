"""Setzt die t=7-Kette zusammen: Stufe 2 = 96 Spezies (species4.json), Stufe 3 aus work_q9_m4/L3s (Wurzel-Symmetrie,
markierte Zahlen gewichtet), dann Stufen 4..7 mit chain7.work (ohne Symmetrie) parallel. Schreibt chain_q9_m4_v2.json.
Bricht ab, wenn nicht alle 96 Spezies in L3s vorliegen; mit --teil nur Vorausrechnung (Zwischenstand,
Cache je Klasse nach Hash in work_q9_m4/L{t}/), ohne Kettendatei."""
import json, os, sys, time, multiprocessing as mp
from chain7 import work
q = 9
sp = json.load(open("species4.json"))
done = {i for i in range(len(sp)) if os.path.exists(f"work_q9_m4/L3s/{i}.json")}
partial = "--teil" in sys.argv
assert partial or len(done) == len(sp), f"nur {len(done)} von {len(sp)} Spezies fertig"
lab, classes = {}, {}
for i in sorted(done):
    R = json.load(open(f"work_q9_m4/L3s/{i}.json"))
    assert R["name"] == sp[i][0]
    lab[R["name"]] = R["labelled"]
    for h, c in R["classes"]: classes.setdefault(h, c)
level = [(f"t3c{h[:10]}", classes[h]) for h in sorted(classes)]
R = {"q": q, "m": 4, "levels": [{"t": 2, "k": 6, "classes": sp, "labelled": lab},
                                {"t": 3, "k": 7, "classes": [[n, c] for n, c in level], "labelled": {}}]}
print(f"Stufe t=2: (6, 9^2, 5)_9: {len(sp)} Klassen; Stufe t=3: (7, 9^3, 5)_9: {len(level)} Klassen", flush=True)
t, k = 3, 7
while level and t < 7:
    t += 1; k += 1; T0 = time.time()
    d = f"work_q9_m4/L{t}"; os.makedirs(d, exist_ok=True)
    jobs = [(t, i, n, X, q, f"{d}/{n}.json") for i, (n, X) in enumerate(level)]
    cl, lb = {}, {}
    with mp.Pool(int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 4) as P:
        for res in P.imap_unordered(work, jobs):
            inf = res["info"]; lb[res["name"]] = res["labelled"]
            print(f"  {res['name']}: Kandidaten {inf['cands']}, U {inf['unions']}, Partitionen {sum(inf['partitions'])}, "
                  f"Klassen {len(res['classes'])}; {inf.get('dlx', '')} [{res['sec']} s]", flush=True)
            for h, c in res["classes"]: cl.setdefault(h, c)
    level = [(f"t{t}c{h[:10]}", cl[h]) for h in sorted(cl)]
    print(f"Stufe t={t}: ({k}, {q}^{t}, {k-t+1})_{q}: {len(level)} Klassen  [{time.time()-T0:.1f} s]", flush=True)
    R["levels"][-1]["labelled"] = lb
    R["levels"].append({"t": t, "k": k, "classes": [[n, c] for n, c in level], "labelled": {}})
if not partial:
    json.dump(R, open("chain_q9_m4_v2.json", "w"))
