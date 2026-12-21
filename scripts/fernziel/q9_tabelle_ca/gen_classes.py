"""Vertreter aller Klassen von (n, 9^k, n-k+1)_9-MDS-Codes mit k >= 2, d = n-k+1 >= 5, n <= 10 (Länge 11 gibt es
nicht, Nr. 317/324/325/330 und Bush). Quellen (alles aus vorhandenen Programmen in ../mds_q9_t7, unverändert):
  k = 2:  Spezies von (10-m)-MOLS(9) = Netze mit Defizienz m: m = 0, 1, 2 aus den vier Ebenen (nets.py),
          m = 3: Ebenen + 36 maximale (EW), m = 4: species4.all_4mols() (74 + 22, EW).
  Ketten m = 1, 2, 3 (chain7.main, wie Nr. 317/324/325): (10,9^3,8); (9,9^3,7), (10,9^4,7); (8,9^3,6), (9,9^4,6), (10,9^5,6).
  Kette m = 4 (Nr. 330): lineare Klassen über Bögen bzw. Dualcodes (gf9lin.py), nichtlineare Klassen durch den
          Schichtschritt aus den beiden Spezies EWmax5:6/-2 und dualhall:81:0-1-2/-0 (Herkunft laut Nr. 330, §3);
          die teure desarguessche Stufe 2 -> 3 (4083 s) wird nicht wiederholt.
Ausgabe: classes.json = Liste {n, k, name, hash, src, words}. Aufruf im Verzeichnis work/."""
import json, os, sys, time
from nets import net_species
from ew_mols import load
from species import code_graph
from nautyutil import canon_hash
import chain7, species4
from step import layer_step2
from gf9lin import linear_reps

q = 9
out = []
def add(n, k, name, words, src):
    words = [tuple(w) for w in words]
    h = canon_hash(*code_graph(words, n, q))
    out.append({"n": n, "k": k, "name": name, "hash": h, "src": src, "words": words})
    return h

T0 = time.time()
# --- k = 2
sp4 = None
for m in range(0, 5):
    if m <= 2: lev = net_species(q, m, log=lambda *a: None)
    elif m == 3: lev = net_species(q, 3, log=lambda *a: None) + load("data/maxMOLS9.5.txt", 5)
    else:
        sp4 = species4.all_4mols(); lev = sp4
    for name, X in lev:
        add(10 - m, 2, name, X, "Spezies")
    print(f"k=2, n={10-m}: {len(lev)} Spezies  [{time.time()-T0:.0f} s]", flush=True)

# --- Ketten m = 1, 2, 3
for m, tmax in ((1, 4), (2, 5), (3, 6)):
    chain7.main(q, m, tmax, 4)
    R = json.load(open(f"chain_q{q}_m{m}_v2.json"))
    for lev in R["levels"][1:]:
        for name, c in lev["classes"]:
            add(lev["k"], lev["t"], f"m{m}:{name}", c, f"Kette m={m}")
    print(f"Kette m={m} fertig  [{time.time()-T0:.0f} s]", flush=True)

# --- Kette m = 4: lineare Klassen
lin = {}
for (n, k) in ((7, 3), (8, 4), (9, 5), (10, 6)):
    reps = linear_reps(n, k)
    for j, (h, words) in enumerate(sorted(reps.items())):
        add(n, k, f"lin[{n},{k}]#{j}", words, "linear (Bogen/Dualcode)")
    print(f"linear [{n},{k},{n-k+1}]_9: {len(reps)} Klassen  [{time.time()-T0:.0f} s]", flush=True)

# --- Kette m = 4: nichtlineare Klassen aus zwei Spezies
lin_hashes = {e["hash"] for e in out if e["src"].startswith("linear")}
spd = dict(sp4)
level = []
for nm in ("EWmax5:6/-2", "dualhall:81:0-1-2/-0"):
    os.makedirs("work_q9_m4/L3s", exist_ok=True)
    res = chain7.work((3, nm, nm, spd[nm], q, f"work_q9_m4/L3x_{nm.replace('/', '_').replace(':', '_')}.json", "sym"))
    print(f"  {nm}: markiert {res['labelled']}, Klassen {len(res['classes'])} [{res['sec']} s]", flush=True)
    for h, c in res["classes"]:
        if h not in [x[0] for x in level]: level.append((h, c))
t, k = 3, 7
while level:
    nonlin = [(h, c) for h, c in level if h not in lin_hashes]
    for h, c in level:
        tag = "linear" if h in lin_hashes else "nichtlinear"
        print(f"  ({k}, 9^{t}, {k-t+1}): t{t}c{h[:10]} {tag}", flush=True)
    for h, c in nonlin:
        add(k, t, f"t{t}c{h[:10]}", c, "Kette m=4 (Spezies EWmax5:6/-2, dualhall:81:0-1-2/-0)")
    nxt = []
    for h, c in nonlin:
        codes, info = layer_step2([tuple(w) for w in c], q, k, t + 1, log=lambda *a: None)
        for cc in codes:
            hh = canon_hash(*code_graph(cc, k + 1, q))
            if hh not in [x[0] for x in nxt]: nxt.append((hh, cc))
    level = nxt; t += 1; k += 1
print(f"Kette m=4 (nichtlinear) bis ({k-1}, 9^{t-1}) fertig  [{time.time()-T0:.0f} s]", flush=True)

# Doppelte innerhalb einer Zelle wären ein Fehler (jede Quelle liefert paarweise verschiedene Klassen)
cells = {}
for e in out:
    cells.setdefault((e["n"], e["k"]), set())
    assert e["hash"] not in cells[(e["n"], e["k"])], (e["name"], e["n"], e["k"])
    cells[(e["n"], e["k"])].add(e["hash"])
json.dump(out, open("classes.json", "w"))
print("Zellen:", {f"({n},{k})": len(v) for (n, k), v in sorted(cells.items())})
print(f"[gen_classes {time.time()-T0:.0f} s]")
