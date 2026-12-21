"""Klassifikationskette d = q+1-m-1 ... : Stufe 2 = Netze mit Defizienz m (aus den Ebenen), dann
Schichtschritt t -> t+1 (pipeline.layer_step) bis Länge q+2. Für m=2 ist das die Kette
(q-1, q^2, q-2) -> (q, q^3, q-2) -> (q+1, q^4, q-2) -> (q+2, q^5, q-2), also für q=9 die Frage t=5.
Je Stufe: Klassen (kanonische Form, nauty), markierte Erweiterungszahlen L_X je Vertreter X, |Aut|.
Ergebnisse nach chain_q{q}_m{m}.json."""
import sys, json, time
from nets import net_species
from species import code_graph
from nautyutil import canon_hash
from pipeline import layer_step, check_oa

def main(q, m, tmax=None, method="dlx", extra=None):
    k = q + 1 - m
    t = 2
    level = net_species(q, m, log=lambda *a: None)   # Liste (name, X)
    if extra:
        # nicht einbettbare (maximale) Netze nach Egan–Wanless ergänzen; Spezieszahl gegen EW Tab. 6 prüfen
        from ew_mols import load
        ext = load(extra, q - 1 - m)
        hs = {canon_hash(*code_graph(X, k, q)) for _, X in level}
        for nm, X in ext:
            h = canon_hash(*code_graph(X, k, q))
            assert h not in hs, f"{nm} schon unter den einbettbaren Netzen"
            hs.add(h)
        level = level + ext
        print(f"Ergänzt: {len(ext)} maximale Netze aus {extra}; zusammen {len(hs)} paarweise verschiedene Spezies")
    print(f"Stufe t=2: ({k}, {q}^2, {k-1})_{q}: {len(level)} Klassen")
    result = {"q": q, "m": m, "levels": [{"t": 2, "k": k, "classes": [[n, X] for n, X in level], "labelled": {}}]}
    tmax = tmax or (q + 2 - k + 2)
    while t < tmax:
        t += 1; k += 1
        t0 = time.time()
        classes, labelled = {}, {}
        for name, X in level:
            print(f" Schicht {name}:")
            codes, info = layer_step(X, q, k - 1, t, log=lambda s: print("  " + s, flush=True), method=method)
            labelled[name] = len(codes)
            for c in codes:
                assert check_oa(c, q, t)
                h = canon_hash(*code_graph(c, k, q))
                classes.setdefault(h, c)
        level = [(f"t{t}c{i}", c) for i, c in enumerate(classes.values())]
        print(f"Stufe t={t}: ({k}, {q}^{t}, {k-t+1})_{q}: {len(level)} Klassen  [{time.time()-t0:.1f} s]")
        result["levels"][-1]["labelled"] = labelled
        result["levels"].append({"t": t, "k": k, "classes": [[n, c] for n, c in level], "labelled": {}})
        if not level:
            break
    json.dump(result, open(f"chain_q{q}_m{m}{'_color' if method == 'color' else ''}{'_full' if extra else ''}.json", "w"))

if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), method=sys.argv[3] if len(sys.argv) > 3 else "dlx",
         extra=sys.argv[4] if len(sys.argv) > 4 else None)
