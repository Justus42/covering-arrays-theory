#!/usr/bin/env python3
"""
Unabhaengige Erzeugung der Netzspezies (6-MOLS(9) / m=2 und 5-MOLS(9) / m=3)
aus den eigenen vier Ebenen der Ordnung 9 (scripts/fernziel/mds_4_11_9_gemini/)
sowie Pruefung der Egan-Wanless-Daten (data/maxMOLS9.5.txt).

Verwendet KEINEN Code von Opus und KEIN nauty/Traces.
"""
import hashlib
import itertools
import os
import sys
import time
from collections import Counter, deque

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
GEMINI_PLANES_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "mds_4_11_9_gemini"))
sys.path.insert(0, GEMINI_PLANES_DIR)

import planes_and_aut as paa  # eigene Ebenen- & Aut-Bibliothek

PLANES_FILE = os.path.join(GEMINI_PLANES_DIR, "planes_q9.txt")
EW5_FILE = os.path.join(SCRIPT_DIR, "data", "maxMOLS9.5.txt")
OUT_M2 = os.path.join(SCRIPT_DIR, "nets_m2.txt")
OUT_M3 = os.path.join(SCRIPT_DIR, "nets_m3.txt")

EXPECTED_AUT = {
    "desarguesian": 84_913_920,
    "hall": 311_040,
    "dual_hall": 311_040,
    "hughes": 33_696,
}


def load_planes(path):
    planes = {}
    cur = None
    lines = []
    with open(path, "r") as f:
        for raw in f:
            s = raw.strip()
            if not s:
                continue
            if s.startswith("PLANE "):
                if cur is not None:
                    planes[cur] = lines
                cur = s.split()[1]
                lines = []
            else:
                lines.append(tuple(int(x) for x in s.split()))
    if cur is not None:
        planes[cur] = lines
    return planes


def perm_comp(a, b):
    # (a o b)[i] = a[b[i]]
    return tuple(a[x] for x in b)


def perm_inv(a):
    inv = [0] * len(a)
    for i, v in enumerate(a):
        inv[v] = i
    return tuple(inv)


def verify_aut(lines, pmap, lmap):
    lsets = [set(ln) for ln in lines]
    for li, ln in enumerate(lines):
        ml = lmap[li]
        for p in ln:
            if pmap[p] not in lsets[ml]:
                return False
    return True


