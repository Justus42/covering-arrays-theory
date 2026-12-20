"""Stufe A1: Spezies der (q, q^2, q-1)_q-Codes = (q-2)-MOLS(q) = Netze mit q Parallelklassen.
Jedes solche Netz hat Defizienz 1 und ergänzt sich eindeutig zur affinen Ebene (Bruck), also
Spezies <-> Bahnen von Fahnen (P, l_inf) unter Aut(Pi), über alle projektiven Ebenen Pi der Ordnung q.
Gegenprobe: Isomorphietest der Netze selbst (Code als Graph) per nauty."""
import sys, itertools
from planes import all_planes
from nautyutil import aut, canon_hash, orbits_under

def incidence(lines):
    n = len(lines)
    adj = [set() for _ in range(2 * n)]
    for j, L in enumerate(lines):
        for p in L:
            adj[p].add(n + j); adj[n + j].add(p)
    return adj

def net_code(lines, q, P, linf):
    """Code-Wörter: affine Punkte; Koordinaten: Parallelklassen = Punkte auf linf ausser P (sortiert);
    Symbol: Index der Linie innerhalb der Klasse (sortiert)."""
    n = len(lines)
    on = [[] for _ in range(n)]
    for j, L in enumerate(lines):
        for p in L: on[p].append(j)
    dirs = [d for d in sorted(lines[linf]) if d != P]
    aff = [p for p in range(n) if p not in lines[linf]]
    classes = []
    for d in dirs:
        cl = sorted(j for j in on[d] if j != linf)
        classes.append({j: s for s, j in enumerate(cl)})
    words = []
    for p in aff:
        w = []
        for ci, d in enumerate(dirs):
            j = next(j for j in on[p] if j in classes[ci])
            w.append(classes[ci][j])
        words.append(tuple(w))
    return words, dirs, aff, classes

def code_graph(words, k, q):
    """Wort-Knoten 0..N-1, Symbol-Knoten N + i*q + s; Farbklassen: Wörter | Symbole."""
    N = len(words)
    n = N + k * q
    adj = [set() for _ in range(n)]
    for w, word in enumerate(words):
        for i, s in enumerate(word):
            v = N + i * q + s
            adj[w].add(v); adj[v].add(w)
    # Spalten-Struktur: Symbolknoten einer Spalte verbinden wir mit einem Spaltenknoten
    n2 = n + k
    adj += [set() for _ in range(k)]
    for i in range(k):
        for s in range(q):
            v = N + i * q + s
            adj[v].add(n + i); adj[n + i].add(v)
    cells = [list(range(N)), list(range(N, n)), list(range(n, n2))]
    return n2, adj, cells

def main(q):
    planes = all_planes(q)
    total = 0
    reps = []
    for name, lines in planes.items():
        n = len(lines)
        adj = incidence(lines)
        perms, grp = aut(2 * n, adj, [list(range(n)), list(range(n, 2 * n))])
        flags = [(p, j) for j in range(n) for p in lines[j]]
        orbs = orbits_under(perms, flags, lambda g, f: (g[f[0]], g[f[1] + n] - n))
        # Bahnformel-Kontrolle: Summe der Bahnlängen = Fahnenzahl
        assert sum(len(o) for o in orbs) == n * (q + 1)
        print(f"q={q} Ebene {name}: |Aut|={grp}, Fahnenbahnen={len(orbs)}, Längen={sorted(len(o) for o in orbs)}")
        for o in orbs:
            P, linf = min(o)
            reps.append((name, P, linf, len(o)))
        total += len(orbs)
    print(f"q={q}: Summe Fahnenbahnen = {total}")
    # Gegenprobe: paarweise Nicht-Isomorphie der Netz-Codes über kanonische Form
    hs = []
    for name, P, linf, _ in reps:
        words, *_ = net_code(planes[name], q, P, linf)
        hs.append(canon_hash(*code_graph(words, q, q)))
    print(f"q={q}: verschiedene kanonische Netz-Codes unter den Vertretern: {len(set(hs))} von {len(hs)}")
    return reps

if __name__ == "__main__":
    for q in map(int, sys.argv[1:] or ["7", "8", "9"]):
        main(q)
