"""Tabelle je Klasse der Kette t = 7 (chain_q9_m4_v2.json): |Aut| (Traces), linear (lin7.json), Herkunft.
Stufe 3: alle Spezies von 4-MOLS(9), aus denen die Klasse entsteht (work_q9_m4/L3s); sonst Vorgängerklasse der
Schicht (letzte Spalte, Symbol 0)."""
import json, glob
from species import code_graph
from nautyutil import canon_hash, grpsize_traces
q = 9
R = json.load(open("chain_q9_m4_v2.json")); L = R["levels"]; lin = json.load(open("lin7.json"))
src3 = {}
for f in glob.glob("work_q9_m4/L3s/*.json"):
    S = json.load(open(f))
    for h, _ in S["classes"]: src3.setdefault(h, []).append(S["name"])
for i, lev in enumerate(L[1:], start=1):
    t, k = lev["t"], lev["k"]
    if not lev["classes"]: print(f"t={t} ({k}, {q}^{t}, {k-t+1})_{q}: keine Klassen"); continue
    prev = {canon_hash(*code_graph([tuple(w) for w in c], L[i-1]["k"], q)): n for n, c in L[i-1]["classes"]}
    for name, c in lev["classes"]:
        c = [tuple(w) for w in c]; g = code_graph(c, k, q); h = canon_hash(*g)
        if t == 3:
            src = "Spezies " + ", ".join(sorted(src3.get(h, ["?"])))
        else:
            src = prev.get(canon_hash(*code_graph([w[:-1] for w in c if w[-1] == 0], k - 1, q)), "?")
        print(f"t={t} ({k}, {q}^{t}, {k-t+1})_{q} {name}: |Aut| = {grpsize_traces(*g)}, linear: {'ja' if h in lin.get(str(k), {}) else 'nein'}, Herkunft: {src}", flush=True)
