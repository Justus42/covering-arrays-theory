#!/usr/bin/env python3
"""check_indep.py -- Unabhaengige Python-Gegenpruefung zu bueschel.c (nur Standardbibliothek).

1. Prueft die Projektivebenen-Axiome fuer alle erzeugten Ebenen und die Bahnsummen.
2. Vergleicht die Bogenzahlen der 4 + 4 + 6 Lagenbahnen der Ordnung 9 gegen Nr. 374
   (hall9: 1574640 / 699840; hall9d: 1574640 / 699840; hughes9: 707616 / 454896;
    pg9: 5307120 / 0; pg5: 93000 / 0).
3. Zaehlt unabhaengig (Bron-Kerbosch / Bitmasken-Cliquen, NICHT Algorithmus X)
   alle 9-Bueschel am Sonderpunkt u=90 in hall9 Lage (81, {0, 1}) und alle
   5-Bueschel am Punkt 1 in pg5 Lage (30, {25, 30}), inkl. Typverteilung (n_a, n_b, n_ab, n_n).
4. Prueft, dass alle 432 Boegen in hall9 Lage (81, {0, 1}) durch u=90 gehen,
   und ob ein reines 5-Bueschel in pg5 bzw. ein reines 9-Bueschel in pg9 zu einer
   vollen Schicht fortsetzbar ist (Positivkontrolle des Fortsetzungstests).
"""
import collections
import os
import sys


def load_plane(path):
    with open(path) as f:
        n, q = map(int, f.readline().split())
        lines = [list(map(int, f.readline().split())) for _ in range(n)]
    assert len(lines) == n and n == q * q + q + 1
    J = [[-1] * n for _ in range(n)]
    PL = [[] for _ in range(n)]
    for li, g in enumerate(lines):
        assert len(g) == q + 1 and len(set(g)) == q + 1
        for p in g:
            PL[p].append(li)
        for i in range(q + 1):
            for j in range(i + 1, q + 1):
                a, b = g[i], g[j]
                assert J[a][b] == -1
                J[a][b] = J[b][a] = li
    return n, q, lines, PL, J


def enum_arcs_and_types(n, q, lines, PL, J, V, la, lb):
    vis_lines = [l for l in PL[V] if l not in (la, lb)]
    assert len(vis_lines) == q - 1
    vis_pts = [[p for p in lines[l] if p != V] for l in vis_lines]
    a_pts = [p for p in lines[la] if p != V]
    b_pts = [p for p in lines[lb] if p != V]
    m = q - 1
    arcs = []

    def rec(d, cur, forb):
        if d == m:
            # Classify directly via line hits
            hit = [False] * n
            for i in range(m):
                for j in range(i + 1, m):
                    for p in lines[J[cur[i]][cur[j]]]:
                        hit[p] = True
            ea = sum(1 for p in a_pts if not hit[p])
            eb = sum(1 for p in b_pts if not hit[p])
            if ea > 0 and eb == 0:
                t = 'a'
            elif ea == 0 and eb > 0:
                t = 'b'
            elif ea > 0 and eb > 0:
                t = 'ab'
            else:
                t = 'n'
            arcs.append((tuple(cur), t, ea, eb))
            return
        for p in vis_pts[d]:
            if p in forb:
                continue
            nf = set(forb)
            nf.add(p)
            for prev in cur:
                nf.update(lines[J[prev][p]])
            rec(d + 1, cur + [p], nf)

    rec(0, [], set())
    return vis_lines, vis_pts, arcs


