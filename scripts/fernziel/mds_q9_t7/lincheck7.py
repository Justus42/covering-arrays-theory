"""Vollständigkeitsprobe gegen die linearen Klassen (lin7.json) für die Kette chain_q9_m4_v2.json:
jede lineare Klasse [k, t, k-t+1]_9 muss in der Stufe t vorkommen; zusätzlich wird je Stufe gezählt, wie viele
Klassen linear sind (Stufe 2: linear <=> desarguessches Netz, nicht geprüft)."""
import json, sys
from species import code_graph
from nautyutil import canon_hash
L = json.load(open("lin7.json"))
R = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "chain_q9_m4_v2.json"))
ok = True
for lev in R["levels"]:
    t, k = lev["t"], lev["k"]
    if str(k) not in L: continue
    lin = L[str(k)]
    hs = {canon_hash(*code_graph([tuple(w) for w in c], k, 9)): n for n, c in lev["classes"]}
    linear = sorted(hs[h] for h in hs if h in lin); missing = [h for h in lin if h not in hs]
    ok &= not missing
    print(f"t={t} ({k}, 9^{t}, {k-t+1})_9: {len(hs)} Klassen, linear {len(linear)} {linear}; lineare Klassen {len(lin)}, nicht in der Kette: {len(missing)}", flush=True)
print("Vollständigkeitsprobe linear:", "BESTANDEN" if ok else "NICHT BESTANDEN")
