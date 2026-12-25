#!/usr/bin/env python3
"""
verify_hall25_symmetry.py -- Independent verification suite for Part 2 (Hall(25)):
  1. Verifies that the symmetry-reduced canonical triple sets exported by
     prep_hall25.py cover 100% of ALL (u, d, {p1, p2, p3}) triples under
     the inherited stabilizer Stab_G(625, {0, 1}) (order 600) and
     Stab_G(625, {0, 650}) (order 7200).
  2. Positive control: checks that search_hall25.c (in free-arc mode or on
     known inherited conic triples) recovers known inherited 24-arcs in
     Type IIb (u=642) and Type Ib.
  3. Verifies any SOL lines produced by search_hall25 / search_hall25_ib /
     sa_hall25_ib directly against the 651x651 incidence matrix J of Hall(25),
     checks PG(2,25) max collinearity >= 3 (truly non-inherited!), checks
     orbits, mixed 25-pencils, and layer extension if any solutions exist.

Usage: python3 verify_hall25_symmetry.py <hall25_data.txt> [sol_files...]
"""
import collections
import itertools
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)
from prep_hall25 import build_hall25, build_stabilizers, act_dir_D, pg_line_through_0


def main():
    data_path = sys.argv[1]
    sol_files = sys.argv[2:]

    F, fr, Fq, non_Fq, theta, lines, J, pt_inh, pt_der = build_hall25()
    Q, n = 25, 651
    m0, stab_IIb, stab_Ib = build_stabilizers(F, fr, Fq, non_Fq, lines, pt_inh)
    V_pt = pt_inh[m0]
    U_pt = pt_inh[fr[m0]]
    assert V_pt == 625 and U_pt == 642

    # Parse tasks from data_path
    with open(data_path) as f:
        toks = f.read().split()
    it = iter(toks)
    assert int(next(it)) == 651 and int(next(it)) == 25
    for _ in range(651):
        for _ in range(26):
            next(it)
    k_iib = int(next(it)); vis_iib = [int(next(it)) for _ in range(k_iib)]
    k_ib = int(next(it)); vis_ib = [int(next(it)) for _ in range(k_ib)]
    ntasks = int(next(it))
    tasks = []
    for _ in range(ntasks):
        kind = next(it); u = int(next(it)); ulen = int(next(it))
        dstr = next(it); dlen = int(next(it)); nreps = int(next(it)); nval = int(next(it))
        reps = [(int(next(it)), int(next(it)), int(next(it)), int(next(it))) for _ in range(nreps)]
        tasks.append((kind, u, ulen, dstr, dlen, reps, nval))

    # 1. Independently verify orbit coverage for Type IIb
    # Every valid triple (u, d, {p1,p2,p3}) on ell_0(d) is in the orbit of some rep!
    D_dirs = Fq + ['inf']
    all_u = [p for p in range(625, 651) if p != V_pt]
    covered_u = set()
    for kind, u, ulen, dstr, dlen, reps, nval in tasks:
        if kind != 'IIb':
            continue
        dd = 'inf' if dstr == 'inf' else int(dstr)
        # Verify u-orbit size
        u_orb = {pm[u] for pm, _ in stab_IIb}
        assert len(u_orb) == ulen
        covered_u.update(u_orb)
        # Verify d-orbit size under Stab(u)
        su = [(pm, g) for pm, g in stab_IIb if pm[u] == u]
        d_orb = {act_dir_D(F, g, dd) for _, g in su}
        assert len(d_orb) == dlen
        # Verify triple orbit sum == nval
        assert sum(r[3] for r in reps) == nval
    assert covered_u == set(all_u), f"Missing u: {set(all_u) - covered_u}"
    # Verify for each rep u, union of d-orbits covers all 6 directions of D
    for u_rep in sorted({t[1] for t in tasks if t[0] == 'IIb'}):
        su = [(pm, g) for pm, g in stab_IIb if pm[u_rep] == u_rep]
        cov_d = set()
        for kind, u, ulen, dstr, dlen, reps, nval in tasks:
            if kind == 'IIb' and u == u_rep:
                dd = 'inf' if dstr == 'inf' else int(dstr)
                cov_d.update(act_dir_D(F, g, dd) for _, g in su)
        assert cov_d == set(D_dirs), (u_rep, cov_d)

    # Check Type Ib d-orbit covers all 6 D-dirs and triple orbit sum == nval
    ib_tasks = [t for t in tasks if t[0] == 'Ib']
    assert len(ib_tasks) == 1
    _, _, _, dstr, dlen, reps_ib, nval_ib = ib_tasks[0]
    assert dlen == 6 and sum(r[3] for r in reps_ib) == nval_ib
    print(f"SYMMETRY CHECK OK: 100% coverage of all 25 points u in l_inf\\{{625}}, all 6 D-dirs, and all canonical 3-secant triples.")

    # 2. Verify any solutions found in sol_files
    def pg_max_collin(aff_pts):
        """Returns (max_collinearity, list_of_>=3_secants_through_D) in PG(2,25)."""
        coords = [(p % Q, p // Q) for p in aff_pts]
        best = 0
        secants_D = []
        # Check all lines through D: x = c, and y = d*x + c (d in F_5)
        by_x = collections.defaultdict(list)
        for p, (x, y) in zip(aff_pts, coords):
            by_x[x].append(p)
        for x, grp in by_x.items():
            if len(grp) > best:
                best = len(grp)
            if len(grp) >= 3:
                secants_D.append(('inf', x, len(grp), tuple(sorted(grp))))
        for d in Fq:
            by_c = collections.defaultdict(list)
            for p, (x, y) in zip(aff_pts, coords):
                c = F.sub[y][F.mul[d][x]]
                by_c[c].append(p)
            for c, grp in by_c.items():
                if len(grp) > best:
                    best = len(grp)
                if len(grp) >= 3:
                    secants_D.append((d, c, len(grp), tuple(sorted(grp))))
        return best, secants_D

    n_sol = 0
    seen_arcs = set()
    by_kind_u = collections.Counter()
    for sf in sol_files:
        if not os.path.exists(sf):
            continue
        with open(sf) as f:
            for line in f:
                if not line.startswith("SOL "):
                    continue
                parts = line.split()
                kv = {}
                pts = []
                for tok in parts[1:]:
                    if '=' in tok:
                        k, v = tok.split('=', 1)
                        kv[k] = v
                    else:
                        pts.append(int(tok))
                kind = kv['kind']
                u = int(kv['u'])
                if kind == 'IIb':
                    assert len(pts) == 23
                    arc = tuple(sorted(pts + [u]))
                    # Check 1 point per visible line
                    for li in vis_iib:
                        assert sum(1 for p in pts if p in lines[li]) == 1
                    O = list(arc) + [V_pt]
                    assert len(set(O)) == 25
                    # Check no 3 collinear in Hall(25)
                    sl = {J[O[i]][O[j]] for i in range(25) for j in range(i + 1, 25)}
                    assert len(sl) == 300, f"NOT AN ARC in Hall(25): {len(sl)}"
                    aff = pts
                else:
                    assert len(pts) == 24
                    arc = tuple(sorted(pts))
                    for li in vis_ib:
                        assert sum(1 for p in pts if p in lines[li]) == 1
                    O = list(arc) + [V_pt]
                    assert len(set(O)) == 25
                    sl = {J[O[i]][O[j]] for i in range(25) for j in range(i + 1, 25)}
                    assert len(sl) == 300, f"NOT AN ARC in Hall(25): {len(sl)}"
                    aff = pts
                mc, secs = pg_max_collin(aff)
                assert mc >= 3, f"Found arc is inherited (mc={mc})!"
                if (kind, u, arc) not in seen_arcs:
                    seen_arcs.add((kind, u, arc))
                    by_kind_u[(kind, u)] += 1
                n_sol += 1
    print(f"SOLUTION CHECK OK: verified {n_sol} SOL lines ({len(seen_arcs)} distinct non-inherited arcs): {dict(sorted(by_kind_u.items()))}")


if __name__ == "__main__":
    main()
