"""Welche Klassen einer Kette sind linear? Vergleich der kanonischen Formen mit allen linearen
[k, t, k-t+1]_q-Codes (k-Bögen in PG(t-1, q), linear_arcs.py). Stufe t=2: linear <=> desarguessches Netz
(Code [k,2] = k Punkte von PG(1,q); deren Netz liegt in AG(2,q))."""
import sys, json
from linear_arcs import linear_classes
from species import code_graph
from nautyutil import canon_hash
q, m = int(sys.argv[1]), int(sys.argv[2])
suf = sys.argv[3] if len(sys.argv) > 3 else ""
R = json.load(open(f"chain_q{q}_m{m}{suf}.json"))
for lev in R["levels"]:
    t, k = lev["t"], lev["k"]
    if t < 3 or not lev["classes"]:
        continue
    lin, narcs = linear_classes(q, t - 1, k)
    hs = [canon_hash(*code_graph([tuple(w) for w in c], k, q)) for _, c in lev["classes"]]
    linear = [name for (name, _), h in zip(lev["classes"], hs) if h in lin]
    missing = [h for h in lin if h not in hs]
    print(f"t={t} ({k}, {q}^{t}, {k-t+1})_{q}: {len(hs)} Klassen, davon linear {len(linear)} {linear}; "
          f"lineare Klassen insgesamt {len(lin)} (aus {narcs} Bögen), nicht in der Kette: {len(missing)}", flush=True)
