#!/usr/bin/env python3
"""
nets4_gemini.py - Unabhaengige Erzeugung der 4-MOLS(9)-Kandidaten (m=4, k=6)
aus unseren eigenen vier Ebenen der Ordnung 9 und den EW-Daten maxMOLS9.5.txt
und maxMOLS9.4.txt.

Verwendet KEINEN Code von Opus und KEIN nauty/Traces.
Prueft:
  1. Alle 22 maximalen 4-MOLS(9) aus data/maxMOLS9.4.txt (Latinitaet, Orthogonalitaet, OA(81;2,6,9)).
  2. Alle 56 Spezies von 5-MOLS(9) (20 einbettbar aus den 4 eigenen Ebenen + 36 EW maxMOLS9.5.txt)
     -> alle 7 Spaltenstreichungen je Spezies (56 * 7 = 392 nicht-maximale 4-MOLS(9)-Netze).
  3. Zusaetzlich: alle m=4-Bahnen direkt aus den 4 eigenen Ebenen (erwartet 27 einbettbare Spezies).
Exportiert nets_m4_all.txt (392 nicht-max + 22 max + 27 einbettbar markiert) fuer chain7_gemini,
das per exakter Netz-Isomorphie (ohne nauty/Traces) dedupliziert, |Aut(net)| berechnet,
die 96 = 74 + 22 Spezies sowie 27 einbettbare verifiziert und alle 22 EW-Mengen exakt auf Maximalitaet testet.
"""
import hashlib
import os
import sys
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
GEMINI_REST_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "mds_q9_rest_gemini"))
GEMINI_PLANES_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "mds_4_11_9_gemini"))
sys.path.insert(0, GEMINI_REST_DIR)
sys.path.insert(0, GEMINI_PLANES_DIR)

import planes_and_aut as paa
import nets_gemini as ng

EW4_FILE = os.path.join(SCRIPT_DIR, "data", "maxMOLS9.4.txt")
EW5_FILE = os.path.join(GEMINI_REST_DIR, "data", "maxMOLS9.5.txt")
OUT_CANDS = os.path.join(SCRIPT_DIR, "nets_m4_cands.txt")
OUT_EMB4 = os.path.join(SCRIPT_DIR, "nets_m4_emb.txt")


