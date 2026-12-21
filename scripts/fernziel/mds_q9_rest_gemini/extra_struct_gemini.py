#!/usr/bin/env python3
r"""
Struktur-Analyse fuer Teil 2:
  1. Charakterisierung von dual_hall:l81:M0-1-2 vs M0-1-3 (AG(2,3)-Struktur auf den
     9 Punkten von l_inf \ {ep}, d.h. 3 Punkte einer Baer-Untergeraden minus ep!).
  2. Ist EWmax5:6 ein Translationsnetz (regulaere Untergruppe der Ordnung 81)?
  3. Vergleich der Verkuerzungs-/Bahnstruktur von t3c2, t4c2, t5c2.
  4. Pruefung, dass 3^6 = 729 nicht |Aut(t3c2)| = 20736 teilt -> Nicht-Additivitaet von t3c2, t4c2, t5c2!
"""
import os
import sys
from collections import Counter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
GEMINI_PLANES_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "mds_4_11_9_gemini"))
sys.path.insert(0, GEMINI_PLANES_DIR)
import planes_and_aut as paa
import nets_gemini as ng


def main():
    print("=== extra_struct_gemini.py ===")
    planes = ng.load_planes(ng.PLANES_FILE)
    hall = planes["hall"]
    dh = planes["dual_hall"]
    assert [set(ln) for ln in paa.build_dual(hall)] == [set(ln) for ln in dh]

    # Pruefe die Bahn von (l=81, M={0,1,2}) unter Stab_Aut(dh)(l=81):
    # Welche 12 Tripel auf l=81 \ {90} liegen in der Bahn?
    lmask, pts_lines, _, join, meet = paa.build_structures(hall)
    el_l, el_p = paa.count_central_collineations(hall, lmask, pts_lines, join, meet)
    assert el_l == [90]
    gp_h, gl_h, L_inf, inf_pts, O, q0 = ng.collect_generators_hall(hall, lmask, pts_lines, join, meet, el_l)
    # Dualisiere: Punkte von dh = Geraden von hall; Geraden von dh = Punkte von hall.
    # Also l=81 in dh entspricht Punkt P = 81 in hall (auf L_inf = 90!).
    # Die 9 Punkte von dh auf l=81 ausser 90 sind die 9 affinen Geraden durch P=81 in hall!
    assert 81 in hall[90]
    # Berechne alle 12 Tripel auf l=81 \ {90} in der Bahn von {0, 1, 2}
    # mithilfe der Erzeuger von Aut(dh) = (gl_h, gp_h)
    from collections import deque
    dh_l = 81
    dh_pts9 = sorted(p for p in dh[dh_l] if p != 90)
    assert len(dh_pts9) == 9
    print(f"dh Linie 81: {dh[dh_l]} (Elationspunkt ep=90), 9 restliche Punkte: {dh_pts9}")

    # BFS ueber Bahn von (81, (0,1,2)) -> filtere auf l == 81
    start = (81, (0, 1, 2))
    orb = {start}
    q = deque([start])
    while q:
        cl, cM = q.popleft()
        for gp, gl in zip(gl_h, gp_h):
            nl = gl[cl]
            nM = tuple(sorted(gp[x] for x in cM))
            if (nl, nM) not in orb:
                orb.add((nl, nM))
                q.append((nl, nM))
    triples_81 = sorted(M for l, M in orb if l == 81)
    print(f"Gesamtbahn von (81, (0,1,2)): {len(orb)}, davon auf Linie 81: {len(triples_81)}")
    for tr in triples_81:
        print(f"  {tr}")

    # Pruefe AG(2,3)-Axiome auf den 9 Punkten dh_pts9 und den 12 Tripeln triples_81!
    # 1. Je 2 verschiedene Punkte bestimmen GENAU 1 Tripel!
    pair_cnt = Counter()
    for tr in triples_81:
        a, b, c = tr
        pair_cnt[(a, b)] += 1
        pair_cnt[(a, c)] += 1
        pair_cnt[(b, c)] += 1
    is_sts9 = (len(pair_cnt) == 36 and set(pair_cnt.values()) == {1})
    # 2. Parallele Zerlegung in 4 Parallelklassen je 3 Tripel!
    # (Jedes STS(9) ist eindeutig isomorph zu AG(2,3)!)
    print(f"Ist (dh_pts9, triples_81) ein STS(9) = AG(2,3)? {is_sts9}")
    if is_sts9:
        # Zeige die 4 Parallelklassen
        used_t = set()
        pclasses = []
        for tr in triples_81:
            if tr in used_t:
                continue
            cls = [tr]
            pts_u = set(tr)
            for tr2 in triples_81:
                if tr2 not in used_t and not (set(tr2) & pts_u):
                    cls.append(tr2)
                    pts_u |= set(tr2)
            if len(cls) == 3:
                pclasses.append(cls)
                used_t |= set(cls)
        print(f"Parallelklassen in AG(2,3): {len(pclasses)}")
        for i, pc in enumerate(pclasses):
            print(f"  Klasse {i}: {pc}")

    # Pruefe direkt die geometrische Bedeutung in Hall:
    # Die 9 affinen Geraden durch P=81 in hall liegen alle in einer Parallelklasse von Hall.
    # Schneide jede der 3 Geraden aus {0, 1, 2} mit einer festen Transversale? Nein, wir schauen
    # uns die 3 Punkte von M=(0,1,2) in unserer Hall-Konstruktion (planes_and_aut.py) an!
    # In hall sind Punkte 0..9 die Ferngerade? Nein, 90 ist L_inf.
    # Was sind die 3 Geraden hall[0], hall[1], hall[2] in der Hall-Ebene (aus F_9-Koordinaten)?
    print("\nIn Hall-Ebene (dual von dual_hall):")
    for idx in [0, 1, 2, 3]:
        print(f"  hall[{idx}] = {hall[idx]}")

    # Pruefe: liegen hall[0], hall[1], hall[2] in derselben Baer-Unterebene von Hall?
    # In AG(2,3) entspricht jedes Tripel einer 3-er-Gerade = 1D F_3-affiner Unterraum in F_9!
    # Pruefe fuer eine feste Gerade durch einen Punkt von hall[0] (z.B. O=0), welche
    # Baer-Unterebenen (Order 3, 13 Punkte) durch 81 und 90 gehen und genau hall[0], hall[1], hall[2] treffen!
    # (Rechnerische Beschreibung: die 9 Punkte von l_81\{90} entsprechen y = x*m + b fuer festes m, b in F_9,
    #  und AG(2,3) ist die kanonische F_3-affine Ebene auf dem additiven Parameter b in F_9!)
    # Pruefe: sind die 3 Translationen, die hall[0] -> hall[1] -> hall[2] -> hall[0] schicken,
    # eine zyklische Untergruppe der Ordnung 3 der Translationsgruppe von Hall?!
    trans_group = []
    aff_pts = [p for p in range(91) if p != 90 and p not in hall[90]]
    O_h = aff_pts[0]
    for A in aff_pts:
        if A == O_h:
            trans_group.append(tuple(range(91)))
            continue
        pm = [-1]*91; lm = [-1]*91; pu = [False]*91; lu = [False]*91
        pm[O_h] = A; pu[A] = True
        lm[90] = 90; lu[90] = True
        for p in hall[90]:
            pm[p] = p; pu[p] = True
        OA = join[O_h][A]
        lm[OA] = OA; lu[OA] = True
        found = []
        paa.count_maps_from_partial(91, hall, lmask, join, meet, pm, lm, pu, lu, out_gens=found)
        for f in found:
            if all(f[p] == p for p in hall[90]) and all(f[p] != p for p in aff_pts):
                trans_group.append(f)
                break
    assert len(trans_group) == 81
    assert all(tuple(a[b[i]] for i in range(91)) in set(trans_group) for a in trans_group for b in trans_group)
    # Finde die 9 Nebenklassen (Translationswirkung auf den 9 affinen Geraden durch 81!)
    lines_81 = dh_pts9
    l_to_g = {li: set(hall[li]) for li in lines_81}
    # Bild von hall[0] unter allen 81 Translationen
    images = {}
    for g in trans_group:
        img = frozenset(g[p] for p in hall[0])
        for li in lines_81:
            if img == l_to_g[li]:
                images.setdefault(li, []).append(g)
                break
    # Pruefe, ob die 3 Translationen (bzw. 27), die hall[0] auf {0,1,2} abbilden, eine UNTERGRUPPE bilden!
    sub = []
    for li in (0, 1, 2):
        sub.extend(images[li])
    sub_set = set(sub)
    is_subgroup = (len(sub) == 27)
    if is_subgroup:
        for a in sub[:27]:
            for b in sub[:27]:
                ab = tuple(a[b[i]] for i in range(91))
                if ab not in sub_set:
                    is_subgroup = False
                    break
            if not is_subgroup:
                break
    print(f"Bilden die Translationen hall[0] -> {{hall[0], hall[1], hall[2]}} eine Untergruppe (Ord. 27)? {is_subgroup}")

    # Und Gegenprobe fuer M = (0, 1, 3):
    sub2 = []
    for li in (0, 1, 3):
        sub2.extend(images[li])
    sub2_set = set(sub2)
    is_sg2 = (len(sub2) == 27)
    if is_sg2:
        for a in sub2:
            for b in sub2:
                ab = tuple(a[b[i]] for i in range(91))
                if ab not in sub2_set:
                    is_sg2 = False
                    break
            if not is_sg2:
                break
    print(f"Gegenprobe M=(0,1,3): Untergruppe (Ord. 27)? {is_sg2}")

    # Zusatz: Nicht-Additivitaets-Beweis ueber 3-Teilung der Automorphismenordnungen
    print("\n--- Nicht-Additivitaet ueber |Aut| (GF(3)-additiv => 9^s | |Aut|) ---")
    for name, aut_ord, s in [
        ("t3c2 (8,9^3,6)_9", 20736, 3),
        ("t3c3 (8,9^3,6)_9", 15552, 3),
        ("t3c4 (8,9^3,6)_9", 279936, 3),
        ("t4c2 (9,9^4,6)_9", 839808, 4),
        ("t5c2 (10,9^5,6)_9", 75582720, 5),
    ]:
        q_s = 9 ** s
        div = (aut_ord % q_s == 0)
        # Faktorisierung nach 2, 3, 5
        rem = aut_ord
        e2 = e3 = e5 = 0
        while rem % 2 == 0: rem //= 2; e2 += 1
        while rem % 3 == 0: rem //= 3; e3 += 1
        while rem % 5 == 0: rem //= 5; e5 += 1
        print(f"  {name:20s}: |Aut|={aut_ord:8d} = 2^{e2} * 3^{e3} * 5^{e5} (rest={rem}), 9^{s}=3^{2*s} teilt |Aut|? {div}")


if __name__ == "__main__":
    main()
