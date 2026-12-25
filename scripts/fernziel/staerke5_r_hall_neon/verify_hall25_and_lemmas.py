#!/usr/bin/env python3
"""verify_hall25_and_lemmas.py -- Pruefung der allgemeinen Derivations-Lemmas (q=3,5,7)
und direkte Konstruktion/Analyse von Hall(25) (kleinster Testfall nach Hall(9)).

Nur Python-Standardbibliothek; nutzt GF, axiome, desargues_verletzungen aus
scripts/fernziel/helium_ordnung9/ebenen9.py read-only.
"""
import collections
import itertools
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HELIUM_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, '..', 'helium_ordnung9'))
sys.path.insert(0, HELIUM_DIR)

from ebenen9 import GF, axiome, desargues_verletzungen


def check_derivation_lemmas(q):
    """Prueft Lemmas A, B, C, Frobenius-Hyperbeln und Ueberschuss e_V(C) fuer Hall(q^2)."""
    Q = q * q
    F = GF(Q)
    fr = [F.pw(x, q) for x in range(Q)]
    Fq = sorted(x for x in range(Q) if fr[x] == x)
    Fq_set = set(Fq)
    assert len(Fq) == q

    cosets = []
    seen = set()
    for a in range(1, Q):
        if a not in seen:
            cosets.append(a)
            for lam in Fq:
                if lam != 0:
                    seen.add(F.mul[a][lam])
    assert len(cosets) == q + 1

    theta = next(x for x in range(Q) if x not in Fq_set)
    decomp = {F.add[z0][F.mul[z1][theta]]: (z0, z1) for z0 in Fq for z1 in Fq}
    nsq = next(x for x in range(1, Q) if x not in F.sq)
    V = theta
    Vq = fr[V]

    def max_baer_hit_and_survives_del1(pts):
        """Prueft, ob pts (oder pts \\ {E} fuer irgendein E in pts) ein Bogen gegen alle Baer-Ebenen ist."""
        max_hit = 0
        triples_sets = []
        for a in cosets:
            ainv = F.inv[a]
            fib = collections.defaultdict(list)
            for idx_p, (x, y) in enumerate(pts):
                fib[(decomp[F.mul[x][ainv]][1], decomp[F.mul[y][ainv]][1])].append(idx_p)
            for grp in fib.values():
                if len(grp) > max_hit:
                    max_hit = len(grp)
                if len(grp) >= 3:
                    triples_sets.append(frozenset(grp))
        if not triples_sets:
            return max_hit, True, True
        # Kann Loeschen eines einzelnen Punktes E alle >=3-Sekanten auf <=2 druecken?
        # Das gelingt genau dann, wenn es einen Punkt E gibt, der in JEDER >=3-Sekante liegt
        # UND jede >=3-Sekante Groesse genau 3 hat!
        if any(len(g) >= 4 for g in triples_sets):
            can_del1 = False
        else:
            common = set.intersection(*(set(g) for g in triples_sets))
            can_del1 = len(common) > 0
        return max_hit, False, can_del1

    def min_eV(pts):
        best = 10**9
        for a in cosets:
            ainv = F.inv[a]
            fib = collections.Counter((decomp[F.mul[x][ainv]][1], decomp[F.mul[y][ainv]][1]) for x, y in pts)
            eV = sum(v - 1 for v in fib.values() if v >= 2)
            if eV < best:
                best = eV
        return best

    # 1. Lemma A: Sekantenkegelschnitte C cap l_inf = {V, u} subset l_inf \ D
    non_Fq = [x for x in range(Q) if x not in Fq_set and x != V]
    c3_surv = 0
    c3_del1_surv = 0
    for u in non_Fq:
        invVu = F.inv[F.sub[V][u]]
        for c in (1, nsq):
            pts = []
            for w in range(1, Q):
                x = F.mul[F.sub[F.mul[c][F.inv[w]]][w]][invVu]
                y = F.add[F.mul[V][x]][w]
                pts.append((x, y))
            mh, surv, del1 = max_baer_hit_and_survives_del1(pts)
            is_expected = (u == Vq and c == nsq)
            assert surv == is_expected, (q, u, c, mh, surv)
            assert del1 == is_expected, (q, u, c, mh, del1)
            c3_surv += surv
            c3_del1_surv += del1
    assert c3_surv == 1 and c3_del1_surv == 1

    # 2. Lemma B: Tangenten-Kegelschnitte an V in l_inf \ D
    for c in (1, nsq):
        pts = [(F.mul[c][F.mul[u][u]], F.add[F.mul[V][F.mul[c][F.mul[u][u]]]][u]) for u in range(Q)]
        mh, surv, del1 = max_baer_hit_and_survives_del1(pts)
        assert not surv
        if q >= 5:
            assert not del1, (q, c, mh, del1)

    # 3. Lemma C: Gemischte Sekanten C2: C cap l_inf = {V, inf}
    for c in (1, nsq):
        pts = [(x, F.add[F.mul[V][x]][F.mul[c][F.inv[x]]]) for x in range(1, Q)]
        mh, surv, del1 = max_baer_hit_and_survives_del1(pts)
        if q >= 5:
            assert not surv and not del1, (q, c, mh, surv, del1)
        else:
            # q=3: C2 nsq ueberlebt! (erklaert die 144 vererbten vollstaendigen 9-Boegen in Hall(9))
            assert surv == (c == nsq)

    # 4. Frobenius-Hyperbeln x^q * y = c gegen D_norm = {z : z^{q+1} = 1}
    D_norm = {z for z in range(1, Q) if F.pw(z, q + 1) == 1}
    assert len(D_norm) == q + 1
    frob_surv = 0
    for c in range(1, Q):
        # y = c / x^q; pruefe geerbte Geraden y = m*x (m not in D_norm, m != 0) durch (0,0)
        # Schnitt: m*x^{q+1} = c => m = c / r (r in F_q^*) gibt q+1 Schnittpunkte
        bad_lines = [F.mul[c][F.inv[r]] for r in Fq if r != 0 and F.mul[c][F.inv[r]] not in D_norm]
        if not bad_lines:
            frob_surv += 1
        else:
            # Pruefe direkt, dass jede solche Gerade q+1 Punkte der Kurve trifft
            m0 = bad_lines[0]
            hits = sum(1 for x in range(1, Q) if F.mul[m0][x] == F.mul[c][F.inv[fr[x]]])
            assert hits == q + 1
    if q == 3:
        assert frob_surv == 4  # Genau die 4 Elemente mit c^4 = 1 (entspricht den 36 Frobenius-Ovalen)
    else:
        assert frob_surv == 0  # Fuer alle q >= 5: 0/Q-1 ueberleben!

    # 5. Ueberschuss e_V(C) ueber alle repraesentativen Kegelschnitttypen
    u_nc = next(x for x in non_Fq if x != Vq)
    inv_conj = F.inv[F.sub[V][Vq]]
    inv_nc = F.inv[F.sub[V][u_nc]]
    conic_reps = [
        ("Parab_D_sq", [(x, F.mul[x][x]) for x in range(Q)]),
        ("Parab_D_nsq", [(x, F.mul[nsq][F.mul[x][x]]) for x in range(Q)]),
        ("Parab_nonD_sq", [(F.mul[u][u], F.add[F.mul[V][F.mul[u][u]]][u]) for u in range(Q)]),
        ("Parab_nonD_nsq", [(F.mul[nsq][F.mul[u][u]], F.add[F.mul[V][F.mul[nsq][F.mul[u][u]]]][u]) for u in range(Q)]),
        ("C1_sq", [(x, F.inv[x]) for x in range(1, Q)]),
        ("C1_nsq", [(x, F.mul[nsq][F.inv[x]]) for x in range(1, Q)]),
        ("C2_sq", [(x, F.add[F.mul[V][x]][F.inv[x]]) for x in range(1, Q)]),
        ("C2_nsq", [(x, F.add[F.mul[V][x]][F.mul[nsq][F.inv[x]]]) for x in range(1, Q)]),
        ("C3_conj_sq", [(F.mul[F.sub[F.inv[w]][w]][inv_conj], F.add[F.mul[V][F.mul[F.sub[F.inv[w]][w]][inv_conj]]][w]) for w in range(1, Q)]),
        ("C3_conj_nsq", [(F.mul[F.sub[F.mul[nsq][F.inv[w]]][w]][inv_conj], F.add[F.mul[V][F.mul[F.sub[F.mul[nsq][F.inv[w]]][w]][inv_conj]]][w]) for w in range(1, Q)]),
        ("C3_nc_sq", [(F.mul[F.sub[F.inv[w]][w]][inv_nc], F.add[F.mul[V][F.mul[F.sub[F.inv[w]][w]][inv_nc]]][w]) for w in range(1, Q)]),
        ("C3_nc_nsq", [(F.mul[F.sub[F.mul[nsq][F.inv[w]]][w]][inv_nc], F.add[F.mul[V][F.mul[F.sub[F.mul[nsq][F.inv[w]]][w]][inv_nc]]][w]) for w in range(1, Q)]),
        ("Ext_sq", [(x, y) for x in range(Q) for y in range(Q) if F.mul[y][y] == F.add[F.mul[nsq][F.mul[x][x]]][1]]),
        ("Ext_nsq", [(x, y) for x in range(Q) for y in range(Q) if F.mul[y][y] == F.add[F.mul[nsq][F.mul[x][x]]][nsq]]),
    ]
    eV_min_all = min(min_eV(pts) for _, pts in conic_reps)
    if q >= 5:
        assert eV_min_all >= q - 1 >= 4, (q, eV_min_all)
    print(f"  q={q} (Q={Q:2d}): Lemma A/B/C (inkl. -1 Punkt) OK; Frobenius-Hyperbeln={frob_surv}/{Q-1}; min e_V(C)={eV_min_all}")


