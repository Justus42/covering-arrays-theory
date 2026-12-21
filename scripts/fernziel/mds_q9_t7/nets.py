"""Spezies der Netze mit q+1-m Parallelklassen (Defizienz m), die in eine projektive Ebene der Ordnung q
eingebettet sind: Bahnen von Aut(Pi) auf Paaren (l_inf, m-Menge fehlender Richtungen auf l_inf).
Für m <= 2 und q >= 5 ist nach Bruck jedes solche Netz einbettbar; dann ist die Liste vollständig (bis auf LKT 1991).
Doppelte (isomorphe Netze aus verschiedenen Bahnen) werden über die kanonische Form entfernt."""
import itertools, sys
from planes import all_planes
from nautyutil import aut, canon_hash, orbits_under
from species import incidence, code_graph

def net_code_missing(lines, q, missing, linf):
    n = len(lines)
    on = [[] for _ in range(n)]
    for j, L in enumerate(lines):
        for p in L: on[p].append(j)
    dirs = [d for d in sorted(lines[linf]) if d not in missing]
    aff = [p for p in range(n) if p not in lines[linf]]
    classes = []
    for d in dirs:
        cl = sorted(j for j in on[d] if j != linf)
        classes.append({j: s for s, j in enumerate(cl)})
    words = []
    for p in aff:
        w = []
        for ci in range(len(dirs)):
            j = next(j for j in on[p] if j in classes[ci])
            w.append(classes[ci][j])
        words.append(tuple(w))
    return words

def net_species(q, m, log=print):
    planes = all_planes(q)
    reps = []
    for name, lines in planes.items():
        n = len(lines)
        adj = incidence(lines)
        perms, grp = aut(2 * n, adj, [list(range(n)), list(range(n, 2 * n))])
        items = [(j, M) for j in range(n) for M in itertools.combinations(sorted(lines[j]), m)]
        act = lambda g, it: (g[it[0] + n] - n, tuple(sorted(g[p] for p in it[1])))
        orbs = orbits_under(perms, items, act)
        assert sum(len(o) for o in orbs) == len(items)
        log(f"q={q} m={m} Ebene {name}: |Aut|={grp}, Bahnen={len(orbs)}, Längen={sorted(len(o) for o in orbs)}")
        for o in orbs:
            linf, M = min(o)
            reps.append((name, linf, M, len(o)))
    out, seen = [], {}
    for name, linf, M, L in reps:
        X = net_code_missing(planes[name], q, M, linf)
        h = canon_hash(*code_graph(X, q + 1 - m, q))
        if h in seen:
            log(f"  Doppelt: {name} l={linf} M={M} isomorph zu {seen[h]}")
            continue
        seen[h] = f"{name}:{linf}:{M}"
        out.append((f"{name}:{linf}:{'-'.join(map(str, M))}", X))
    log(f"q={q} m={m}: {len(reps)} Bahnen, {len(out)} paarweise nicht äquivalente Netz-Codes")
    return out

if __name__ == "__main__":
    q, m = int(sys.argv[1]), int(sys.argv[2])
    net_species(q, m)
