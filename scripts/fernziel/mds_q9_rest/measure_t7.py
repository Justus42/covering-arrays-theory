"""Kostenmessung t=7, Stufe 2 -> 3: vollständige DLX-Zählung der Vereinigungen U für ausgewählte 4-MOLS(9)-Spezies."""
import json, subprocess, sys, time
from pipeline import run_cand, pattern_cols, compress
sp = json.load(open("species4.json"))
for si in map(int, sys.argv[1:]):
    name, X = sp[si]; X = [tuple(w) for w in X]
    c, _ = run_cand(X, 9, 6, 2)
    cc, _ = pattern_cols(c, 6, 9, 3); rows, nc = compress(cc, set())
    inp = f"{nc} {len(rows)}\n" + "\n".join(f"{len(r)} " + " ".join(map(str, r)) for r in rows) + "\n"
    t = time.time(); r = subprocess.run(["./dlx", "0"], input=inp, capture_output=True, text=True)
    print(f"{name}: Kandidaten {len(c)}; {r.stderr.strip()}; {time.time()-t:.0f} s", flush=True)
