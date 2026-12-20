"""Positivkontrolle für den Schichtschritt mit t = 4: Aus der Schicht X = punktierter Stufe-B-Code
(q, q^3, q-2)_q muss sich ein (q+1, q^4, q-2)_q-Code finden lassen (linear: (q+1)-Bogen in PG(3,q), Normkurve).
Gesucht wird nur die erste Vereinigung (Existenznachweis), Ergebnis direkt als OA der Stärke 4 geprüft."""
import sys, json
from pipeline import layer_step, check_oa
q = int(sys.argv[1])
found = False
for ci, Cl in enumerate(json.load(open(f"codes_b_q{q}.json"))):
    C = [tuple(w) for w in Cl]
    for col in range(q + 1):
        X = sorted({w[:col] + w[col + 1:] for w in C})     # Punktierung an Spalte col
        assert len(X) == q ** 3 and check_oa(X, q, 3)
        print(f"Klasse {ci}, punktiert an Spalte {col}:")
        codes, info = layer_step(X, q, q, 4, max_unions=1)
        ok = all(check_oa(c, q, 4) for c in codes)
        print(f"  gefundene ({q+1}, {q}^4, {q-2})_{q}-Codes aus der ersten Vereinigung: {len(codes)}; alle OA-Stärke 4: {ok}")
        if codes and ok:
            found = True
            break
    if found:
        break
print(f"q={q}: Positivkontrolle Schichtschritt t=4", "BESTANDEN" if found else "NICHT BESTANDEN")