def verify_hall25_explicit():
    """Explizite Konstruktion von Hall(25), Bahnenzerlegung und direkte Pruefung der vererbten Boegen in Typ IIb."""
    print("\n=== Teil 2: Explizite Konstruktion und Pruefung von Hall(25) ===")
    q, Q = 5, 25
    F = GF(Q)
    fr = [F.pw(x, q) for x in range(Q)]
    Fq = sorted(x for x in range(Q) if fr[x] == x)
    Fq_set = set(Fq)
    non_Fq = sorted(x for x in range(Q) if x not in Fq_set)

    cosets = []
    seen = set()
    for a in range(1, Q):
        if a not in seen:
            cosets.append(a)
            for lam in Fq:
                if lam != 0:
                    seen.add(F.mul[a][lam])
    theta = next(x for x in range(Q) if x not in Fq_set)
    decomp = {F.add[z0][F.mul[z1][theta]]: (z0, z1) for z0 in Fq for z1 in Fq}

    pt_inh = {m: Q * Q + i for i, m in enumerate(non_Fq)}
    pt_der = {i: Q * Q + (Q - q) + i for i in range(q + 1)}

    lines = []
    for m in non_Fq:
        pm = pt_inh[m]
        for t in range(Q):
            lines.append(sorted([x + Q * F.add[F.mul[m][x]][t] for x in range(Q)] + [pm]))
    for cid, alpha in enumerate(cosets):
        ainv = F.inv[alpha]
        buckets = {}
        for x in range(Q):
            ix = decomp[F.mul[x][ainv]][1]
            for y in range(Q):
                iy = decomp[F.mul[y][ainv]][1]
                buckets.setdefault((ix, iy), []).append(x + Q * y)
        pd = pt_der[cid]
        for pts in buckets.values():
            lines.append(sorted(pts + [pd]))
    lines.append(list(range(Q * Q, Q * Q + Q + 1)))

    n = len(lines)
    assert n == 651
    axiome(lines, Q)
    verl = desargues_verletzungen(lines, Q, versuche=500, seed=42)
    print(f"  Hall(25) Axiome OK: n={n}, Q={Q}, Desargues-Verletzungen={verl}/500")

    # Kollineationsgruppe (ererbte Gruppe aus PG(2,25) mit Stabilisator von D)
    line_idx = {tuple(g): i for i, g in enumerate(lines)}
    J_from_0 = {}
    for g in lines:
        if 0 in g:
            pinf = g[-1]
            for p in g:
                if p != 0 and p < Q * Q:
                    J_from_0[p] = pinf

    def aff_to_col(aff_fn):
        pm = [0] * n
        for x in range(Q):
            for y in range(Q):
                nx, ny = aff_fn(x, y)
                pm[x + Q * y] = nx + Q * ny
        ox, oy = aff_fn(0, 0)
        for g in lines:
            if 0 in g and g[-1] >= Q * Q:
                pinf = g[-1]
                p1 = g[1] if g[0] == 0 else g[0]
                nx, ny = aff_fn(p1 % Q, p1 // Q)
                dx, dy = F.sub[nx][ox], F.sub[ny][oy]
                pm[pinf] = J_from_0[dx + Q * dy]
        assert sorted(pm) == list(range(n))
        lp = [line_idx[tuple(sorted(pm[p] for p in g))] for g in lines]
        assert sorted(lp) == list(range(n))
        return pm, lp

    prim = next(a for a in range(1, Q) if len({F.pw(a, e) for e in range(1, Q)}) == Q - 1)
    gens = [
        aff_to_col(lambda x, y: (F.add[x][1], y)),
        aff_to_col(lambda x, y: (F.add[x][theta], y)),
        aff_to_col(lambda x, y: (x, F.add[y][1])),
        aff_to_col(lambda x, y: (x, F.add[y][theta])),
        aff_to_col(lambda x, y: (F.mul[2][x], y)),
        aff_to_col(lambda x, y: (F.add[x][y], y)),
        aff_to_col(lambda x, y: (y, x)),
        aff_to_col(lambda x, y, lam=prim: (F.mul[lam][x], F.mul[lam][y])),
        aff_to_col(lambda x, y: (fr[x], fr[y])),
    ]

    def simple_orbits(m, perms):
        par = list(range(m))
        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        for pm in perms:
            for i in range(m):
                ri, rj = find(i), find(pm[i])
                if ri != rj:
                    par[max(ri, rj)] = min(ri, rj)
        return sorted(collections.Counter(find(i) for i in range(m)).values())

    po = simple_orbits(n, [pm for pm, _ in gens])
    lo = simple_orbits(n, [lp for _, lp in gens])
    assert po == [6, 20, 625] and lo == [1, 150, 500]
    print(f"  Punktbahnen={po}, Geradenbahnen={lo}")

    # Lagenbahnen von Hall(25)
    PL = [[] for _ in range(n)]
    for li, g in enumerate(lines):
        for p in g:
            PL[p].append(li)
    lagen = [(V, a, b) for V in range(n) for a, b in itertools.combinations(PL[V], 2)]
    assert len(lagen) == 211575
    lidx = {l: i for i, l in enumerate(lagen)}
    par = list(range(len(lagen)))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for pm, lp in gens:
        for i, (V, a, b) in enumerate(lagen):
            na, nb = lp[a], lp[b]
            if na > nb:
                na, nb = nb, na
            j = lidx[(pm[V], na, nb)]
            ri, rj = find(i), find(j)
            if ri != rj:
                par[max(ri, rj)] = min(ri, rj)
    sz = collections.Counter(find(i) for i in range(len(lagen)))
    assert len(sz) == 12 and sum(sz.values()) == 211575
    print(f"  Lagenbahnen von Hall(25): {len(sz)} Bahnen, Summe={sum(sz.values())}")
    for r, c in sorted(sz.items()):
        V, a, b = lagen[r]
        vt = "aff" if V < 625 else ("inh" if V < 645 else "der")
        at = "inf" if a == 650 else ("inh" if lines[a][-1] < 645 else "der")
        bt = "inf" if b == 650 else ("inh" if lines[b][-1] < 645 else "der")
        print(f"    ({V:3d}[{vt}], {{{a:3d}[{at}], {b:3d}[{bt}]}})  Laenge {c:6d}")

    # Direkte Pruefung aller 600 vererbten Kegelschnitt-Boegen in Typ IIb: (625, {0, 1})
    # V = 625 entspricht Steigung m0 = non_Fq[0]; a = Linie 0 (y = m0*x + 0), b = Linie 1 (y = m0*x + 1)
    m0 = non_Fq[0]
    m0q = fr[m0]
    V_pt = pt_inh[m0]
    U_pt = pt_inh[m0q]
    assert V_pt == 625
    la_set = set(lines[0])
    lb_set = set(lines[1])

    # Inzidenztabelle J fuer direkte Bogenpruefung in Hall(25)
    J = [[-1] * n for _ in range(n)]
    for li, g in enumerate(lines):
        for i in range(Q + 1):
            for j in range(i + 1, Q + 1):
                J[g[i]][g[j]] = J[g[j]][g[i]] = li

    # Konstruiere alle 600 vererbten Kegelschnitt-Boegen:
    # (y - m0*x - t0)(y - m0^5*x - s0) = c, mit t0 in {0, 1} (Tangente b bzw. a), s0 in F_25, c Nichtquadrat (12 Stueck)
    nsqs = [c for c in range(1, Q) if c not in F.sq]
    assert len(nsqs) == 12
    inv_diff = F.inv[F.sub[m0][m0q]]
    inh_arcs = []  # (frozenset_vis_points, type, s0, c)
    for t0, typ in ((1, 'a'), (0, 'b')):
        for s0 in range(Q):
            for c in nsqs:
                # w = y - m0*x - t0 in F_25^* => y - m0^5*x - s0 = c/w
                # Subtraktion: (m0 - m0^5)*x + (t0 - s0) = c/w - w
                oval_aff = []
                for w in range(1, Q):
                    rhs = F.sub[F.sub[F.mul[c][F.inv[w]]][w]][F.sub[t0][s0]]
                    x = F.mul[rhs][inv_diff]
                    y = F.add[F.add[F.mul[m0][x]][t0]][w]
                    oval_aff.append(x + Q * y)
                # Entferne den eindeutigen Punkt auf a (typ='a') bzw. b (typ='b')
                ext_pts = [p for p in oval_aff if p in (la_set if typ == 'a' else lb_set)]
                assert len(ext_pts) == 1
                vis_pts_arc = [p for p in oval_aff if p != ext_pts[0]] + [U_pt]
                assert len(vis_pts_arc) == Q - 1 == 24
                # Pruefe direkt an J von Hall(25), dass vis_pts_arc u {V_pt, ext_pts[0]} ein 26-Bogen (Oval) ist!
                O = vis_pts_arc + [V_pt, ext_pts[0]]
                seen_lines = set()
                for i in range(len(O)):
                    for j in range(i + 1, len(O)):
                        li = J[O[i]][O[j]]
                        seen_lines.add(li)
                # Wenn keine 3 kollinear sind, sind alle C(26,2)=325 Sekanten paarweise verschieden!
                assert len(seen_lines) == 325
                inh_arcs.append((frozenset(vis_pts_arc), typ, s0, c))

    assert len(inh_arcs) == 600
    print(f"\n  Hall(25) Typ IIb ({V_pt}, {{0, 1}}): alle 600 vererbten Kegelschnitt-Boegen (300 a, 300 b) direkt als Ovale verifiziert.")
    print(f"    Alle 600 gehen durch u = sigma_D(V) = {U_pt}; 0 durch die 24 uebrigen Punkte auf l_inf \\ {{{V_pt}, {U_pt}}}.")

    # Pruefe alle 25-Bueschel unter diesen 600 Boegen an u = U_pt!
    # Zwei Boegen durch U_pt sind vertraeglich gdw ihre 23 affinen Punkte disjunkt sind.
    aff_arc_sets = [s - {U_pt} for s, _, _, _ in inh_arcs]
    # Baue Adjazenz als Bitmaske (600 Bits)
    m = len(inh_arcs)
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if aff_arc_sets[i].isdisjoint(aff_arc_sets[j]):
                adj[i] |= 1 << j
                adj[j] |= 1 << i

    # Pruefe: Grad jedes Knotens in adj!
    degs = collections.Counter(x.bit_count() for x in adj)
    print(f"    Vertraeglichkeitsgraph der 600 vererbten Boegen an u={U_pt}: Gradverteilung={dict(degs)}")
    # Cliquensuche fuer Groesse 25 (mit Farb- bzw. Gradpruning)
    pencils_25 = collections.Counter()

    def find_cliques(cl, cand):
        need = Q - len(cl)
        if need == 0:
            na = sum(1 for idx_a in cl if inh_arcs[idx_a][1] == 'a')
            pencils_25[(na, Q - na)] += 1
            return
        if cand.bit_count() < need:
            return
        # Pivot-Waehler (Bron-Kerbosch-Pruning) / direktes Durchlaufen
        c = cand
        while c:
            if c.bit_count() < need:
                return
            lb_bit = c & -c
            v = lb_bit.bit_length() - 1
            c ^= lb_bit
            find_cliques(cl + [v], c & adj[v])

    find_cliques([], (1 << m) - 1)
    assert pencils_25 == {(25, 0): 12, (0, 25): 12}, pencils_25
    print(f"    Alle 25-Bueschel unter den 600 vererbten Boegen an u={U_pt}: {dict(sorted(pencils_25.items()))} (0 gemischt!)")
    print("TEIL 2 OK (Fehler 0)")


def main():
    print("=== Teil 1: Derivations-Lemmas (q = 3, 5, 7) ===")
    for q in (3, 5, 7):
        check_derivation_lemmas(q)
    verify_hall25_explicit()


if __name__ == '__main__':
    main()
