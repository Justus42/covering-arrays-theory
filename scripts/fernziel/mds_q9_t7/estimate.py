"""Knuth-Schätzer (Zufallspfade im DLX-Baum, dlx3 Schätzmodus) für die Stufe 2 -> 3 je Spezies von 4-MOLS(9).
Aufruf: estimate.py Pfade [Index ...]; ohne Indizes alle 96. Ausgabe: geschätzte Knoten je Spezies."""
import json, subprocess, sys, time
from step import run_cand2, _words
sp = json.load(open("species4.json"))
P = int(sys.argv[1]); idx = list(map(int, sys.argv[2:])) or range(len(sp))
for si in idx:
    X = [tuple(w) for w in sp[si][1]]
    c, _ = run_cand2(X, 9, 6, 2)
    t = time.time()
    o = subprocess.run(["./dlx3", "0", "0", str(P)], input=f"W 6 9 3 {len(X)} {len(c)}\n" + _words(X) + _words(c), capture_output=True, text=True)
    print(f"{si} {sp[si][0]}: Kandidaten {len(c)}; {o.stderr.strip()} [{time.time()-t:.1f} s]", flush=True)
