"""Stufe C: Erweiterung jeder Klasse aus Stufe B (als Schicht) zu einem (q+2, q^4, q-1)_q-Code."""
import sys, json
from pipeline import layer_step, check_oa
q = int(sys.argv[1])
classes = [list(map(tuple, c)) for c in json.load(open(f"codes_b_q{q}.json"))]
total = 0
for i, X in enumerate(classes):
    assert check_oa(X, q, 3)
    print(f"Klasse {i} von ({q+1}, {q}^3, {q-1})_{q} als Schicht:")
    codes, info = layer_step(X, q, q + 1, 4)
    for c in codes:
        assert check_oa(c, q, 4)
    total += len(codes)
    print(f"  ({q+2}, {q}^4, {q-1})_{q}-Codes mit dieser Schicht: {len(codes)}")
print(f"q={q}: Erweiterungen insgesamt: {total}")
