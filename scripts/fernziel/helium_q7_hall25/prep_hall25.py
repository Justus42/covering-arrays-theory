#!/usr/bin/env python3
r"""
prep_hall25.py -- Exports Hall(25) incidence data and symmetry-reduced
canonical non-inherited 3-secant tasks for:
  - Type IIb: representative (V=625, {a=0, b=1}), ALL 5 u-orbits on l_inf \ {625}
  - Type Ib:  representative (V=625, {a=0, b=650})

Uses GF, axiome from scripts/fernziel/helium_ordnung9/ebenen9.py (read-only),
matching verify_hall25_and_lemmas.py exactly.

Usage: python3 prep_hall25.py <out_data_file>
"""
import collections
import itertools
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HELIUM_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, '..', 'helium_ordnung9'))
sys.path.insert(0, HELIUM_DIR)

from ebenen9 import GF, axiome


def build_hall25():
    q, Q = 5, 25
    F = GF(Q)
    fr = [F.pw(x, q) for x in range(Q)]
    Fq = sorted(x for x in range(Q) if fr[x] == x)
    Fq_set = set(Fq)
    non_Fq = sorted(x for x in range(Q) if x not in Fq_set)

    cosets, seen = [], set()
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

    J = [[-1] * n for _ in range(n)]
    for li, g in enumerate(lines):
        for i in range(Q + 1):
            for j in range(i + 1, Q + 1):
                J[g[i]][g[j]] = J[g[j]][g[i]] = li

    return F, fr, Fq, non_Fq, theta, lines, J, pt_inh, pt_der


def build_stabilizers(F, fr, Fq, non_Fq, lines, pt_inh):
    Q, n = 25, len(lines)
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
        return tuple(pm)

    m0 = non_Fq[0]
    gl25 = [(a, b, c, d) for a in Fq for b in Fq for c in Fq for d in Fq
            if F.sub[F.mul[a][d]][F.mul[b][c]] != 0]
    cos_reps, seen = [], set()
    for lam in range(1, Q):
        if lam not in seen:
            cos_reps.append(lam)
            for s in Fq:
                if s != 0:
                    seen.add(F.mul[lam][s])

    def get_lin_stab(fix_set_01):
        stab = []
        for (a, b, c, d) in gl25:
            for lam in cos_reps:
                for e in (0, 1):
                    mx = fr[1] if e else 1
                    my = fr[m0] if e else m0
                    nx = F.add[F.mul[a][mx]][F.mul[b][my]]
                    ny = F.add[F.mul[c][mx]][F.mul[d][my]]
                    if nx == 0:
                        continue
                    if F.mul[ny][F.inv[nx]] != m0:
                        continue
                    tx = F.mul[lam][b]
                    ty = F.mul[lam][d]
                    dt = F.sub[ty][F.mul[m0][tx]]
                    if fix_set_01:
                        if dt == 1:
                            s = 0
                        elif dt == F.sub[0][1]:
                            s = 1
                        else:
                            continue
                    else:
                        s = 0

                    def fn(x, y, a=a, b=b, c=c, d=d, lam=lam, e=e, s=s):
                        xx = fr[x] if e else x
                        yy = fr[y] if e else y
                        nx_ = F.mul[lam][F.add[F.mul[a][xx]][F.mul[b][yy]]]
                        ny_ = F.add[F.mul[lam][F.add[F.mul[c][xx]][F.mul[d][yy]]]][s]
                        return nx_, ny_

                    pm = aff_to_col(fn)
                    stab.append((pm, (a, b, c, d, lam, e, s)))
        return stab

    return m0, get_lin_stab(True), get_lin_stab(False)


def act_dir_D(F, g, d):
    a, b, c, d_, lam, e, s = g
    if d == 'inf':
        nx, ny = b, d_
    else:
        nx = F.add[a][F.mul[b][d]]
        ny = F.add[c][F.mul[d_][d]]
    if nx == 0:
        return 'inf'
    return F.mul[ny][F.inv[nx]]


