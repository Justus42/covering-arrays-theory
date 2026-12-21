"""Stufe (6,9^2,5) -> (7,9^3,5) für alle 96 Spezies mit Wurzel-Symmetrie (chain7.work, Methode sym), teuerste
zuerst (Reihenfolge nach Knuth-Schätzung est.txt), Ergebnisse in work_q9_m4/L3s/{i}.json (fortsetzbar)."""
import json, os, sys, time, multiprocessing as mp
from chain7 import work
sp = json.load(open("species4.json"))
est = {}
for line in open("est.txt"):
    i = int(line.split()[0]); est[i] = float(line.split("Knoten=")[1].split()[0])
order = sorted(range(len(sp)), key=lambda i: -est.get(i, 0))
os.makedirs("work_q9_m4/L3s", exist_ok=True)
jobs = [(3, i, sp[i][0], sp[i][1], 9, f"work_q9_m4/L3s/{i}.json", "sym") for i in order]
T0 = time.time()
with mp.Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as P:
    for n, res in enumerate(P.imap_unordered(work, jobs), 1):
        inf = res["info"]
        print(f"[{n}/96, {time.time()-T0:.0f} s] {res['name']}: Kandidaten {inf['cands']}, {inf.get('sym','')}; U-Vertreter {inf['unions']}, "
              f"markiert {res['labelled']}, Klassen {len(res['classes'])}; {inf.get('dlx','')} [{res['sec']} s]", flush=True)
