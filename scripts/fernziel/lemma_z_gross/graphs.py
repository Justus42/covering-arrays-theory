"""Graphenhilfen, nur Standardbibliothek: groesstes Matching (Edmonds, Bluetenalgorithmus),
groesste unabhaengige Menge (Verzweigung mit Bitmasken, fuer kleine Graphen) und
kleinste Knotenueberdeckung tau = n - alpha.
"""
from collections import deque


def max_matching(n, adj):
    """Edmonds' Bluetenalgorithmus, O(n^3). adj: Liste von Nachbarlisten. Gibt mate zurueck."""
    mate = [-1] * n
    for root in range(n):
        if mate[root] != -1:
            continue
        # BFS mit Bluetenkontraktion
        parent = [-1] * n
        base = list(range(n))
        used = [False] * n
        used[root] = True
        dq = deque([root])

        def lca(a, b):
            seen = [False] * n
            while True:
                a = base[a]
                seen[a] = True
                if mate[a] == -1:
                    break
                a = parent[mate[a]]
            while True:
                b = base[b]
                if seen[b]:
                    return b
                b = parent[mate[b]]

        def mark_path(v, b, child, blossom):
            while base[v] != b:
                blossom[base[v]] = blossom[base[mate[v]]] = True
                parent[v] = child
                child = mate[v]
                v = parent[mate[v]]

        found = -1
        while dq and found == -1:
            v = dq.popleft()
            for u in adj[v]:
                if base[v] == base[u] or mate[v] == u:
                    continue
                if u == root or (mate[u] != -1 and parent[mate[u]] != -1):
                    cb = lca(v, u)
                    blossom = [False] * n
                    mark_path(v, cb, u, blossom)
                    mark_path(u, cb, v, blossom)
                    for i in range(n):
                        if blossom[base[i]]:
                            base[i] = cb
                            if not used[i]:
                                used[i] = True
                                dq.append(i)
                elif parent[u] == -1:
                    parent[u] = v
                    if mate[u] == -1:
                        found = u
                        break
                    used[mate[u]] = True
                    dq.append(mate[u])
        if found != -1:
            u = found
            while u != -1:
                pv = parent[u]
                ppv = mate[pv]
                mate[u] = pv
                mate[pv] = u
                u = ppv
    return mate


def matching_size(n, adj):
    mate = max_matching(n, adj)
    for v in range(n):  # Selbstpruefung: mate ist ein Matching aus Kanten von adj
        if mate[v] != -1:
            assert mate[mate[v]] == v and mate[v] in adj[v]
    return sum(1 for v in range(n) if mate[v] > v), mate


def max_independent(n, adjmask):
    """Groesste unabhaengige Menge (Groesse und Bitmaske); adjmask[v] = Bitmaske der Nachbarn."""
    best = [0, 0]

    def rec(cand, size, chosen):
        if size + bin(cand).count("1") <= best[0]:
            return
        if cand == 0:
            best[0], best[1] = size, chosen
            return
        # Knoten mit hoechstem Grad in cand: nehmen oder nicht nehmen
        v = max((i for i in range(n) if cand >> i & 1), key=lambda i: bin(adjmask[i] & cand).count("1"))
        if bin(adjmask[v] & cand).count("1") == 0:
            rec(cand & ~(1 << v), size + 1, chosen | (1 << v))
            return
        rec(cand & ~(1 << v) & ~adjmask[v], size + 1, chosen | (1 << v))
        rec(cand & ~(1 << v), size, chosen)

    rec((1 << n) - 1, 0, 0)
    return best[0], best[1]


def tau_and_cover(n, edges):
    """tau = n - alpha mit einer kleinsten Knotenueberdeckung (als Liste); n klein."""
    adjmask = [0] * n
    for a, b in edges:
        adjmask[a] |= 1 << b
        adjmask[b] |= 1 << a
    alpha, indep = max_independent(n, adjmask)
    cover = [v for v in range(n) if not indep >> v & 1]
    for a, b in edges:
        assert a in cover or b in cover
    return n - alpha, cover


if __name__ == "__main__":
    import itertools
    import random
    rng = random.Random(1)
    # Selbsttest gegen Vollsuche auf kleinen Zufallsgraphen
    for trial in range(300):
        n = rng.randint(1, 9)
        p = rng.random()
        edges = [(a, b) for a, b in itertools.combinations(range(n), 2) if rng.random() < p]
        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
        m, _ = matching_size(n, adj)
        best = 0
        for r in range(len(edges) + 1):
            ok = False
            for sub in itertools.combinations(edges, r):
                vs = [x for e in sub for x in e]
                if len(vs) == len(set(vs)):
                    ok = True
                    break
            if ok:
                best = r
            else:
                break
        assert m == best, (n, edges, m, best)
        t, cover = tau_and_cover(n, edges)
        tb = min(r for r in range(n + 1) for C in itertools.combinations(range(n), r)
                 if all(a in C or b in C for a, b in edges))
        assert t == tb
    print("graphs.py: Matching und tau gegen Vollsuche geprueft (300 Zufallsgraphen)")