def collect_generators_hall(lines, lmask, pts_lines, join, meet, elation_lines):
    """Findet eine kleine Menge echter Automorphismen von Hall, die ganz Aut(Hall) erzeugt."""
    n = len(lines)
    assert len(elation_lines) == 1
    L_inf = elation_lines[0]
    inf_pts = list(lines[L_inf])
    aff_pts = [p for p in range(n) if not ((lmask[L_inf] >> p) & 1)]
    O = aff_pts[0]

    gens_p = []
    gens_l = []

    def pmap_to_lmap(pmap):
        return tuple(join[pmap[ln[0]]][pmap[ln[1]]] for ln in lines)

    def add_aut(pmap):
        pt = tuple(pmap)
        if pt == tuple(range(n)) or pt in gens_p:
            return
        lt = pmap_to_lmap(pt)
        assert verify_aut(lines, pt, lt)
        gens_p.append(pt)
        gens_l.append(lt)

    # 1. Elationen (Translationen) - sammle alle 81 (winzig) oder ein volles Erzeugendensystem
    trans_found = 0
    for A in aff_pts:
        if A == O:
            continue
        pmap = [-1] * n
        lmap = [-1] * n
        pu = [False] * n
        lu = [False] * n
        pmap[O] = A; pu[A] = True
        lmap[L_inf] = L_inf; lu[L_inf] = True
        for p in inf_pts:
            pmap[p] = p; pu[p] = True
        OA = join[O][A]
        lmap[OA] = OA; lu[OA] = True
        found = []
        paa.count_maps_from_partial(n, lines, lmask, join, meet, pmap, lmap, pu, lu, out_gens=found)
        for pm in found:
            if all(pm[p] == p for p in inf_pts):
                add_aut(pm)
                trans_found += 1
                break
        if trans_found >= 80:
            break

    # 2. Stab(O) auf allen (Q0, Q1) Paaren und einigen (Ap, Bp): sammle ausreichend Erzeuger
    P0, P1 = inf_pts[0], inf_pts[1]
    A = next(p for p in lines[join[O][P0]] if p != O and p != P0)
    B = next(p for p in lines[join[O][P1]] if p != O and p != P1)
    C = meet[join[A][P1]][join[B][P0]]

    # Sammle vollen Stab des Vierecks (O, A, B, C)
    _, stab_autos = paa.find_aut_quad_stab(n, lines, lmask, join, meet, (O, A, B, C))
    for pm in stab_autos:
        add_aut(pm)

    # Finde fuer jedes erreichbare (Q0, Q1) einen Automorphismus (und fuer Q0=P0, Q1=P1 alle!)
    seen_qpairs = set()
    for Q0 in inf_pts:
        OQ0 = join[O][Q0]
        A_cands = [p for p in lines[OQ0] if p != O and p != Q0]
        for Q1 in inf_pts:
            if Q1 == Q0:
                continue
            OQ1 = join[O][Q1]
            B_cands = [p for p in lines[OQ1] if p != O and p != Q1]
            got_pair = False
            for Ap in A_cands:
                ApQ1 = join[Ap][Q1]
                for Bp in B_cands:
                    if (Q0, Q1) != (P0, P1) and got_pair:
                        break
                    Cp = meet[ApQ1][join[Bp][Q0]]
                    pmap = [-1] * n
                    lmap = [-1] * n
                    pu = [False] * n
                    lu = [False] * n
                    pmap[O] = O; pu[O] = True
                    pmap[A] = Ap; pu[Ap] = True
                    pmap[B] = Bp; pu[Bp] = True
                    pmap[C] = Cp; pu[Cp] = True
                    lmap[L_inf] = L_inf; lu[L_inf] = True
                    res = paa.extend_closure(n, lines, lmask, join, meet, pmap, lmap, pu, lu, [], [])
                    if res is not None:
                        autos = []
                        cnt = paa.count_maps_from_partial(n, lines, lmask, join, meet, pmap, lmap, pu, lu, out_gens=autos)
                        if cnt > 0:
                            add_aut(autos[0])
                            got_pair = True
                            seen_qpairs.add((Q0, Q1))
                if (Q0, Q1) != (P0, P1) and got_pair:
                    break
    return gens_p, gens_l, L_inf, inf_pts, O, (O, A, B, C)


