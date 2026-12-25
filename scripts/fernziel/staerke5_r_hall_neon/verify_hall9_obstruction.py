#!/usr/bin/env python3
"""verify_hall9_obstruction.py -- Exakte Analyse des Fortsetzungsfehlers in Hall(9)
Lage (81, {0, 1}) (und Vergleich mit den uebrigen Lagenbahnen).

Nur Python-Standardbibliothek; nutzt ebenen9.py und check_indep.py aus
scripts/fernziel/helium_ordnung9/ read-only.
"""
import collections
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HELIUM_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, '..', 'helium_ordnung9'))
sys.path.insert(0, HELIUM_DIR)

import ebenen9
import check_indep


def perm_mul(p, q):
    return [p[x] for x in q]


def perm_inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return r


def lage_img(pm, lp, lage):
    v, a, b = lage
    na, nb = lp[a], lp[b]
    if na > nb:
        na, nb = nb, na
    return (pm[v], na, nb)


def fmt_f9(x):
    d0, d1 = x % 3, x // 3
    if d1 == 0:
        return str(d0)
    if d0 == 0:
        return 'w' if d1 == 1 else f'{d1}w'
    return f'{d0}+w' if d1 == 1 else f'{d0}+{d1}w'


def main():
    print("=== Teil 1: Hall(9) Lage (81, {0, 1}) -- Fortsetzungsfehler & Bahnenstruktur ===")
    G, Q, gens = ebenen9.build_hall9()
    F, M, fr = ebenen9.fastkoerper(3)
    G_pg9, _, _ = ebenen9.build_pg(9)
    n = len(G)
    assert n == 91 and Q == 9

    J = [[-1] * n for _ in range(n)]
    PL = [[] for _ in range(n)]
    for li, g in enumerate(G):
        for p in g:
            PL[p].append(li)
        for i in range(Q + 1):
            for j in range(i + 1, Q + 1):
                J[g[i]][g[j]] = J[g[j]][g[i]] = li

    V, la, lb = 81, 0, 1
    vis_lines, vis_pts, arcs = check_indep.enum_arcs_and_types(n, Q, G, PL, J, V, la, lb)
    assert len(arcs) == 432
    assert 90 in vis_lines, "l_inf (Linie 90) muss sichtbare Gerade sein"

    # 1. Punkteverteilung auf allen 8 sichtbaren Geraden
    print(f"Sichtbare Geraden von (81, {{0, 1}}): {vis_lines} (90 = l_inf)")
    l_inf_hits = collections.Counter()
    aff_hits = collections.Counter()
    for arc, t, ea, eb in arcs:
        for p in arc:
            if p >= 81:
                l_inf_hits[p] += 1
            else:
                aff_hits[p] += 1
    assert dict(l_inf_hits) == {90: 432}, l_inf_hits
    assert len(aff_hits) == 63 and set(aff_hits.values()) == {48}
    print(f"  l_inf \\ {{81}} Treffer: {dict(l_inf_hits)} (Punkte 82..89 tragen je 0 Boegen)")
    print(f"  Alle 63 affinen sichtbaren Punkte tragen je 48 Boegen (alle durch u = 90).")

    # 2. Klassifikation der 432 Boegen gegen PG(2,9)
    arc_records = []
    pg_class_counts = collections.Counter()
    for arc, t, ea, eb in arcs:
        hit = [False] * n
        for i in range(len(arc)):
            for j in range(i + 1, len(arc)):
                for p in G[J[arc[i]][arc[j]]]:
                    hit[p] = True
        ext_pts = [p for p in G[la] + G[lb] if p != V and not hit[p]]
        assert len(ext_pts) == 1
        ext = ext_pts[0]
        O = list(arc) + [V, ext]
        # Kollinearitaet in PG(2,9)
        line_hits = collections.Counter(sum(1 for p in O if p in g) for g in G_pg9)
        mh = max(line_hits)
        n3 = line_hits.get(3, 0)
        n4 = line_hits.get(4, 0)
        # Check algebraic form (x-x0)*(y-y0)=c vs (x-x0)^3*(y-y0)=c
        aff = [(p % 9, p // 9) for p in list(arc) + [ext] if p < 81]
        x0 = next(x for x in range(9) if x not in {x for x, _ in aff})
        y0 = next(y for y in range(9) if y not in {y for _, y in aff})
        prods = {F.mul[F.sub[x][x0]][F.sub[y][y0]] for x, y in aff}
        frob_prods = {F.mul[fr[F.sub[x][x0]]][F.sub[y][y0]] for x, y in aff}
        is_conic = (len(prods) == 1 and next(iter(prods)) in F.sq)
        is_frob = (len(frob_prods) == 1 and next(iter(frob_prods)) not in F.sq)
        assert is_conic == (mh == 2)
        assert is_frob == (mh == 4)
        pg_class_counts[(t, mh, n3, n4)] += 1
        arc_records.append({
            'arc': arc, 'set': frozenset(arc), 'type': t, 'ext': ext,
            'x0': x0, 'y0': y0, 'mh': mh,
            'prod': next(iter(prods)) if is_conic else None,
            'frob_prod': next(iter(frob_prods)) if is_frob else None,
        })

    assert pg_class_counts == {
        ('a', 2, 0, 0): 36, ('a', 3, 4, 0): 144, ('a', 4, 0, 2): 36,
        ('b', 2, 0, 0): 36, ('b', 3, 4, 0): 144, ('b', 4, 0, 2): 36,
    }, pg_class_counts
    print("  PG(2,9)-Zerlegung der 432 Boegen (Typ, max_PG9_kollinear, #3-Sek, #4-Sek):")
    for k, v in sorted(pg_class_counts.items()):
        print(f"    {k}: {v}")

    # 3. Vollstaendige Aufzaehlung aller 336 9-Bueschel an u = 90
    k = len(arc_records)
    aff_sets = [frozenset(p for p in r['arc'] if p != 90) for r in arc_records]
    adj = [0] * k
    for i in range(k):
        for j in range(i + 1, k):
            if aff_sets[i].isdisjoint(aff_sets[j]):
                adj[i] |= 1 << j
                adj[j] |= 1 << i

    pencils = []

    def ext_cl(cl, cand):
        if len(cl) == Q:
            pencils.append(frozenset(cl))
            return
        if cand.bit_count() < Q - len(cl):
            return
        while cand:
            lb_bit = cand & -cand
            v = lb_bit.bit_length() - 1
            cand ^= lb_bit
            ext_cl(cl + [v], cand & adj[v])

    ext_cl([], (1 << k) - 1)
    assert len(pencils) == 336

    # 4. Direkte Pruefung fuer ALLE 336 Bueschel: 0 vertraegliche Restboegen!
    pure_ov_hist = None
    mix_ov_hist = None
    conic_pencils = collections.Counter()
    for P in pencils:
        P_sets = [arc_records[i]['set'] for i in P]
        # Pruefe Vertraeglichkeit mit allen 423 Restboegen
        compat = 0
        ov_hist = collections.Counter()
        for j in range(k):
            if j in P:
                continue
            s = arc_records[j]['set']
            mo = max(len(s & ps) for ps in P_sets)
            ov_hist[mo] += 1
            if mo <= 1:
                compat += 1
        assert compat == 0, "Unerwarteter vertraeglicher Restbogen!"
        na = sum(1 for i in P if arc_records[i]['type'] == 'a')
        nb = Q - na
        if na in (0, 9):
            if pure_ov_hist is None:
                pure_ov_hist = dict(sorted(ov_hist.items()))
            else:
                assert dict(sorted(ov_hist.items())) == pure_ov_hist
        else:
            if mix_ov_hist is None:
                mix_ov_hist = dict(sorted(ov_hist.items()))
            else:
                assert dict(sorted(ov_hist.items())) == mix_ov_hist
        if all(arc_records[i]['mh'] == 2 for i in P):
            conic_pencils[(na, nb)] += 1

    assert conic_pencils == {(9, 0): 4, (0, 9): 4}, conic_pencils
    print(f"  Alle 336 Bueschel (288 gemischt + 48 rein) haben EXAKT 0/423 vertraegliche Restboegen.")
    print(f"    Max-Schnitt-Verteilung (423 Restboegen) gegen jedes gemischte Bueschel: {mix_ov_hist}")
    print(f"    Max-Schnitt-Verteilung (423 Restboegen) gegen jedes reine Bueschel:     {pure_ov_hist}")
    print(f"  Bueschel allein aus den 72 vererbten Kegelschnitten: {dict(sorted(conic_pencils.items()))} (0 gemischt!)")

    # 5. Stabilisator Stab(81, {0,1}) in Aut(Hall(9)) und Transitivitaet auf Boegen/Buescheln
    # Direkte Erzeuger von Stab(81, {0,1}) via Schreier-Baum ueber die 360er Bahn
    start = (81, 0, 1)
    all_gens = list(gens) + [(perm_inv(pm), perm_inv(lp)) for pm, lp in gens]
    rep_map = {start: (list(range(n)), list(range(n)))}
    queue = collections.deque([start])
    while queue:
        cur = queue.popleft()
        pm_c, lp_c = rep_map[cur]
        for pm_g, lp_g in all_gens:
            nxt = lage_img(pm_g, lp_g, cur)
            if nxt not in rep_map:
                rep_map[nxt] = (perm_mul(pm_g, pm_c), perm_mul(lp_g, lp_c))
                queue.append(nxt)
    assert len(rep_map) == 360

    # Sammle erzeugende Elemente von Stab(start) (nur neue Elemente erweitern die Untergruppe)
    id_el = (tuple(range(n)), tuple(range(n)))
    stab = {id_el}
    stab_gens = []
    for cur, (pm_c, lp_c) in rep_map.items():
        for pm_g, lp_g in gens:
            nxt = lage_img(pm_g, lp_g, cur)
            pm_n, lp_n = rep_map[nxt]
            sg_p = tuple(perm_mul(perm_inv(pm_n), perm_mul(pm_g, pm_c)))
            sg_l = tuple(perm_mul(perm_inv(lp_n), perm_mul(lp_g, lp_c)))
            if (sg_p, sg_l) not in stab:
                stab_gens.append((sg_p, sg_l))
                # Schliessung der bisherigen Gruppe
                q_s = list(stab)
                while q_s:
                    p1, l1 = q_s.pop()
                    for p2, l2 in stab_gens:
                        np = tuple(perm_mul(p2, p1))
                        nl = tuple(perm_mul(l2, l1))
                        if (np, nl) not in stab:
                            stab.add((np, nl))
                            q_s.append((np, nl))
    assert len(stab) == 864, len(stab)
    print(f"  |Stab_Aut(Hall(9))(81, {{0, 1}})| = {len(stab)} (mit {len(stab_gens)} Erzeugern)")

    arc_idx = {r['set']: i for i, r in enumerate(arc_records)}
    p_idx = {P: i for i, P in enumerate(pencils)}

    # Bahnzerlegung der 432 Boegen
    vis_a = set()
    a_orbs = []
    for i in range(k):
        if i in vis_a:
            continue
        orb = {arc_idx[frozenset(pm[pt] for pt in arc_records[i]['arc'])] for pm, _ in stab}
        vis_a |= orb
        a_orbs.append(len(orb))
    assert a_orbs == [432], a_orbs

    # Bahnzerlegung der 336 Bueschel
    vis_p = set()
    p_orbs = []
    for i, P in enumerate(pencils):
        if i in vis_p:
            continue
        orb = set()
        for pm, _ in stab:
            imgP = frozenset(arc_idx[frozenset(pm[pt] for pt in arc_records[ai]['arc'])] for ai in P)
            orb.add(p_idx[imgP])
        vis_p |= orb
        na = sum(1 for ai in P if arc_records[ai]['type'] == 'a')
        p_orbs.append((len(orb), (na, Q - na)))
    assert sorted(sz for sz, _ in p_orbs) == [48, 288], p_orbs
    print(f"  Bahnen unter Stab(81, {{0, 1}}): Boegen={a_orbs}, Bueschel={p_orbs}")

    # 6. Zeugenbueschel aus HELIUM_REPARATUR_ORDNUNG9.md: exakte H-Invarianz (|H|=3)
    witness_sets = [
        frozenset([18, 28, 38, 52, 59, 71, 76, 90]),
        frozenset([19, 27, 44, 48, 56, 69, 77, 90]),
        frozenset([22, 29, 36, 51, 55, 70, 80, 90]),
        frozenset([20, 33, 43, 49, 62, 68, 75, 90]),
        frozenset([21, 32, 37, 53, 58, 65, 79, 90]),
        frozenset([23, 30, 40, 45, 61, 64, 78, 90]),
        frozenset([25, 35, 42, 50, 54, 66, 74, 90]),
        frozenset([24, 31, 41, 47, 57, 63, 73, 90]),
        frozenset([26, 34, 39, 46, 60, 67, 72, 90]),
    ]
    W = frozenset(arc_idx[ws] for ws in witness_sets)
    assert W in p_idx
    w_stab = []
    for pm, _ in stab:
        imgW = frozenset(arc_idx[frozenset(pm[pt] for pt in arc_records[ai]['arc'])] for ai in W)
        if imgW == W:
            w_stab.append(pm)
    assert len(w_stab) == 3, len(w_stab)
    # Pruefe, dass w_stab genau die x-Translationen um H = {0, 2+w, 1+2w} = {0, 5, 7} sind
    shifts = sorted({pm[0] % 9 for pm in w_stab})
    assert shifts == [0, 5, 7], shifts
    for pm in w_stab:
        s = pm[0] % 9
        for p in range(81):
            assert pm[p] == F.add[p % 9][s] + 9 * (p // 9)
    print(f"  Zeugenbueschel-Stabilisator: Ordnung {len(w_stab)}, genau x-Translationen um H = {[fmt_f9(s) for s in shifts]}")

    # Pruefe Zerlegung des Zeugenbueschels in 3 H-Bahnen
    by_class = collections.defaultdict(list)
    for ai in W:
        r = arc_records[ai]
        by_class[(r['type'], r['mh'])].append(r['x0'])
    assert {k_: sorted(v) for k_, v in by_class.items()} == {
        ('a', 2): [0, 5, 7],
        ('a', 3): [0, 5, 7],
        ('b', 4): [2, 4, 6],
    }, by_class
    print("  Zeugenbueschel-Zerlegung in 3 H-Bahnen (Typ, PG9-max_kol) -> x0-Werte:")
    for k_, xs in sorted(by_class.items()):
        print(f"    {k_}: {[fmt_f9(x) for x in sorted(xs)]}")

    # 7. Abgleich mit Hall(9) Lage (81, {0, 90}): 144 vererbte C2-Vollstaendige
    _, _, arcs_90 = check_indep.enum_arcs_and_types(n, Q, G, PL, J, 81, 0, 90)
    c90 = collections.Counter()
    for arc, t, ea, eb in arcs_90:
        A = list(arc) + [81]
        mh = max(sum(1 for p in A if p in g) for g in G_pg9)
        c90[(t, mh)] += 1
    assert c90 == {('b', 2): 36, ('b', 3): 144, ('b', 4): 36, ('n', 2): 144, ('n', 3): 576, ('n', 4): 144}, c90
    print(f"  Kontrolle Hall(9) (81, {{0, 90}}): {dict(sorted(c90.items()))} (a=0, 144 vererbte C2-vollstaendige 9-Boegen)")
    print("TEIL 1 OK (Fehler 0)")


if __name__ == '__main__':
    main()
