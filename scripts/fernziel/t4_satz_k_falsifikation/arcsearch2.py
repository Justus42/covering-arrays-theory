"""Zweitprogramm: erschoepfende Bogensuche mit Vorwaertspruefung, unabhaengig von arcsearch.c.

Methode: Erzeuger in umgekehrter Reihenfolge q, q-1, ..., 0. Nach jedem neuen Punkt p
wird fuer jedes Paar (a, b) frueherer Punkte der Kreis durch a, b, p bestimmt
(Tripel-Index) und sein Wert auf jedem noch freien Erzeuger verboten. Ein Bogen
entsteht genau dann, wenn nie ein verbotener Wert gewaehlt wird (vier Punkte auf
einem Kreis <=> der vierte liegt auf dem Kreis durch drei fruehere).
Aufruf: arcsearch2.py <tabelle>
"""
import itertools
import sys
import numpy as np


def main(path):
    with open(path) as fh:
        q, nc = map(int, fh.readline().split())
        T = np.array([list(map(int, fh.readline().split())) for _ in range(nc)], dtype=np.int64)
    ng = q + 1
    # Tripel-Index: (g1<g2<g3) -> Feld q^3 -> Kreis
    idx = {}
    for S in itertools.combinations(range(ng), 3):
        code = T[:, S[0]] * q * q + T[:, S[1]] * q + T[:, S[2]]
        arr = np.full(q ** 3, -1, dtype=np.int64)
        arr[code] = np.arange(nc)
        assert (arr >= 0).all(), "kein Index-1-OA"
        idx[S] = arr

    def circ(p1, p2, p3):
        pts = sorted([p1, p2, p3])
        S = tuple(p[0] for p in pts)
        return int(idx[S][pts[0][1] * q * q + pts[1][1] * q + pts[2][1]])

    order = list(range(ng - 1, -1, -1))
    forb = np.zeros((ng, q), dtype=np.int64)
    chosen = []
    stats = {"nodes": 0, "arcs": 0}
    depth_nodes = [0] * (ng + 1)

    def rec(d):
        stats["nodes"] += 1
        depth_nodes[d] += 1
        if d == ng:
            stats["arcs"] += 1
            return
        g = order[d]
        free = order[d + 1:]
        for v in range(q):
            if forb[g, v]:
                continue
            p = (g, v)
            cs = [circ(a, b, p) for a, b in itertools.combinations(chosen, 2)]
            if cs and free:
                vals = T[np.ix_(cs, free)]
                for j, h in enumerate(free):
                    np.add.at(forb[h], vals[:, j], 1)
            chosen.append(p)
            rec(d + 1)
            chosen.pop()
            if cs and free:
                for j, h in enumerate(free):
                    np.add.at(forb[h], vals[:, j], -1)

    rec(0)
    print(f"q={q} Zweitprogramm: Knoten {stats['nodes']} (je Tiefe {depth_nodes}), (q+1)-Boegen {stats['arcs']}")


if __name__ == "__main__":
    main(sys.argv[1])