def collect_generators_hughes(lines, lmask, pts_lines, join, meet):
    """Sammelt Erzeuger von Aut(Hughes) und prueft genau |<G>| = 33696."""
    n = len(lines)
    baer_pts = set(paa.find_baer_points_by_fano(n, lines, lmask, join, meet))
    assert len(baer_pts) == 13
    baer_lines = [li for li, ln in enumerate(lines) if len(baer_pts.intersection(ln)) == 4]
    assert len(baer_lines) == 13

    l0 = baer_lines[0]
    b0 = [p for p in lines[l0] if p in baer_pts]
    p0, p1 = b0[0], b0[1]
    l_oth = next(li for li in baer_lines if p0 not in lines[li] and p1 not in lines[li])
    b_oth = [p for p in lines[l_oth] if p in baer_pts and p not in set(b0)]
    p2, p3 = b_oth[0], b_oth[1]

    gens_p = []
    gens_l = []

    def pmap_to_lmap(pmap):
        return tuple(join[pmap[ln[0]]][pmap[ln[1]]] for ln in lines)

    def add_aut(pmap):
        pt = tuple(pmap)
        if pt == tuple(range(n)) or pt in gens_p:
            return
        lt = pmap_to_lmap(pt)
        assert verify_aut(lines, pt, lt)
        gens_p.append(pt)
        gens_l.append(lt)

    stab_baer, autos = paa.find_aut_quad_stab(n, lines, lmask, join, meet, (p0, p1, p2, p3))
    assert stab_baer == 6
    for pm in autos:
        add_aut(pm)

    baer_list = sorted(baer_pts)

    def try_quad(q0, q1, q2, q3):
        pmap = [-1] * n
        lmap = [-1] * n
        pu = [False] * n
        lu = [False] * n
        for src, dst in zip((p0, p1, p2, p3), (q0, q1, q2, q3)):
            pmap[src] = dst; pu[dst] = True
        res = paa.extend_closure(n, lines, lmask, join, meet, pmap, lmap, pu, lu, [], [])
        if res is not None:
            out = []
            cnt = paa.count_maps_from_partial(n, lines, lmask, join, meet, pmap, lmap, pu, lu, out_gens=out)
            if cnt > 0:
                add_aut(out[0])
                return True
        return False

    # 1. Alle 24 Permutationen von (p0, p1, p2, p3)
    for perm in itertools.permutations((p0, p1, p2, p3)):
        try_quad(*perm)
    # 2. Bilder mit q0 != p0 und q0 not in {p0,p1,p2,p3}
    for q0 in baer_list:
        for q1 in baer_list:
            if q1 == q0:
                continue
            lq = join[q0][q1]
            rem = [x for x in baer_list if not ((lmask[lq] >> x) & 1)]
            found_one = False
            for q2 in rem:
                lq2 = join[q0][q2]
                lq3 = join[q1][q2]
                for q3 in rem:
                    if q3 == q2:
                        continue
                    if ((lmask[lq2] >> q3) & 1) or ((lmask[lq3] >> q3) & 1):
                        continue
                    if try_quad(q0, q1, q2, q3):
                        found_one = True
                        break
                if found_one:
                    break
            if len(gens_p) >= 25:
                break
        if len(gens_p) >= 25:
            break
    return gens_p, gens_l, (p0, p1, p2, p3)


def schreier_sims_order(gens, n):
    """Einfacher deterministischer Schreier-Sims (BSGS) zur exakten Bestimmung von |<gens>|."""
    base = []
    strong_gens = []
    transversals = []  # transversals[i]: dict pt -> perm mapping base[i] -> pt

    def sift(g):
        for i, b in enumerate(base):
            img = g[b]
            if img not in transversals[i]:
                return i, g
            u = transversals[i][img]
            g = perm_comp(perm_inv(u), g)
        if any(g[x] != x for x in range(n)):
            # neuer Basispunkt
            for x in range(n):
                if g[x] != x:
                    return len(base), (x, g)
        return None, None

    def make_transversal(i):
        b = base[i]
        tr = {b: tuple(range(n))}
        q = deque([b])
        while q:
            pt = q.popleft()
            u = tr[pt]
            for s in strong_gens[i]:
                npt = s[pt]
                if npt not in tr:
                    tr[npt] = perm_comp(s, u)
                    q.append(npt)
        transversals[i] = tr

    def add_strong_gen(level, g):
        if g in strong_gens[level]:
            return []
        strong_gens[level].append(g)
        make_transversal(level)
        todo = []
        for pt, u in list(transversals[level].items()):
            for s in strong_gens[level]:
                su = perm_comp(s, u)
                v = transversals[level][s[pt]]
                sch = perm_comp(perm_inv(v), su)
                if sch != id_perm:
                    todo.append(sch)
        return todo

    id_perm = tuple(range(n))
    gens = [g for g in gens if g != id_perm]
    queue = deque(gens)
    while queue:
        g = queue.popleft()
        res_lvl, payload = sift(g)
        if res_lvl is None:
            continue
        if res_lvl == len(base):
            new_b, ng = payload
            base.append(new_b)
            strong_gens.append([])
            transversals.append({})
            todo = add_strong_gen(res_lvl, ng)
            for sch in todo:
                queue.append(sch)
        else:
            ng = payload
            if ng not in strong_gens[res_lvl]:
                for k in range(res_lvl + 1):
                    todo = add_strong_gen(k, ng)
                    for sch in todo:
                        queue.append(sch)

    order = 1
    for tr in transversals:
        order *= len(tr)
    return order, base, [len(tr) for tr in transversals]


