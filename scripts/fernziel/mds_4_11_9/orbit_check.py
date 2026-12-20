"""Bahnformel-Kontrolle für Stufe B.
Für eine feste Schicht X (Spezies-Vertreter) ist die Zahl L_X der markierten Erweiterungen
(Codes C der Länge k+1 mit Verkürzung an (k+1, 0) gleich X, Schichtsymbole 1..q-1 bis auf Umbenennung)
  L_X = sum_C  m_C(X) * |Aut(X)| / |Aut(C)|,
m_C(X) = Zahl der Positionen (Spalte c, Symbol s) von C, deren Verkürzung zu X äquivalent ist.
Die linke Seite kommt aus dlx (stage_b), die rechte aus nauty. Stimmen beide für jede Spezies, ist die
Klassenliste vollständig und ohne Doppelungen (sonst wäre die Summe zu klein bzw. zu groß)."""
import sys, json
from fractions import Fraction
from planes import all_planes
from species import main as species, net_code, code_graph
from nautyutil import aut, canon_hash

def grpsize(n, adj, cells):
    _, g = aut(n, adj, cells)
    # nauty schreibt z.B. 8398080 oder 1.23456e10
    if "e" in g:
        m, e = g.split("e"); 
        val = Fraction(m) * 10 ** int(e)
        assert val.denominator == 1, g
        return int(val)
    return int(g)

q = int(sys.argv[1])
planes = all_planes(q)
reps = species(q)
labelled = json.load(open(f"labelled_b_q{q}.json"))
classes = [list(map(tuple, c)) for c in json.load(open(f"codes_b_q{q}.json"))]
k = q
rep_hash, rep_aut = {}, {}
for name, P, linf, L in reps:
    X, *_ = net_code(planes[name], q, P, linf)
    g = code_graph(X, k, q)
    rep_hash[canon_hash(*g)] = f"{name}:{P}:{linf}"
    rep_aut[f"{name}:{P}:{linf}"] = grpsize(*g)
rhs = {key: Fraction(0) for key in rep_aut}
for ci, C in enumerate(classes):
    A = grpsize(*code_graph(C, k + 1, q))
    m = {}
    for c in range(k + 1):
        for s in range(q):
            sh = [tuple(w[:c] + w[c + 1:]) for w in C if w[c] == s]
            key = rep_hash[canon_hash(*code_graph(sh, k, q))]
            m[key] = m.get(key, 0) + 1
    print(f"Klasse {ci}: |Aut(C)| = {A}, Verkürzungen je Spezies: {m}")
    for key, mm in m.items():
        rhs[key] += Fraction(mm * rep_aut[key], A)
ok = True
for key in rep_aut:
    print(f"Spezies {key}: |Aut(X)| = {rep_aut[key]}, L_X(dlx) = {labelled[key]}, Bahnformel = {rhs[key]}")
    ok &= (rhs[key] == labelled[key])
print(f"q={q}: Bahnformel-Kontrolle", "BESTANDEN" if ok else "NICHT BESTANDEN")
