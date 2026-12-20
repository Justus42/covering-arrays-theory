"""Schreibt den in der Positivkontrolle gefundenen (10, 9^4, 7)_9-Code als CA(6561; 4, 10, 9) im kanonischen
Format (RULES.md §2) nach argv[1], dazu eine Negativkontrolle (letzte Zeile gestrichen) nach argv[2].
Brückentest: Die Pipeline-Prüfung check_oa und beide Verifier müssen übereinstimmen."""
import sys, json
from pipeline import layer_step, check_oa
q = 9
C = [tuple(w) for w in json.load(open("codes_b_q9.json"))[0]]
X = sorted({w[1:] for w in C})
codes, _ = layer_step(X, q, q, 4, log=lambda *a: None, max_unions=1)
code = sorted(codes[0])
assert check_oa(code, q, 4)
with open(sys.argv[1], "w") as f:
    f.write("\n".join(" ".join(map(str, w)) for w in code) + "\n")
with open(sys.argv[2], "w") as f:
    f.write("\n".join(" ".join(map(str, w)) for w in code[:-1]) + "\n")
print(f"Kontrollcode geschrieben: {len(code)} Zeilen, k = {len(code[0])}")