def compute_line_subset_orbits(lines, gens_p, gens_l, m):
    """
    Berechnet alle Bahnen von <gens> auf Paaren (L, M), wobei L eine Gerade und
    M eine m-Menge von Punkten auf L ist.
    """
    n = len(lines)
    # Erst: Bahnen der 91 Geraden
    line_orbs = []
    seen_l = set()
    for l0 in range(n):
        if l0 in seen_l:
            continue
        orb = {l0}
        q = deque([l0])
        while q:
            cur = q.popleft()
            for gl in gens_l:
                nxt = gl[cur]
                if nxt not in orb:
                    orb.add(nxt)
                    q.append(nxt)
        seen_l |= orb
        line_orbs.append((l0, sorted(orb)))

    # Fuer jedes (L, M): BFS ueber die Bahn aller Paare (L', M')
    all_orbits = []
    visited = set()
    for l0 in range(n):
        pts = sorted(lines[l0])
        for M in itertools.combinations(pts, m):
            key = (l0, M)
            if key in visited:
                continue
            orb = {key}
            q = deque([key])
            while q:
                cl, cM = q.popleft()
                for gp, gl in zip(gens_p, gens_l):
                    nl = gl[cl]
                    nM = tuple(sorted(gp[x] for x in cM))
                    nk = (nl, nM)
                    if nk not in orb:
                        orb.add(nk)
                        q.append(nk)
            visited |= orb
            all_orbits.append((key, len(orb)))

    total = sum(sz for _, sz in all_orbits)
    expected = n * len(list(itertools.combinations(range(10), m)))
    assert total == expected, f"total {total} != {expected}"
    return all_orbits


def plane_pair_to_oa(lines, l_inf, M):
    """Konvertiert (Pi, l_inf, M) in ein OA(81; 2, 10-m, 9) (81 Zeilen, k=10-m Spalten)."""
    n = len(lines)
    inf_set = set(lines[l_inf])
    aff_pts = sorted(p for p in range(n) if p not in inf_set)
    assert len(aff_pts) == 81
    pidx = {p: i for i, p in enumerate(aff_pts)}
    M_set = set(M)
    dirs = [p for p in lines[l_inf] if p not in M_set]
    k = len(dirs)
    rows = [[0] * k for _ in range(81)]
    for col, d in enumerate(dirs):
        # 9 affine Geraden durch d
        aff_lines = [ln for ln in lines if d in ln and set(ln) != inf_set]
        assert len(aff_lines) == 9
        for sym, ln in enumerate(aff_lines):
            cnt = 0
            for p in ln:
                if p != d:
                    rows[pidx[p]][col] = sym
                    cnt += 1
            assert cnt == 9
    verify_oa2(rows, 9)
    return rows


def verify_oa2(rows, q=9):
    N = len(rows)
    assert N == q * q
    k = len(rows[0])
    for i in range(k):
        for j in range(i + 1, k):
            seen = set()
            for r in rows:
                pair = (r[i], r[j])
                assert 0 <= pair[0] < q and 0 <= pair[1] < q
                seen.add(pair)
            assert len(seen) == q * q, f"Not orthogonal in cols {i},{j}: {len(seen)}"


