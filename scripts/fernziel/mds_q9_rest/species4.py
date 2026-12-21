"""Alle Spezies von 4-MOLS(9) = (6, 9^2, 5)_9-Codes: maximale (EW, data/maxMOLS9.4.txt) und nicht maximale.
Ein nicht maximales 4-MOLS liegt in einem 5-MOLS, entsteht also durch Streichen einer Spalte aus einem der
56 Spezies-Vertreter von 5-MOLS(9) (20 aus den Ebenen, 36 maximale nach EW). Erwartet (EW Tab. 6): 96."""
import json
from nets import net_species
from ew_mols import load
from species import code_graph
from nautyutil import canon_hash

def all_4mols():
    q = 9
    five = net_species(q, 3, log=lambda *a: None) + load("data/maxMOLS9.5.txt", 5)
    out, seen = [], set()
    for name, X in five:
        for c in range(7):
            Y = [w[:c] + w[c + 1:] for w in X]
            h = canon_hash(*code_graph(Y, 6, q))
            if h not in seen:
                seen.add(h); out.append((f"{name}/-{c}", Y))
    nonmax = len(out)
    for name, X in load("data/maxMOLS9.4.txt", 4):
        h = canon_hash(*code_graph(X, 6, q))
        assert h not in seen, f"{name} doppelt"
        seen.add(h); out.append((name, X))
    emb = {canon_hash(*code_graph(X, 6, q)) for _, X in net_species(q, 4, log=lambda *a: None)}
    print(f"4-MOLS(9): nicht maximal {nonmax}, maximal {len(out) - nonmax}, zusammen {len(out)}; "
          f"davon einbettbar {len(emb & seen)} (aus den Ebenen: {len(emb)})")
    return out

if __name__ == "__main__":
    import sys, time
    from pipeline import run_cand
    sp = all_4mols()
    json.dump(sp, open("species4.json", "w"))
    cs = []
    for name, X in sp:
        c, st = run_cand(X, 9, 6, 2)
        cs.append(len(c))
    print("Kandidatenzahlen (benötigt 648): min", min(cs), "max", max(cs), "Summe", sum(cs), "unter 648:", sum(x < 648 for x in cs))