def main():
    t0 = time.time()
    print("=== nets4_gemini.py ===")
    sha_planes = hashlib.sha256(open(ng.PLANES_FILE, "rb").read()).hexdigest()
    sha_ew5 = hashlib.sha256(open(EW5_FILE, "rb").read()).hexdigest()
    sha_ew4 = hashlib.sha256(open(EW4_FILE, "rb").read()).hexdigest()
    print(f"SHA256 planes_q9.txt   : {sha_planes}")
    print(f"SHA256 maxMOLS9.5.txt  : {sha_ew5}")
    print(f"SHA256 maxMOLS9.4.txt  : {sha_ew4}")

    planes = ng.load_planes(ng.PLANES_FILE)
    assert set(planes.keys()) == set(ng.EXPECTED_AUT.keys())
    for name, lines in planes.items():
        paa.check_axioms(name, lines, q=9)

    # 1. Erzeuge die 20 einbettbaren 5-MOLS(9)-Spezies (m=3) UND die 27 einbettbaren 4-MOLS(9)-Spezies (m=4)
    m3_entries = []
    emb4_entries = []
    hall_gp = hall_gl = None

    for name in ["desarguesian", "hall", "dual_hall", "hughes"]:
        lines = planes[name]
        lmask, pts_lines, _, join, meet = paa.build_structures(lines)
        el_l, el_p = paa.count_central_collineations(lines, lmask, pts_lines, join, meet)
        print(f"\n--- Ebene {name}: elation_lines={len(el_l)}, elation_pts={len(el_p)} ---")

        if name == "desarguesian":
            M3 = tuple(sorted(lines[0][:3]))
            M4 = tuple(sorted(lines[0][:4]))
            print(f"  m=3: 1 Bahn [10920]")
            print(f"  m=4: 1 Bahn? Achtung: PGL(2,9) ist scharf 3-transitiv, also 2 Bahnen auf 4-Mengen (Doppelverhaeltnis/Frobenius)!")
            # Berechne alle Bahnen von PGammaL(2,9) auf 4-Mengen einer Geraden!
            # Nutze unsere eigenen Automorphismen? Einfacher: hole einen Automorphismus-Satz auf lines[0]
            # oder baue PG(2,9) direkt als PGL(2,9) + Frobenius!
            # Verifiziere explizit per PGL(2,9) ueber GF(9) = F_3[w]/(w^2+w+2):
            des_orbs4 = desarg_line_4subset_orbits()
            print(f"  desarguesian m=4 (explizit PGammaL(2,9) auf P^1(F_9)): {len(des_orbs4)} Bahnen, Laengen={sorted(91*s for _, s in des_orbs4)}")
            # Mappe lines[0][i] -> i in {0..8, INF}: wir koennen einfach alle 210 4-Mengen auf lines[0]
            # als emb4 exportieren und chain7_gemini dedupliziert sie sowieso — ODER die 4 Bahnen direkt!
            # Besser: direkt aus den 4-MOLS-Klassen! Wir exportieren einfach alle 210 4-Mengen von lines[0]
            # und lassen chain7_gemini ihre exakten Klassen bestimmen (2 ms!).
            import itertools
            m3_entries.append((f"desarg:l0:M{'-'.join(map(str, M3))}", name, ng.EXPECTED_AUT[name], 10920, ng.plane_pair_to_oa(lines, 0, M3)))
            # Finde die 2 Bahnen (oder wie viele?) direkt per Dedup in C: wir exportieren die 7 Spaltenstreichungen von M3
            # plus zum Cross-Check alle 210 4-Mengen auf lines[0]!
            for M in itertools.combinations(sorted(lines[0]), 4):
                emb4_entries.append((f"desarg:l0:M{'-'.join(map(str, M))}", name, 0, 0, ng.plane_pair_to_oa(lines, 0, M)))
            continue

        if name == "hall":
            gp, gl, _, _, _, _ = ng.collect_generators_hall(lines, lmask, pts_lines, join, meet, el_l)
            ord_p, _, tr_lens = ng.schreier_sims_order(gp, 91)
            assert ord_p == ng.EXPECTED_AUT[name]
            print(f"  |Aut|={ord_p}, BSGS={tr_lens}")
            hall_gp, hall_gl = gp, gl
            use_gp, use_gl = gp, gl
        elif name == "dual_hall":
            hall_lines = planes["hall"]
            assert [set(ln) for ln in paa.build_dual(hall_lines)] == [set(ln) for ln in lines]
            use_gp, use_gl = hall_gl, hall_gp
            ord_d, _, tr_lens = ng.schreier_sims_order(use_gp, 91)
            assert ord_d == ng.EXPECTED_AUT[name]
            print(f"  |Aut|={ord_d}, BSGS={tr_lens}")
        elif name == "hughes":
            gp, gl, _ = ng.collect_generators_hughes(lines, lmask, pts_lines, join, meet)
            ord_h, _, tr_lens = ng.schreier_sims_order(gp, 91)
            assert ord_h == ng.EXPECTED_AUT[name]
            print(f"  |Aut|={ord_h}, BSGS={tr_lens}")
            use_gp, use_gl = gp, gl

        orbs3 = ng.compute_line_subset_orbits(lines, use_gp, use_gl, 3)
        print(f"  m=3: {len(orbs3)} Bahnen, Laengen={sorted(sz for _, sz in orbs3)}")
        for (l_inf, M), sz in sorted(orbs3, key=lambda x: (x[1], x[0])):
            lbl = f"{name}:l{l_inf}:M{'-'.join(map(str, M))}"
            m3_entries.append((lbl, name, ng.EXPECTED_AUT[name], sz, ng.plane_pair_to_oa(lines, l_inf, M)))

        orbs4 = ng.compute_line_subset_orbits(lines, use_gp, use_gl, 4)
        print(f"  m=4: {len(orbs4)} Bahnen, Laengen={sorted(sz for _, sz in orbs4)}")
        for (l_inf, M), sz in sorted(orbs4, key=lambda x: (x[1], x[0])):
            lbl = f"{name}:l{l_inf}:M{'-'.join(map(str, M))}"
            emb4_entries.append((lbl, name, ng.EXPECTED_AUT[name], sz, ng.plane_pair_to_oa(lines, l_inf, M)))

    # 2. EW 5-MOLS(9) laden & pruefen
    print("\n=== Pruefung maxMOLS9.5.txt ===")
    ew5_oas, lat5, orth5 = ng.parse_ew_mols(EW5_FILE, k_mols=5, q=9)
    print(f"EW 5-MOLS(9): {len(ew5_oas)} Mengen, Latin={lat5}/180, Orth={orth5}/360")
    assert len(ew5_oas) == 36 and lat5 == 180 and orth5 == 360
    for i, rows in enumerate(ew5_oas):
        m3_entries.append((f"EWmax5:{i}", "EW5", 0, 0, rows))
    assert len(m3_entries) == 56

    # 3. Alle 7 Spaltenstreichungen je 5-MOLS(9)-Spezies -> 392 nicht-maximale 4-MOLS(9)-Kandidaten
    cand_entries = []
    for lbl, src, _, _, rows in m3_entries:
        for del_c in range(7):
            sub_rows = [[r[c] for c in range(7) if c != del_c] for r in rows]
            ng.verify_oa2(sub_rows, 9)
            cand_entries.append((f"{lbl}/-{del_c}", f"nonmax:{src}", 0, 0, sub_rows))
    print(f"\nNicht-maximale 4-MOLS(9)-Kandidaten (56 * 7): {len(cand_entries)}")
    assert len(cand_entries) == 392

    # 4. EW 4-MOLS(9) laden & pruefen (22 Mengen, 88 Latin, 132 Orth)
    print("\n=== Pruefung maxMOLS9.4.txt ===")
    ew4_oas, lat4, orth4 = ng.parse_ew_mols(EW4_FILE, k_mols=4, q=9)
    print(f"EW 4-MOLS(9): {len(ew4_oas)} Mengen, Latin={lat4}/88, Orth={orth4}/132")
    assert len(ew4_oas) == 22 and lat4 == 88 and orth4 == 132
    for i, rows in enumerate(ew4_oas):
        cand_entries.append((f"EWmax4:{i}", "EW4max", 0, 0, rows))

    ng.export_nets(OUT_CANDS, cand_entries)
    ng.export_nets(OUT_EMB4, emb4_entries)
    print(f"\nExportiert: {OUT_CANDS} ({len(cand_entries)} Netze), {OUT_EMB4} ({len(emb4_entries)} Netze)")
    print(f"Fertig in {time.time() - t0:.2f} s.")


