"""Kontrolle: beschleunigte Kette (chain7.py, cand2/dlx2/color2) gegen die Kette aus mds_q9_rest (cand/dlx/color).
Vergleicht je Stufe die Menge der Klassen (Traces-Hash) und die markierten Erweiterungszahlen L_X."""
import sys, json
from species import code_graph
from nautyutil import canon_hash
q, m, old = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
A = json.load(open(old)); B = json.load(open(f"chain_q{q}_m{m}_v2.json"))
ok = True
H = lambda lev: {canon_hash(*code_graph([tuple(w) for w in c], lev["k"], q)): n for n, c in lev["classes"]}
for la, lb in zip(A["levels"], B["levels"]):
    ha, hb = H(la), H(lb)
    same = set(ha) == set(hb)
    la_lab = {h: la["labelled"].get(n, 0) for h, n in ha.items()}; lb_lab = {h: lb["labelled"].get(n, 0) for h, n in hb.items()}
    samel = la_lab == lb_lab
    print(f"q={q} m={m} t={la['t']}: Klassen alt {len(ha)}, neu {len(hb)}, gleich {same}; L_X gleich {samel}; Summe L_X {sum(la_lab.values())}")
    ok &= same and samel
if len(A["levels"]) != len(B["levels"]): print("Stufenzahl verschieden", len(A["levels"]), len(B["levels"])); ok = False
print(f"q={q} m={m}: Vergleich alt/neu", "BESTANDEN" if ok else "NICHT BESTANDEN")