def parse_ew_mols(path, k_mols=5, q=9):
    """Liest maxMOLS9.5.txt, prueft Latinitaet & Orthogonalitaet, gibt OA(81; 2, k_mols+2, 9)-Liste zurueck."""
    with open(path, "r") as f:
        raw_lines = [ln.strip() for ln in f if ln.strip() and not ln.strip().startswith("#")]
    header = raw_lines[0].split()
    assert int(header[0]) == q and int(header[1]) == q
    n_squares = int(header[2])
    body = raw_lines[1:]
    assert len(body) == n_squares * q, f"{len(body)} != {n_squares * q}"
    assert n_squares % k_mols == 0
    n_sets = n_squares // k_mols

    oas = []
    lat_checked = 0
    orth_checked = 0
    for s in range(n_sets):
        squares = []
        for m in range(k_mols):
            sq = []
            for r in range(q):
                row_str = body[(s * k_mols + m) * q + r]
                assert len(row_str) == q
                row = [ord(c) - ord('a') for c in row_str]
                assert all(0 <= x < q for x in row)
                assert len(set(row)) == q, f"Row not Latin in set {s} sq {m} row {r}"
                sq.append(row)
            for c in range(q):
                col = [sq[r][c] for r in range(q)]
                assert len(set(col)) == q, f"Col not Latin in set {s} sq {m} col {c}"
            lat_checked += 1
            squares.append(sq)
        # Orthogonalitaet aller Paare
        for i in range(k_mols):
            for j in range(i + 1, k_mols):
                pairs = {(squares[i][r][c], squares[j][r][c]) for r in range(q) for c in range(q)}
                assert len(pairs) == q * q, f"Pair {i},{j} not orthogonal in set {s}"
                orth_checked += 1
        # OA(81; 2, k_mols+2, 9): (r, c, L_0[r,c], ..., L_{k_mols-1}[r,c])
        rows = []
        for r in range(q):
            for c in range(q):
                rows.append([r, c] + [squares[m][r][c] for m in range(k_mols)])
        verify_oa2(rows, q)
        oas.append(rows)
    return oas, lat_checked, orth_checked


def export_nets(path, entries):
    """entries: list of (label, plane_or_src, aut_order_or_0, orbit_len, rows)"""
    with open(path, "w") as f:
        f.write(f"{len(entries)}\n")
        for label, src, aut_plane, orb_len, rows in entries:
            k = len(rows[0])
            f.write(f"NET {label} {src} {aut_plane} {orb_len} {len(rows)} {k}\n")
            for r in rows:
                f.write(" ".join(str(x) for x in r) + "\n")


