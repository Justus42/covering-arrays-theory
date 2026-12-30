"""Maximum-Matching in allgemeinen Graphen (Edmonds, Bluetenalgorithmus), eigener Code."""
from collections import deque


def max_matching(nv, edges):
    adj = [[] for _ in range(nv)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    match = [-1] * nv
    def lca(a, b, base, parent):
        used = [False] * nv
        while True:
            a = base[a]
            used[a] = True
            if match[a] == -1:
                break
            a = parent[match[a]]
        while True:
            b = base[b]
            if used[b]:
                return b
            b = parent[match[b]]
    def mark(v, b, children, base, blossom, parent):
        while base[v] != b:
            blossom[base[v]] = blossom[base[match[v]]] = True
            parent[v] = children
            children = match[v]
            v = parent[match[v]]
    def find(root):
        used = [False] * nv
        parent = [-1] * nv
        base = list(range(nv))
        used[root] = True
        q = deque([root])
        while q:
            v = q.popleft()
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and parent[match[to]] != -1):
                    cb = lca(v, to, base, parent)
                    blossom = [False] * nv
                    mark(v, cb, to, base, blossom, parent)
                    mark(to, cb, v, base, blossom, parent)
                    for i in range(nv):
                        if blossom[base[i]]:
                            base[i] = cb
                            if not used[i]:
                                used[i] = True
                                q.append(i)
                elif parent[to] == -1:
                    parent[to] = v
                    if match[to] == -1:
                        return to, parent
                    used[match[to]] = True
                    q.append(match[to])
        return -1, parent
    for v in range(nv):
        if match[v] == -1:
            for to in adj[v]:
                if match[to] == -1:
                    match[to], match[v] = v, to
                    break
    for v in range(nv):
        if match[v] == -1:
            end, parent = find(v)
            while end != -1:
                pv = parent[end]
                ppv = match[pv]
                match[end], match[pv] = pv, end
                end = ppv
    size = sum(1 for v in range(nv) if match[v] != -1) // 2
    # Selbstkontrolle
    for v in range(nv):
        if match[v] != -1:
            assert match[match[v]] == v
    return size


if __name__ == "__main__":
    # Kontrolle: Petersen-Graph (perfektes Matching 5), Dreieck (1), Fuenfkreis (2)
    pet = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    assert max_matching(10, pet) == 5
    assert max_matching(3, [(0, 1), (1, 2), (0, 2)]) == 1
    assert max_matching(5, [(i, (i + 1) % 5) for i in range(5)]) == 2
    print("matching ok")
