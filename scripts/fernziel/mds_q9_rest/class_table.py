"""Tabelle je Klasse einer Kette: Name, |Aut| (Traces), linear ja/nein, Herkunft (Vorgängerklassen mit Erweiterung)."""
import sys, json
from species import code_graph
from nautyutil import canon_hash, grpsize_traces
from linear_arcs import linear_classes
q, m, suf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
R = json.load(open(f"chain_q{q}_m{m}{suf}.json"))
L = R["levels"]
for i, lev in enumerate(L[1:], start=1):
    t, k = lev["t"], lev["k"]
    if not lev["classes"]: print(f"t={t}: keine Klassen"); continue
    lin, _ = linear_classes(q, t - 1, k)
    prev = {canon_hash(*code_graph([tuple(w) for w in c], L[i-1]["k"], q)): n for n, c in L[i-1]["classes"]}
    for name, c in lev["classes"]:
        c = [tuple(w) for w in c]
        g = code_graph(c, k, q)
        sh = [w[:-1] for w in c if w[-1] == 0]
        src = prev.get(canon_hash(*code_graph(sh, k - 1, q)), "?")
        print(f"t={t} ({k}, {q}^{t}, {k-t+1})_{q} {name}: |Aut| = {grpsize_traces(*g)}, linear: {'ja' if canon_hash(*g) in lin else 'nein'}, Schicht (Spalte {k}, Symbol 0): {src}", flush=True)