def pg_line_through_0(F, Q, m0, d, forbidden_t):
    """Points (x + Q*y) on PG(2,25)-line through (0,0) of direction d in D, excluding t in forbidden_t."""
    pts = []
    if d == 'inf':
        for y in range(Q):
            t = y
            if t not in forbidden_t:
                pts.append(0 + Q * y)
    else:
        for x in range(Q):
            y = F.mul[d][x]
            t = F.sub[y][F.mul[m0][x]]
            if t not in forbidden_t:
                pts.append(x + Q * y)
    return sorted(pts)


def full_line_stab_perms(F, Q, m0, stab_u, d, line_pts_set):
    """All elements of Stab(V, {a,b}, u) * T_V preserving the PG-line ell_0(d) setwise!"""
    # Map each translation along V: (x, y) -> (x + s, y + m0*s)
    # After applying g in stab_u with g(d) == d, g(0,0) = (0, s0) where s0 in {0, 1}.
    # We need to compose with a V-translation T_r so that (x', y') = g(0,0) + (r, m0*r) lies on ell_0(d)!
    perms = []
    for pm, g in stab_u:
        if act_dir_D(F, g, d) != d:
            continue
        # Image of (0,0) under g is pm[0]
        ox, oy = pm[0] % Q, pm[0] // Q
        # Find r such that (ox + r, oy + m0*r) is on ell_0(d)
        if d == 'inf':
            r = F.sub[0][ox]
        else:
            # oy + m0*r = d*(ox + r) => (m0 - d)*r = d*ox - oy
            r = F.mul[F.sub[F.mul[d][ox]][oy]][F.inv[F.sub[m0][d]]]
        # Build induced permutation on line_pts_set
        sub = {}
        ok = True
        for p in line_pts_set:
            np = pm[p]
            px, py = np % Q, np // Q
            qx, qy = F.add[px][r], F.add[py][F.mul[m0][r]]
            qp = qx + Q * qy
            if qp not in line_pts_set:
                ok = False
                break
            sub[p] = qp
        assert ok
        perms.append(sub)
    return perms


def canonical_triples(J, line_pts, u_pt, perms):
    """
    Returns sorted list of canonical representative triples (p1, p2, p3) on line_pts
    such that {p1, p2, p3} (+ u_pt if u_pt >= 0) is an arc in Hall(25).
    Also returns total count of valid triples before symmetry reduction.
    """
    # Filter triples
    valid = []
    for p1, p2, p3 in itertools.combinations(line_pts, 3):
        l12 = J[p1][p2]
        if J[p1][p3] == l12:
            continue
        if u_pt >= 0:
            if J[p1][u_pt] == l12 or J[p1][u_pt] == J[p1][p3] or J[p2][u_pt] == J[p2][p3]:
                continue
        valid.append((p1, p2, p3))

    # Deduplicate by orbit under perms
    seen = set()
    reps = []
    for tr in valid:
        if tr in seen:
            continue
        orb = set()
        for sub in perms:
            nt = tuple(sorted((sub[tr[0]], sub[tr[1]], sub[tr[2]])))
            orb.add(nt)
        seen.update(orb)
        reps.append((min(orb), len(orb)))
    return reps, len(valid)