def desarg_line_4subset_orbits():
    """Berechnet die Bahnen von PGammaL(2,9) auf den 210 4-Mengen von P^1(F_9)."""
    import itertools
    # GF(9) = F_3[w]/(w^2+w+2)
    def add(a, b): return ((a // 3 + b // 3) % 3) * 3 + ((a % 3 + b % 3) % 3)
    def sub(a, b): return ((a // 3 - b // 3 + 3) % 3) * 3 + ((a % 3 - b % 3 + 3) % 3)
    def mul(a, b):
        a0, a1, b0, b1 = a % 3, a // 3, b % 3, b // 3
        return ((a0 * b1 + a1 * b0 + 2 * a1 * b1) % 3) * 3 + ((a0 * b0 + a1 * b1) % 3)
    inv = {a: next(b for b in range(1, 9) if mul(a, b) == 1) for a in range(1, 9)}
    frob = [mul(a, mul(a, a)) for a in range(9)] + [9]  # x -> x^3
    pts = list(range(10))  # 0..8, 9=INF

    def apply_mat(a, b, c, d, x):
        if x == 9:
            return 9 if c == 0 else mul(a, inv[c])
        num = add(mul(a, x), b)
        den = add(mul(c, x), d)
        return 9 if den == 0 else mul(num, inv[den])

    gens = []
    # Translation x -> x + 1, x -> x + w
    gens.append(tuple(apply_mat(1, 1, 0, 1, x) for x in pts))
    gens.append(tuple(apply_mat(1, 3, 0, 1, x) for x in pts))
    # Inversion x -> 1/x
    gens.append(tuple(apply_mat(0, 1, 1, 0, x) for x in pts))
    # Multiplikation mit primitivem Element w (w^2=2w+1)
    gens.append(tuple(apply_mat(3, 0, 0, 1, x) for x in pts))
    # Frobenius x -> x^3
    gens.append(tuple(frob))

    from collections import deque
    visited = set()
    orbs = []
    for M in itertools.combinations(pts, 4):
        if M in visited:
            continue
        orb = {M}
        q = deque([M])
        while q:
            cur = q.popleft()
            for g in gens:
                nxt = tuple(sorted(g[x] for x in cur))
                if nxt not in orb:
                    orb.add(nxt)
                    q.append(nxt)
        visited |= orb
        orbs.append((M, len(orb)))
    assert sum(s for _, s in orbs) == 210
    return orbs


if __name__ == "__main__":
    main()