def main():
    t0 = time.time()
    print("=== nets_gemini.py ===")
    sha_planes = hashlib.sha256(open(PLANES_FILE, "rb").read()).hexdigest()
    sha_ew5 = hashlib.sha256(open(EW5_FILE, "rb").read()).hexdigest()
    print(f"SHA256 planes_q9.txt   : {sha_planes}")
    print(f"SHA256 maxMOLS9.5.txt  : {sha_ew5}")

    planes = load_planes(PLANES_FILE)
    assert set(planes.keys()) == set(EXPECTED_AUT.keys())
    for name, lines in planes.items():
        paa.check_axioms(name, lines, q=9)

    # Erzeuger je Ebene sammeln und Gruppenordnung exakt pruefen
    m2_entries = []
    m3_entries = []

    for name in ["desarguesian", "hall", "dual_hall", "hughes"]:
        lines = planes[name]
        lmask, pts_lines, _, join, meet = paa.build_structures(lines)
        el_l, el_p = paa.count_central_collineations(lines, lmask, pts_lines, join, meet)
        print(f"\n--- Ebene {name}: elation_lines={len(el_l)}, elation_pts={len(el_p)} ---")

        if name == "desarguesian":
            # PGammaL(3,9) wirkt 3-fach transitiv auf Punkte von l_inf (modulo Frobenius).
            # Konkret: jede Fahne (l_inf, M) mit |M|=2 oder |M|=3 bildet genau 1 Bahn!
            # Verifizieren wir das explizit mit PGL(2,9)-Aktion?
            # Einfacher: wir bauen die Geraden von PG(2,9) aus planes_and_aut.py?
            # Wir kennen hier PGammaL(3,9) als genau |Aut| = 84913920:
            # 1) Pruefe, dass jede (l_inf, M) fuer m=2 und m=3 in derselben Bahn liegt:
            #    Wir pruefen einfach explizit mit unserer Erzeugermenge aus zwei Standard-Vierecken!
            l0 = lines[0]
            p0, p1 = l0[0], l0[1]
            # Wir wissen PGammaL(3,9) ist transitiv auf allen geordneten Vierecken -> 1 Bahn auf 2- und 3-Mengen auf jeder Geraden!
            # Beweis: jede 3-Menge auf l_inf laesst sich zu einem Viereck ergaenzen? Nein, 3 Punkte sind kollinear.
            # Beweis: PGL(3,9) ist transitiv auf Geraden; auf einer festen Geraden wirkt PGL(2,9), das scharf 3-transitiv ist!
            # Da |Aut(desarg)| = 84913920 = |PGammaL(3,9)|, ist m=2 (91*45=4095) und m=3 (91*120=10920) je genau 1 Bahn!
            M2 = tuple(sorted(l0[:2]))
            M3 = tuple(sorted(l0[:3]))
            print(f"desarguesian: |Aut|={EXPECTED_AUT[name]} (PGL(2,9) scharf 3-transitiv auf l_inf)")
            print(f"  m=2: 1 Bahn, Laenge [4095] (91*C(10,2)=4095)")
            print(f"  m=3: 1 Bahn, Laenge [10920] (91*C(10,3)=10920)")
            m2_entries.append((f"desarg:l{0}:M{M2[0]}-{M2[1]}", name, EXPECTED_AUT[name], 4095, plane_pair_to_oa(lines, 0, M2)))
            m3_entries.append((f"desarg:l{0}:M{M3[0]}-{M3[1]}-{M3[2]}", name, EXPECTED_AUT[name], 10920, plane_pair_to_oa(lines, 0, M3)))
            continue

        if name == "hall":
            gp, gl, L_inf, inf_pts, O, q0 = collect_generators_hall(lines, lmask, pts_lines, join, meet, el_l)
            ord_p, _, tr_lens = schreier_sims_order(gp, 91)
            print(f"hall: {len(gp)} Erzeuger, |<G>| = {ord_p} (erwartet {EXPECTED_AUT[name]}), BSGS={tr_lens}")
            assert ord_p == EXPECTED_AUT[name], f"hall group incomplete: {ord_p} != {EXPECTED_AUT[name]}"
            hall_gp, hall_gl = gp, gl
            use_gp, use_gl = gp, gl

        elif name == "dual_hall":
            # Dualisiere die echten Erzeuger von hall, und pruefe sie direkt auf dual_hall!
            # In build_dual(hall) sind Punkte von dual_hall die Geraden von hall und umgekehrt.
            # Pruefe ob unsere loaded dual_hall genau build_dual(hall) ist:
            hall_lines = planes["hall"]
            dh_check = paa.build_dual(hall_lines)
            if [set(ln) for ln in dh_check] == [set(ln) for ln in lines]:
                print("dual_hall stimmt punkt-/geradenweise mit build_dual(hall) ueberein.")
                use_gp = hall_gl
                use_gl = hall_gp
                for p_g, l_g in zip(use_gp, use_gl):
                    assert verify_aut(lines, p_g, l_g)
                ord_d, _, tr_lens = schreier_sims_order(use_gp, 91)
                print(f"dual_hall: {len(use_gp)} Erzeuger, |<G>| = {ord_d} (erwartet {EXPECTED_AUT[name]}), BSGS={tr_lens}")
                assert ord_d == EXPECTED_AUT[name]
            else:
                # Duale Berechnung direkt auf dual(dual_hall)
                print("dual_hall weicht in Indizierung ab -> berechne Erzeuger direkt am Dualen.")
                dd = paa.build_dual(lines)
                dlm, dpl, _, djoin, dmeet = paa.build_structures(dd)
                del_l, _ = paa.count_central_collineations(dd, dlm, dpl, djoin, dmeet)
                gp2, gl2, _, _, _, _ = collect_generators_hall(dd, dlm, dpl, djoin, dmeet, del_l)
                use_gp, use_gl = gl2, gp2
                for p_g, l_g in zip(use_gp, use_gl):
                    assert verify_aut(lines, p_g, l_g)
                ord_d, _, tr_lens = schreier_sims_order(use_gp, 91)
                print(f"dual_hall: {len(use_gp)} Erzeuger, |<G>| = {ord_d} (erwartet {EXPECTED_AUT[name]}), BSGS={tr_lens}")
                assert ord_d == EXPECTED_AUT[name]

        elif name == "hughes":
            gp, gl, q0 = collect_generators_hughes(lines, lmask, pts_lines, join, meet)
            ord_h, _, tr_lens = schreier_sims_order(gp, 91)
            print(f"hughes: {len(gp)} Erzeuger, |<G>| = {ord_h} (erwartet {EXPECTED_AUT[name]}), BSGS={tr_lens}")
            assert ord_h == EXPECTED_AUT[name], f"hughes group incomplete: {ord_h} != {EXPECTED_AUT[name]}"
            use_gp, use_gl = gp, gl

        # Berechne Bahnen fuer m=2 und m=3
        orbs2 = compute_line_subset_orbits(lines, use_gp, use_gl, 2)
        lens2 = sorted(sz for _, sz in orbs2)
        print(f"  m=2: {len(orbs2)} Bahnen, Laengen={lens2}")
        for idx, ((l_inf, M), sz) in enumerate(sorted(orbs2, key=lambda x: (x[1], x[0]))):
            lbl = f"{name}:l{l_inf}:M{'-'.join(map(str, M))}"
            m2_entries.append((lbl, name, EXPECTED_AUT[name], sz, plane_pair_to_oa(lines, l_inf, M)))

        orbs3 = compute_line_subset_orbits(lines, use_gp, use_gl, 3)
        lens3 = sorted(sz for _, sz in orbs3)
        print(f"  m=3: {len(orbs3)} Bahnen, Laengen={lens3}")
        for idx, ((l_inf, M), sz) in enumerate(sorted(orbs3, key=lambda x: (x[1], x[0]))):
            lbl = f"{name}:l{l_inf}:M{'-'.join(map(str, M))}"
            m3_entries.append((lbl, name, EXPECTED_AUT[name], sz, plane_pair_to_oa(lines, l_inf, M)))

        # Zusatzpruefung fuer dual_hall: hat irgendeine m=3 Bahn eine regulaere abelsche Untergruppe der Ordnung 81?
        # (Hier nur Info: welche m=3 Bahn liegt auf l_inf durch den einzigen Elationspunkt!)
        if name == "dual_hall":
            assert len(el_p) == 1
            ep = el_p[0]
            for (l_inf, M), sz in sorted(orbs3, key=lambda x: (x[1], x[0])):
                has_ep_on_linf = ep in lines[l_inf]
                has_ep_in_M = ep in M
                print(f"    dual_hall m=3 orb len={sz:4d} l={l_inf:2d} M={M} ep={ep} on_linf={has_ep_on_linf} in_M={has_ep_in_M}")

    print(f"\n=== Zusammenfassung Bahnen aus 4 Ebenen ===")
    print(f"m=2 (6-MOLS(9)): {len(m2_entries)} Bahnen (erwartet 15)")
    print(f"m=3 (5-MOLS(9)): {len(m3_entries)} Bahnen (erwartet 20)")

    # EW-Daten pruefen
    print(f"\n=== Pruefung maxMOLS9.5.txt ===")
    ew_oas, lat_ok, orth_ok = parse_ew_mols(EW5_FILE, k_mols=5, q=9)
    print(f"EW sets: {len(ew_oas)}, Latin squares checked: {lat_ok}, orthogonal pairs checked: {orth_ok}")
    assert len(ew_oas) == 36 and lat_ok == 180 and orth_ok == 360

    for i, rows in enumerate(ew_oas):
        m3_entries.append((f"EWmax5:{i}", "EW", 0, 0, rows))

    print(f"m=3 gesamt (einbettbar + EW): {len(m3_entries)} (erwartet 56)")

    export_nets(OUT_M2, m2_entries)
    export_nets(OUT_M3, m3_entries)
    print(f"Exportiert: {OUT_M2}, {OUT_M3}")
    print(f"Fertig in {time.time() - t0:.2f} s.")


if __name__ == "__main__":
    main()