def main():
    out_path = sys.argv[1]
    F, fr, Fq, non_Fq, theta, lines, J, pt_inh, pt_der = build_hall25()
    Q, n = 25, 651
    m0, stab_IIb, stab_Ib = build_stabilizers(F, fr, Fq, non_Fq, lines, pt_inh)
    V_pt = pt_inh[m0]
    U_pt = pt_inh[fr[m0]]
    assert V_pt == 625 and U_pt == 642

    # Check stabilizers sizes
    assert len(stab_IIb) == 24 and len(stab_Ib) == 288

    # Compute exact tasks for Type IIb
    pts_inf = [p for p in range(625, 651) if p != V_pt]
    seen_u = set()
    u_orbs = []
    for p in pts_inf:
        if p in seen_u:
            continue
        orb = sorted({pm[p] for pm, _ in stab_IIb})
        seen_u.update(orb)
        u_orbs.append(orb)

    D_dirs = Fq + ['inf']
    tasks = []  # (kind, u_pt, u_orb_len, d_label, d_orb_len, reps_list, total_valid_triples)

    print("=== Hall(25) Symmetry Reduction Summary ===")
    print(f"V={V_pt}, m0={m0}, sigma_D(V)={U_pt}")
    print(f"|Stab_lin(IIb)|={len(stab_IIb)} (full={len(stab_IIb)*25}), |Stab_lin(Ib)|={len(stab_Ib)} (full={len(stab_Ib)*25})")
    print("\nType IIb (625, {0, 1}) non-inherited tasks:")
    tot_iib_reps = 0
    for uorb in u_orbs:
        u = uorb[0]
        su = [(pm, g) for pm, g in stab_IIb if pm[u] == u]
        seen_d = set()
        for dd in D_dirs:
            if dd in seen_d:
                continue
            dorb = {act_dir_D(F, g, dd) for _, g in su}
            seen_d.update(dorb)
            lpts = pg_line_through_0(F, Q, m0, dd, {0, 1})
            assert len(lpts) == 23
            perms = full_line_stab_perms(F, Q, m0, su, dd, set(lpts))
            reps, nval = canonical_triples(J, lpts, u, perms)
            tot_iib_reps += len(reps)
            tag = "U=m0^5" if u == U_pt else ("inh" if u < 645 else "der")
            print(f"  IIb u={u} ({tag:6s}, |u_orb|={len(uorb)}) d={str(dd):3s} (|d_orb|={len(dorb)}, |line_stab|={len(perms):2d}): valid_triples={nval:4d} -> {len(reps):3d} reps")
            tasks.append(("IIb", u, len(uorb), str(dd), len(dorb), reps, nval))
    print(f"  TOTAL IIb canonical triple tasks: {tot_iib_reps}")

    # Type Ib: all 6 D-dirs are 1 orbit -> d = 'inf'
    print("\nType Ib (625, {0, 650}) non-inherited tasks:")
    lpts_ib = pg_line_through_0(F, Q, m0, 'inf', {0})
    assert len(lpts_ib) == 24
    perms_ib = full_line_stab_perms(F, Q, m0, stab_Ib, 'inf', set(lpts_ib))
    reps_ib, nval_ib = canonical_triples(J, lpts_ib, -1, perms_ib)
    print(f"  Ib d=inf (|d_orb|=6, |line_stab|={len(perms_ib)}): valid_triples={nval_ib} -> {len(reps_ib)} reps")
    tasks.append(("Ib", -1, 1, "inf", 6, reps_ib, nval_ib))

    # Write compact text file for C solver
    # Format:
    #   N M (651 651)
    #   651 lines: line points (26 ints each)
    #   651x651 J matrix (not needed if we export lines, C can build J fast!)
    #   visible lines IIb: 23 line indices (2..24)
    #   visible lines Ib:  24 line indices (1..24)
    #   NTASKS
    #   for each task: kind u_pt u_orb_len d_str d_orb_len nreps
    #     nreps lines: p1 p2 p3 orb_len
    with open(out_path, "w") as f:
        f.write(f"{n} {Q}\n")
        for g in lines:
            f.write(" ".join(map(str, g)) + "\n")
        # Verify visible line indices for IIb (2..24) and Ib (1..24)
        for t in range(25):
            assert lines[t][-1] == V_pt
        f.write("23 " + " ".join(str(i) for i in range(2, 25)) + "\n")
        f.write("24 " + " ".join(str(i) for i in range(1, 25)) + "\n")
        f.write(f"{len(tasks)}\n")
        for kind, u, ulen, dstr, dlen, reps, nval in tasks:
            f.write(f"{kind} {u} {ulen} {dstr} {dlen} {len(reps)} {nval}\n")
            for (p1, p2, p3), rlen in reps:
                f.write(f"{p1} {p2} {p3} {rlen}\n")
    print(f"\nWrote {out_path} ({os.path.getsize(out_path)} bytes).")


if __name__ == "__main__":
    main()