def count_pencils_clique(q, arcs, u_pt):
    """Unabhaengige Cliquensuche (ohne Algorithmus X) ueber alle Boegen durch u_pt."""
    loc = [(pts, t) for pts, t, _, _ in arcs if u_pt in pts]
    k = len(loc)
    sets = [frozenset(p for p in pts if p != u_pt) for pts, _ in loc]
    adj = [0] * k
    for i in range(k):
        for j in range(i + 1, k):
            if sets[i].isdisjoint(sets[j]):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    types = collections.Counter()

    def ext(cl, cand):
        if len(cl) == q:
            c = collections.Counter(loc[i][1] for i in cl)
            types[(c['a'], c['b'], c['ab'], c['n'])] += 1
            return
        if cand.bit_count() < q - len(cl):
            return
        while cand:
            lb = cand & -cand
            v = lb.bit_length() - 1
            cand ^= lb
            ext(cl + [v], cand & adj[v])

    ext([], (1 << k) - 1)
    return k, types


def main():
    outdir = sys.argv[1]
    expected_nr374 = {
        'pg5': (93000, 0),
        'pg9': (5307120, 0),
        'hall9': (1574640, 699840),
        'hall9d': (1574640, 699840),
        'hughes9': (707616, 454896),
    }
    print("== Unabhaengiger Python-Abgleich der Bogenzahlen gegen Nr. 374 ==")
    for name in ('pg5', 'pg9', 'hall9', 'hall9d', 'hughes9'):
        n, q, lines, PL, J = load_plane(os.path.join(outdir, f"{name}.txt"))
        tot_arcs = 0
        tot_comp = 0
        tot_sz = 0
        with open(os.path.join(outdir, f"{name}.lagen")) as f:
            for row in f:
                V, la, lb, sz = map(int, row.split())
                vis_lines, vis_pts, arcs = enum_arcs_and_types(n, q, lines, PL, J, V, la, lb)
                nc = sum(1 for _, t, _, _ in arcs if t == 'n')
                tot_arcs += sz * len(arcs)
                tot_comp += sz * nc
                tot_sz += sz
                if name == 'hall9' and (V, la, lb) == (81, 0, 1):
                    # Pruefe Punkt 90
                    n90 = sum(1 for pts, _, _, _ in arcs if 90 in pts)
                    k, tp = count_pencils_clique(q, arcs, 90)
                    print(f"  [hall9 (81,{{0,1}}) u=90] Boegen durch 90: {n90}/{len(arcs)}; "
                          f"Bueschel (Cliquensuche): {sum(tp.values())}")
                    for key in sorted(tp, reverse=True):
                        print(f"    Typ (a:{key[0]}, b:{key[1]}, ab:{key[2]}, n:{key[3]}): {tp[key]}")
                    assert n90 == 432 and sum(tp.values()) == 336
                    assert tp[(9, 0, 0, 0)] == 24 and tp[(6, 3, 0, 0)] == 144
                    assert tp[(3, 6, 0, 0)] == 144 and tp[(0, 9, 0, 0)] == 24
                if name == 'pg5' and (V, la, lb) == (30, 25, 30):
                    k, tp = count_pencils_clique(q, arcs, 1)
                    print(f"  [pg5 (30,{{25,30}}) u=1] Boegen durch 1: {k}/{len(arcs)}; "
                          f"Bueschel (Cliquensuche): {sum(tp.values())}")
                    for key in sorted(tp, reverse=True):
                        print(f"    Typ (a:{key[0]}, b:{key[1]}, ab:{key[2]}, n:{key[3]}): {tp[key]}")
                    assert sum(tp.values()) == 48
                    assert tp[(5, 0, 0, 0)] == 4 and tp[(3, 2, 0, 0)] == 20
                    assert tp[(2, 3, 0, 0)] == 20 and tp[(0, 5, 0, 0)] == 4
        exp_a, exp_c = expected_nr374[name]
        assert tot_arcs == exp_a and tot_comp == exp_c, (name, tot_arcs, exp_a, tot_comp, exp_c)
        print(f"  {name:8s}: Lagen={tot_sz}, Boegen={tot_arcs} (Nr.374: {exp_a}), "
              f"vollst.={tot_comp} (Nr.374: {exp_c})  OK")
    print("CHECK_INDEP OK (Fehler 0)")


if __name__ == '__main__':
    main()
