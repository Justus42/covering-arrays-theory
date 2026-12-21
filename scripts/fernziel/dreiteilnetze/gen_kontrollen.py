"""Klassenvertreter der Kontrollen q = 7, 8 aus denselben Pipelines wie bei q = 9 (chain7.main, nets.net_species):
alle (n, q^k, n-k+1)_q-Codes mit d >= 5, soweit die Ketten sie liefern (Startstufe: in Ebenen eingebettete Netze;
bei q = 7, 8 ist nach Bruck/LKT jedes Netz der Defizienz m <= 3 einbettbar, Begründung siehe mds_q9_rest).
d = q - m, also m <= q - 5: q = 7: m = 1, 2; q = 8: m = 1, 2, 3.
Ausgabe: classes_q7.json, classes_q8.json im Format von classes.json."""
import json, time
from nets import net_species
from species import code_graph
from nautyutil import canon_hash
import chain7

T0 = time.time()
for q, ms in ((7, (1, 2)), (8, (1, 2, 3))):
    out = []
    for m in ms:
        chain7.main(q, m, q + 3, 4)
        R = json.load(open(f"chain_q{q}_m{m}_v2.json"))
        for lev in R["levels"]:
            for name, c in lev["classes"]:
                w = [tuple(x) for x in c]
                h = canon_hash(*code_graph(w, lev["k"], q))
                out.append({"n": lev["k"], "k": lev["t"], "name": f"m{m}:{name}", "hash": h, "src": f"Kette q={q} m={m}", "words": w})
    json.dump(out, open(f"classes_q{q}.json", "w"))
    cells = {}
    for e in out: cells[(e["n"], e["k"])] = cells.get((e["n"], e["k"]), 0) + 1
    print(f"q={q}: Zellen", {f"({n},{k})": v for (n, k), v in sorted(cells.items())}, f"[{time.time()-T0:.0f} s]", flush=True)
