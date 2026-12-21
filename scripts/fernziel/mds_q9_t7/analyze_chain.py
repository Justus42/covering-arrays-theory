"""Bahnformel-Kontrolle und Automorphismengruppen für jede Stufe der Kette (chain_q{q}_m{m}.json).
Für jeden Vertreter X der Stufe t-1:  L_X (dlx) = sum_C m_C(X) |Aut(X)| / |Aut(C)|  über die Klassen C der Stufe t,
m_C(X) = Zahl der Verkürzungspositionen (Spalte, Symbol) von C mit Ergebnis äquivalent zu X."""
import sys, json
from fractions import Fraction
from species import code_graph
from nautyutil import aut, canon_hash, grpsize_traces

def grpsize(n, adj, cells):
    g = grpsize_traces(n, adj, cells)
    if "e" in g:
        m, e = g.split("e"); v = Fraction(m) * 10 ** int(e); assert v.denominator == 1; return int(v)
    return int(g)

q, m = int(sys.argv[1]), int(sys.argv[2])
suf = sys.argv[3] if len(sys.argv) > 3 else ""
R = json.load(open(f"chain_q{q}_m{m}{suf}.json"))
levels = R["levels"]
ok_all = True
info = []
for li, lev in enumerate(levels):
    k, t = lev["k"], lev["t"]
    sizes = {}
    for name, c in lev["classes"]:
        c = [tuple(w) for w in c]
        sizes[name] = grpsize(*code_graph(c, k, q))
    lev["_aut"] = sizes
    print(f"Stufe t={t} ({k}, {q}^{t}, {k-t+1})_{q}: {len(sizes)} Klassen, |Aut| = {sorted(sizes.values(), reverse=True)}")
for li in range(1, len(levels)):
    prev, lev = levels[li - 1], levels[li]
    k = lev["k"]
    hprev = {}
    for name, c in prev["classes"]:
        hprev[canon_hash(*code_graph([tuple(w) for w in c], prev["k"], q))] = name
    rhs = {name: Fraction(0) for name, _ in prev["classes"]}
    for name, c in lev["classes"]:
        c = [tuple(w) for w in c]
        mm = {}
        for col in range(k):
            for s in range(q):
                sh = [w[:col] + w[col + 1:] for w in c if w[col] == s]
                key = hprev[canon_hash(*code_graph(sh, k - 1, q))]
                mm[key] = mm.get(key, 0) + 1
        print(f"  Klasse {name}: Verkürzungen je Vorgängerklasse {mm}")
        for key, v in mm.items():
            rhs[key] += Fraction(v * prev["_aut"][key], lev["_aut"][name])
    ok = all(rhs[n] == prev["labelled"][n] for n, _ in prev["classes"])
    nz = {n: (prev["labelled"][n], str(rhs[n])) for n, _ in prev["classes"] if prev["labelled"][n] or rhs[n]}
    print(f"  Bahnformel t={prev['t']}->{lev['t']}: (L_X dlx, Formel) ungleich 0: {nz}; übrige 0/0;",
          "BESTANDEN" if ok else "NICHT BESTANDEN")
    ok_all &= ok
print(f"q={q} m={m}: Bahnformel gesamt", "BESTANDEN" if ok_all else "NICHT BESTANDEN")
