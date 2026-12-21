"""Zweitprogramm (Breitensuche aus indep_final.py, ohne cand2) für alle Klassen der Stufen 3..5, an denen die Kette
endet (cand2: 0 Kandidaten), und Positivprobe an einer Klasse mit Fortsetzung (Kandidatenzahl muss mit cand2 übereinstimmen)."""
import json, glob, time
from indep_final import bfs_count
R = json.load(open("chain_q9_m4_v2.json"))
cands = {}
for t in range(3, 8):
    for f in glob.glob(f"work_q9_m4/L{t}/*.json"):
        S = json.load(open(f)); cands[S["name"]] = S["info"]["cands"]
for lev in R["levels"][1:]:
    for name, c in lev["classes"]:
        if name not in cands or lev["t"] >= 6: continue
        t0 = time.time(); n = bfs_count([tuple(w) for w in c], 9, lev["t"] + 1)
        print(f"t={lev['t']} {name}: Breitensuche {n}, cand2 {cands[name]}, gleich {n == cands[name]} [{time.time()-t0:.0f} s]", flush=True)
