#!/usr/bin/env python3
"""Independent referee check for Satz K (T4_X_EBENE_FABLE.md).  Own code, numpy only."""
import itertools, sys, time
import numpy as np
from math import comb

FAIL = []
def chk(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("   !!! FAIL:", msg)
    return cond

# ---------------------------------------------------------------- fields
def make_field(q):
    """returns add, mul tables (q x q) for GF(q), q in primes or 4, 9"""
    if q in (4, 9):
        p = 2 if q == 4 else 3
        # GF(p^2) = F_p[i]/(i^2 - r i - s) ; q=4: i^2=i+1 ; q=9: i^2=-1 (=2)
        def mul(a, b):
            a0, a1 = a % p, a // p
            b0, b1 = b % p, b // p
            c0, c1, c2 = a0*b0, a0*b1 + a1*b0, a1*b1
            if q == 4:   # i^2 = i + 1
                c0 += c2; c1 += c2
            else:        # i^2 = -1
                c0 -= c2
            return (c0 % p) + p*(c1 % p)
        def add(a, b):
            return ((a % p + b % p) % p) + p*((a//p + b//p) % p)
        A = np.array([[add(a, b) for b in range(q)] for a in range(q)])
        Mu = np.array([[mul(a, b) for b in range(q)] for a in range(q)])
    else:
        A = np.array([[(a+b) % q for b in range(q)] for a in range(q)])
        Mu = np.array([[(a*b) % q for b in range(q)] for a in range(q)])
    return A, Mu

def miquelian_rows(q):
    A, Mu = make_field(q)
    rows = []
    for a in range(q):
        for b in range(q):
            for c in range(q):
                r = [A[A[Mu[a, Mu[x, x]], Mu[b, x]], c] for x in range(q)] + [a]
                rows.append(r)
    return np.array(rows), (A, Mu)

# ---------------------------------------------------------------- generic plane
class Plane:
    def __init__(self, rows, q):
        self.q = q
        self.rows = rows
        n, cols = rows.shape
        assert cols == q+1 and n == q**3
        self.npts = q*(q+1)
        M = np.zeros((n, self.npts), dtype=np.int64)
        for g in range(q+1):
            M[np.arange(n), g*q + rows[:, g]] = 1
        self.M = M
        self.I = M @ M.T                    # intersection numbers
        self.Touch = (self.I == 1)

    def check_axioms(self):
        q = self.q
        ok = True
        # strength 3 index 1
        for cols in itertools.combinations(range(q+1), 3):
            sub = self.rows[:, cols]
            key = sub[:, 0]*q*q + sub[:, 1]*q + sub[:, 2]
            ok &= (len(np.unique(key)) == q**3)
        off = self.I - np.diag(np.diag(self.I))
        ok &= off.max() <= 2
        return bool(ok)

    def at(self, P):
        q = self.q
        Z = np.nonzero(self.M[:, P] == 1)[0]
        E = np.nonzero(self.M[:, P] == 0)[0]
        g = P // q
        offg = np.array([u for u in range(self.npts) if u // q != g])
        return Z, E, g, offg

def pencils_at(pl, Y):
    """classes of 'equal or touching' among circles through Y; verifies equivalence relation (F1)"""
    q = pl.q
    Zy = np.nonzero(pl.M[:, Y] == 1)[0]
    R = pl.Touch[np.ix_(Zy, Zy)] | np.eye(len(Zy), dtype=bool)
    classes, seen, ok = [], set(), True
    for i in range(len(Zy)):
        if i in seen: continue
        cl = np.nonzero(R[i])[0]
        # equivalence: every member has the same row
        ok &= all((R[j] == R[i]).all() for j in cl)
        seen.update(cl.tolist())
        classes.append(Zy[cl])
    ok &= (len(classes) == q) and all(len(c) == q for c in classes)
    # each class covers each non-parallel point exactly once
    g = Y // q
    for c in classes:
        cov = pl.M[c].sum(axis=0)
        for u in range(pl.npts):
            if u // q != g: ok &= (cov[u] == 1)
    return classes, bool(ok)

def check_F1_F2(pl, label):
    q = pl.q
    f1 = True; f2 = True; n2 = 0
    for Y in range(pl.npts):
        classes, ok = pencils_at(pl, Y)
        f1 &= ok
        notY = pl.M[:, Y] == 0
        for c in classes:
            cnt = pl.Touch[c].sum(axis=0)       # for each circle E: # members of pencil touching E
            f2 &= bool((cnt[notY] == 1).all()); n2 += int(notY.sum())
    chk(f1, f"{label} F1"); chk(f2, f"{label} F2")
    print(f"   F1 pencils (all {pl.npts} points): {'ok' if f1 else 'FAIL'};  F2 one tangent per pencil, {n2} (Y,pencil,E) cases: {'ok' if f2 else 'FAIL'}")

def check_F3(pl, P, hist):
    """common tangents through P of two circles E != E' not through P; returns ok"""
    q = pl.q
    Z, E, g, offg = pl.at(P)
    A = pl.Touch[np.ix_(Z, E)].astype(np.int64)
    G = A.T @ A
    n = len(E)
    iu = np.triu_indices(n, 1)
    vals = G[iu]
    ok = vals.max() <= 2
    # parity / case split
    samepoint = (pl.rows[E, g][:, None] == pl.rows[E, g][None, :])
    h = pl.I[np.ix_(E, E)] - samepoint.astype(np.int64)     # common points off g
    ok &= bool(((G - h)[iu] % 2 == 0).all())
    # case B (same point on g): exactly 1 if h==1, 0 if h==0   (Astra (3))
    sp = samepoint[iu]
    ok &= bool((vals[sp] == h[iu][sp]).all())
    for v, c in zip(*np.unique(vals, return_counts=True)):
        hist[int(v)] = hist.get(int(v), 0) + int(c)
    return bool(ok)

def check_V(pl, P, triples=True):
    q = pl.q
    Z, E, g, offg = pl.at(P)
    A = pl.Touch[np.ix_(Z, E)].astype(np.int64)
    res = {}
    # (a)
    res['a'] = bool((A.sum(axis=1) == q*(q-1)).all())
    # (b)
    B = A @ A.T
    IZ = pl.I[np.ix_(Z, Z)]
    two = (IZ == 2); one = (IZ == 1)
    res['b'] = bool((B[two] == q-1).all()) and bool((B[one] == 0).all())
    res['b_n'] = int(two.sum()) // 2
    # (c)
    if triples:
        # second common points
        MZ = pl.M[Z]
        nz = len(Z)
        okc = True; n_good = 0; n_conc = 0; okconc = True
        for i in range(nz):
            for j in range(i+1, nz):
                if not two[i, j]: continue
                v = A[i] * A[j]
                cnt = A @ v                                   # for every third circle
                third = two[i] & two[j]
                third[:j+1] = False
                # concurrency: common point off g of all three
                com = (MZ[i] * MZ[j])                         # P and w
                conc = (MZ @ com) == 2                        # contains P and w
                good = third & ~conc
                bad = third & conc
                okc &= bool((cnt[good] == 1).all()); n_good += int(good.sum())
                okconc &= bool((cnt[bad] == 0).all()); n_conc += int(bad.sum())
        res['c'] = okc; res['c_n'] = n_good; res['c_conc0'] = okconc; res['c_conc_n'] = n_conc
    # (d)
    D = A @ pl.M[E]                # (C, u): circles in E through u touching C
    res['d'] = bool((D[:, offg] == q-1).all())
    res['d_n'] = len(Z) * len(offg)
    res['d_inC'] = int(pl.M[Z][:, offg].sum());
    return res

def check_K(pl, P, KO, arc, label):
    """Lemma T, Lemma P, moments.  KO = list of q point indices (one per generator != g).
       returns dict with joint distribution of (k,t)."""
    q = pl.q
    Z, E, g, offg = pl.at(P)
    ok = {}
    ind = np.zeros(pl.npts, dtype=np.int64); ind[KO] = 1
    aC = pl.M[Z] @ ind
    ok['Ta_le2'] = bool(aC.max() <= 2)
    Tloc = np.nonzero(aC == 1)[0]
    ok['Ta_size'] = (len(Tloc) == q)
    # one tangent per point u
    per_u = pl.M[np.ix_(Z[Tloc], KO)].sum(axis=0)
    ok['Ta_one_per_u'] = bool((per_u == 1).all())
    T = Z[Tloc]
    IT = pl.I[np.ix_(T, T)]
    ok['Tb_pairs_meet_twice'] = bool((IT[np.triu_indices(len(T), 1)] == 2).all())
    ok['Tb_no3_concurrent'] = bool(pl.M[T][:, offg].sum(axis=0).max() <= 2)
    k = pl.M[E] @ ind
    t = pl.Touch[np.ix_(T, E)].sum(axis=0)
    ok['P_parity'] = bool(((k - t) % 2 == 0).all())
    # moments
    c2 = lambda v: int((v*(v-1)//2).sum())
    c3 = lambda v: int((v*(v-1)*(v-2)//6).sum())
    ok['k_mom'] = (int(k.sum()), c2(k), c3(k)) == (q*q*(q-1), comb(q, 2)*(q-1), comb(q, 3))
    ok['t_mom'] = (int(t.sum()), c2(t), c3(t)) == (q*q*(q-1), comb(q, 2)*(q-1), comb(q, 3))
    ok['tk'] = int((t*k).sum()) == q*q*(q-1)
    if arc:
        ok['arc_k_le3'] = bool(k.max() <= 3)
        ok['t_le3'] = bool(t.max() <= 3)
        ok['sum_sq'] = int(((t-k)**2).sum()) == 2*q*(q-1)**2
    joint = {}
    for a, b in zip(k.tolist(), t.tolist()):
        joint[(a, b)] = joint.get((a, b), 0) + 1
    for name, v in ok.items():
        chk(v, f"{label} {name}")
    return ok, joint, int(t.max()), int(k.max())

# ================================================================ (a) real object q=3
def part_a():
    print("=== (a) real object: code {x in Z_3^5 : sum x = 0}, q=3")
    q = 3
    words = np.array([w for w in itertools.product(range(3), repeat=5) if sum(w) % 3 == 0])
    assert len(words) == 81
    tot = 0; agg = {}; joint_all = {}; fl = {}
    planes = 0
    for s in range(5):
        others = [c for c in range(5) if c != s]
        for b in range(3):
            layer = words[words[:, s] == b][:, others]
            pl = Plane(layer, q)
            chk(pl.check_axioms(), "q=3 layer is Laguerre plane")
            planes += 1
            if s == 0 and b == 0:
                check_F1_F2(pl, "q=3")
            h = {}
            f3 = all(check_F3(pl, P, h) for P in range(pl.npts))
            chk(f3, "q=3 F3")
            for P in range(pl.npts):
                r = check_V(pl, P)
                for key in 'abcd':
                    chk(r[key], f"q=3 Lemma V({key})")
                chk(r['c_conc0'], "q=3 V(c) concurrent -> 0")
            for Kw in words[words[:, s] != b]:
                Kr = Kw[others]
                Kpts = [gg*q + int(Kr[gg]) for gg in range(4)]
                # arc?
                assert (pl.M[:, Kpts].sum(axis=1)).max() <= 3
                for P in Kpts:
                    KO = [u for u in Kpts if u != P]
                    ok, joint, tmax, kmax = check_K(pl, P, KO, True, "q=3 code")
                    tot += 1
                    for kk, v in ok.items():
                        agg[kk] = agg.get(kk, True) and v
                    key = tuple(sorted(joint.items()))
                    joint_all[key] = joint_all.get(key, 0) + 1
    print(f"   {planes} layers (all Laguerre planes: axioms, F3 at all points, Lemma V(a)-(d) at all points checked)")
    print(f"   {tot} cases (layer, outer word K, P in K)")
    for kk, v in agg.items():
        print(f"     {kk:22s}: {'ok' if v else 'FAIL'}")
    print("   joint distributions {(k,t): count} seen:")
    for key, c in joint_all.items():
        print(f"     {c} cases: {dict(key)}")

# ================================================================ (b) miquelian
def part_b(q, allP_F3, allP_V, do_F12=True):
    t0 = time.time()
    print(f"=== (b) miquelian Laguerre plane, q={q}")
    rows, (A_, Mu) = miquelian_rows(q)
    pl = Plane(rows, q)
    chk(pl.check_axioms(), f"q={q} axioms")
    print("   OA strength 3 index 1 and |C∩C'|<=2: ok")
    if do_F12:
        check_F1_F2(pl, f"q={q}")
    P0 = q*q + 0                         # (infinity, 0)
    # F3
    Ps = range(pl.npts) if allP_F3 else [P0, 0, 1*q+3, q*q+2]
    hist = {}; f3 = True; npairs = 0
    for P in Ps:
        f3 &= check_F3(pl, P, hist)
    chk(f3, f"q={q} F3")
    print(f"   F3 at {len(list(Ps))} points P, all pairs E!=E' not through P ({sum(hist.values())} pairs): "
          f"{'ok' if f3 else 'FAIL'}; histogram #common tangents through P: {hist}")
    # Lemma V
    Ps = range(pl.npts) if allP_V else [P0]
    agg = {}; cn = 0; dn = 0; bn = 0; ccn = 0
    for P in Ps:
        r = check_V(pl, P)
        for key in ['a', 'b', 'c', 'd', 'c_conc0']:
            agg[key] = agg.get(key, True) and r[key]
        cn += r['c_n']; dn += r['d_n']; bn += r['b_n']; ccn += r['c_conc_n']
    for key in agg: chk(agg[key], f"q={q} Lemma V {key}")
    print(f"   Lemma V at {len(list(Ps))} points P: (a) {'ok' if agg['a'] else 'FAIL'}; "
          f"(b) {bn} pairs {'ok' if agg['b'] else 'FAIL'} (touching pairs give 0); "
          f"(c) {cn} admissible triples {'ok' if agg['c'] else 'FAIL'} "
          f"[{ccn} concurrent triples all give 0: {'ok' if agg['c_conc0'] else 'FAIL'}]; "
          f"(d) all {dn} (C,u) {'ok' if agg['d'] else 'FAIL'}")
    # parabolas at P0
    aggK = {}; npar = 0; tmaxs = set(); kmaxs = set(); joints = {}
    for al in range(1, q):
        for be in range(q):
            for ga in range(q):
                c_idx = al*q*q + be*q + ga
                KO = [x*q + int(rows[c_idx, x]) for x in range(q)]
                ok, joint, tmax, kmax = check_K(pl, P0, KO, False, f"q={q} parabola")
                npar += 1; tmaxs.add(tmax); kmaxs.add(kmax)
                for kk, v in ok.items():
                    aggK[kk] = aggK.get(kk, True) and v
                key = tuple(sorted(joint.items()))
                joints[key] = joints.get(key, 0) + 1
    print(f"   {npar} parabolas K_O (all alpha!=0, beta, gamma), P=(inf,0):")
    for kk, v in aggK.items():
        print(f"     {kk:22s}: {'ok' if v else 'FAIL'}")
    print(f"     max t over E: {sorted(tmaxs)}, max k over E: {sorted(kmaxs)} (parabola itself is a circle: not an arc)")
    print(f"     distinct joint (k,t) tables: {len(joints)}")
    if q <= 7:
        for key, c in joints.items():
            print(f"       {c} parabolas: {dict(key)}")
    print(f"   [{time.time()-t0:.1f}s]")
    return pl

# ================================================================ teeth: even q
def part_even(q=4):
    print(f"=== control (test has teeth): q={q} even, miquelian")
    rows, _ = miquelian_rows(q)
    pl = Plane(rows, q)
    print("   axioms:", pl.check_axioms())
    # F2
    bad = 0; tot = 0
    for Y in range(pl.npts):
        Zy = np.nonzero(pl.M[:, Y] == 1)[0]
        R = pl.Touch[np.ix_(Zy, Zy)] | np.eye(len(Zy), dtype=bool)
        seen = set()
        for i in range(len(Zy)):
            if i in seen: continue
            cl = np.nonzero(R[i])[0]; seen.update(cl.tolist())
            cnt = pl.Touch[Zy[cl]].sum(axis=0)
            notY = pl.M[:, Y] == 0
            bad += int((cnt[notY] != 1).sum()); tot += int(notY.sum())
    print(f"   F2 violated in {bad} of {tot} cases (expected: fails for even q)")
    hist = {}
    Z, E, g, offg = pl.at(q*q)
    A = pl.Touch[np.ix_(Z, E)].astype(np.int64); G = A.T @ A
    vals = G[np.triu_indices(len(E), 1)]
    print("   F3 histogram at P=(inf,0):", dict(zip(*[x.tolist() for x in np.unique(vals, return_counts=True)])))

# ================================================================ arithmetic of Schritt 3/5
def part_arith():
    print("=== arithmetic (Schritte 1,3,5) for odd q <= 199, exact integers")
    ok = True; firstbad = None
    for q in range(3, 200, 2):
        n3 = comb(q, 3); n2 = comb(q, 2)*(q-1) - 3*n3; n1 = q*q*(q-1) - 2*n2 - 3*n3
        n0 = q**3 - q**2 - n1 - n2 - n3
        ok &= (n2 == comb(q, 2)) and (2*n1 == q*q*(q-1)) and n0 >= 0
        ok &= (3*(n1+n3) == q*(q-1)*(2*q-1))
        sf = (n1+n3) - q*q*(q-1) + 2*comb(q, 2)*(q-1) - 4*comb(q, 3)
        ok &= (sf == 0)
        lhs = 2*q*(q-1)**2; rhs = 8*comb(q+1, 3)
        ok &= (n2 + n3 == comb(q+1, 3))
        contra = lhs > rhs
        ok &= (contra == (q >= 7))
        # exact optimum: max of sum (t-k)^2 over joint tables with both marginals n, parity equal
        # = 4 * max #{t != k};  pairs (0,2),(2,0),(1,3),(3,1): max = 2*min(n0,n2) + 2*min(n1,n3)
        best = 4*(2*min(n0, n2) + 2*min(n1, n3))
        ok &= (best <= rhs) and ((lhs > best) == (q >= 7))
    f = lambda t: (t % 2) - t + 2*comb(t, 2) - 4*comb(t, 3)
    ok &= all(f(t) == 0 for t in range(4)) and all(f(t) < 0 for t in range(4, 2000))
    chk(ok, "arithmetic")
    print("   n_j formulas, sum f = 0, f(0..3)=0, f(t)<0 for 4<=t<2000, contradiction iff q>=7 (also with the exact"
          " transport optimum 8(min(n0,n2)+min(n1,n3))):", 'ok' if ok else 'FAIL')
    for q in (3, 5, 7, 9, 11):
        print(f"     q={q}: required sum(t-k)^2 = {2*q*(q-1)**2}, upper bound 8*C(q+1,3) = {8*comb(q+1,3)}")

if __name__ == "__main__":
    part_a()
    part_b(5, allP_F3=True, allP_V=True)
    part_b(7, allP_F3=True, allP_V=True)
    part_b(9, allP_F3=True, allP_V=False)
    part_b(11, allP_F3=False, allP_V=False)
    part_even(4)
    part_arith()
    print("=== TOTAL FAILURES:", len(FAIL))
    for m in sorted(set(FAIL)): print("   ", m)
