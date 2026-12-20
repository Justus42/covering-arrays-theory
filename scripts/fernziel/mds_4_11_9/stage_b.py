"""Stufe B: Klassifikation der (q+1, q^3, q-1)_q-Codes = OA(q^3; 3, q+1, q) Index 1, aus allen Spezies der Schicht."""
import sys, json
from planes import all_planes
from species import main as species, net_code, code_graph
from nautyutil import canon_hash
from pipeline import layer_step, check_oa

def classify(q):
    planes = all_planes(q)
    classes = {}
    labelled = {}
    for name, P, linf, L in species(q):
        X, *_ = net_code(planes[name], q, P, linf)
        print(f"Schicht-Spezies {name} (P={P}, l={linf}, Fahnenbahn {L}):")
        codes, info = layer_step(X, q, q, 3)
        for c in codes:
            assert check_oa(c, q, 3)
            h = canon_hash(*code_graph(c, q + 1, q))
            classes.setdefault(h, c)
        print(f"  Codes (markiert): {len(codes)}")
        labelled[f"{name}:{P}:{linf}"] = len(codes)
    print(f"q={q}: Äquivalenzklassen von ({q+1}, {q}^3, {q-1})_{q}-Codes: {len(classes)}")
    json.dump(labelled, open(f"labelled_b_q{q}.json", "w"))
    return classes

if __name__ == "__main__":
    q = int(sys.argv[1])
    cl = classify(q)
    with open(f"codes_b_q{q}.json", "w") as f:
        json.dump([c for c in cl.values()], f)
