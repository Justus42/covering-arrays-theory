#!/usr/bin/env python3
"""Gegenlese Hall/Dot 297 (Opus), (A) §3.1-3.2: echter kurzer Code mit Rang-2-Familien.

Eigene Konstruktion, nicht Dots Koordinaten: verallgemeinerter Reed-Solomon-Code der Laenge
p+6 ueber dem Matrixkoerper K = F_p[Theta] (Theta^2 = n, Theta D0 = -D0 Theta), Auswertungspunkte
b1,b2,b3 (T-Spalten, N(b)!=1), 0 (beta0), Unendlich (beta1) und die p+1 Normeins-Elemente a,
zufaellige Spaltenmultiplikatoren.  Geprueft werden:
  - additiv/MDS: jede Fuenferauswahl von Spalten gibt eine invertierbare 10x10-Matrix ueber F_p;
  - Identifikation: psi bildet die Spaltenkerne von Z_T auf beta0, beta1 und die natuerlichen
    geerbten Hall-Komponenten S_m (m mit D_m = a D0) ab;
  - Hall-H: B_m = A_m D_m mit D_m aus der Schnittpunktrechnung (algebra.hall_D_bruteforce);
  - Rang 1 nach der Definition aus STAERKE5_HALL_OPUS.md §4 (Opus Nr. 410) fuer alle drei
    Familien ueber beta0 und ueber beta1, durch alle p^4 Translationen des Schnitts.
"""
import itertools
import random
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra import Fq, mm, madd, msub, msc, mdet, mtr, minv, vm, I2, allmats, rank_mod, hall_D_bruteforce

def nullspace(rows, ncols, p):
    """Kern der linearen Abbildung v -> (v . col) fuer die gegebenen Zeilenvektoren (als Spalten).
    rows: Liste von Funktionalen (Laenge ncols); Rueckgabe Basis {v : <r,v>=0 fuer alle r}."""
    m = [list(r) for r in rows]
    piv = []; rk = 0
    for c in range(ncols):
        pr = next((r for r in range(rk, len(m)) if m[r][c] % p), None)
        if pr is None: continue
        m[rk], m[pr] = m[pr], m[rk]
        iv = pow(m[rk][c], p - 2, p); m[rk] = [(x * iv) % p for x in m[rk]]
        for r in range(len(m)):
            if r != rk and m[r][c] % p:
                f = m[r][c]; m[r] = [(x - f * y) % p for x, y in zip(m[r], m[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * ncols; v[fc] = 1
        for r, pc in enumerate(piv): v[pc] = (-m[r][fc]) % p
        basis.append(v)
    return basis

def solve(A_cols, b, p):
    """loese sum x_i A_cols[i] = b (Vektoren gleicher Laenge), eindeutige Loesung erwartet."""
    n = len(A_cols); L = len(b)
    aug = [[A_cols[i][r] for i in range(n)] + [b[r]] for r in range(L)]
    rk = 0; piv = []
    for c in range(n):
        pr = next((r for r in range(rk, L) if aug[r][c] % p), None)
        if pr is None: continue
        aug[rk], aug[pr] = aug[pr], aug[rk]
        iv = pow(aug[rk][c], p - 2, p); aug[rk] = [(x * iv) % p for x in aug[rk]]
        for r in range(L):
            if r != rk and aug[r][c] % p:
                f = aug[r][c]; aug[r] = [(x - f * y) % p for x, y in zip(aug[r], aug[rk])]
        piv.append(c); rk += 1
    assert rk == n, "nicht eindeutig"
    for r in range(rk, L): assert aug[r][n] % p == 0, "nicht loesbar"
    x = [0] * n
    for r, c in enumerate(piv): x[c] = aug[r][n]
    return x

def rank1_hits(F, p, base):
    """Zahl der beta-wertigen Translationen T, nach denen c_m(u)=f(m)omega(u) gilt (Rang 1).
    base: m -> [Punkt fuer u=e1, Punkt fuer u=e2] in F_p^2."""
    hits = 0
    for T in itertools.product(range(p), repeat=4):
        trows = [(T[0], T[1]), (T[2], T[3])]
        zeta = None; ok = True
        for m, rows in base.items():
            c = []
            for (X, Y), (tx, ty) in zip(rows, trows):
                X2, Y2 = (X + tx) % p, (Y + ty) % p
                c.append(F.sub((Y2, 0), F.mul(m, (X2, 0))))
            if c[0] == (0, 0) and c[1] == (0, 0): continue
            if c[0] == (0, 0): ok = False; break
            z = F.mul(c[1], F.inv(c[0]))
            if F.inFp(z): ok = False; break
            if zeta is None: zeta = z
            elif z != zeta: ok = False; break
        if ok: hits += 1
    return hits

def rank1_positive_control(p, rng):
    """synthetische Rang-1-Familie mit zufaelliger Translation: Test muss sie finden."""
    F = Fq(p)
    ms = rng.sample([x for x in F.els if x[1] != 0], p + 1)
    w = [(1, 0), (rng.randrange(p), 1)]  # omega(e1), omega(e2), F_p-unabhaengig
    T = [(rng.randrange(p), rng.randrange(p)) for _ in range(2)]
    base = {}
    for m in ms:
        f = rng.choice(F.els)
        rows = []
        for i in range(2):
            c = F.mul(f, w[i])
            sol = [(X, Y) for X in range(p) for Y in range(p) if F.sub((Y, 0), F.mul(m, (X, 0))) == c]
            assert len(sol) == 1
            X, Y = sol[0]; rows.append(((X - T[i][0]) % p, (Y - T[i][1]) % p))
        base[m] = rows
    return rank1_hits(F, p, base)

def run(p, rng):
    F = Fq(p); n = F.n
    Dtab = hall_D_bruteforce(p)
    m0 = (rng.randrange(p), 1 + rng.randrange(p - 1))
    D0 = Dtab[m0]
    Thetas = [T for T in allmats(p) if mm(T, T, p) == msc(n, I2, p) and madd(mm(T, D0, p), mm(D0, T, p), p) == (0, 0, 0, 0)]
    Th = rng.choice(Thetas)
    K = [madd(msc(a, I2, p), msc(b, Th, p), p) for a in range(p) for b in range(p)]
    coord = {}
    for a in range(p):
        for b in range(p): coord[madd(msc(a, I2, p), msc(b, Th, p), p)] = (a, b)
    assert len(coord) == p * p
    Kst = [k for k in K if mdet(k, p)]
    N1 = [a for a in K if mdet(a, p) == 1]
    inv_tab = {tuple(v): m for m, v in Dtab.items()}
    msel = {}
    for a in N1:
        Dm = mm(a, D0, p); assert Dm in inv_tab, "aD0 kein Hall-D"
        msel[a] = inv_tab[Dm]
    assert len(set(msel.values())) == p + 1
    others = [b for b in Kst if mdet(b, p) != 1]
    bs = rng.sample(others, 3)
    pts = [("t1", bs[0]), ("t2", bs[1]), ("t3", bs[2]), ("b0", (0, 0, 0, 0))] + [("a", a) for a in N1] + [("inf", None)]
    ncol = len(pts); assert ncol == p + 6
    mult = [rng.choice(Kst) for _ in range(ncol)]
    def kpow(x, e):
        r = I2
        for _ in range(e): r = mm(r, x, p)
        return r
    # F_p-Basis der Nachrichten: f_i in {I, Th}
    msgs = []
    for i in range(5):
        for e in (I2, Th):
            f = [(0, 0, 0, 0)] * 5; f[i] = e; msgs.append(f)
    def codeword(f):
        w = []
        for (lab, x), v in zip(pts, mult):
            if x is None: val = f[4]
            else:
                val = (0, 0, 0, 0)
                for i in range(5): val = madd(val, mm(f[i], kpow(x, i), p), p)
            w.append(mm(v, val, p))
        return w
    def fp(w):  # F_p-Koordinaten
        out = []
        for k in w: out.extend(coord[k])
        return out
    G = [fp(codeword(f)) for f in msgs]  # 10 x 2(p+6)
    # MDS: jede Fuenferauswahl
    mds = 0; tot = 0
    for S in itertools.combinations(range(ncol), 5):
        cols = [c for j in S for c in (2 * j, 2 * j + 1)]
        sub = [[row[c] for c in cols] for row in G]
        tot += 1; mds += rank_mod(sub, p) == 10
    # Z_T und Familien
    idx = {lab: j for j, (lab, x) in enumerate(pts) if lab in ("t1", "t2", "t3", "b0", "inf")}
    acols = {pts[j][1]: j for j in range(ncol) if pts[j][0] == "a"}
    def colfun(j):  # zwei Funktionale auf dem Nachrichtenraum F_p^10
        return [[G[r][2 * j] for r in range(10)], [G[r][2 * j + 1] for r in range(10)]]
    def vec_cw(v, j):
        return tuple(sum(v[r] * G[r][2 * j + s] for r in range(10)) % p for s in range(2))
    ZT = nullspace(colfun(idx["t1"]) + colfun(idx["t2"]) + colfun(idx["t3"]), 10, p)
    assert len(ZT) == 4
    # psi: Z_T -> natuerliche Koordinaten (x,y) in F_p^2 x F_p^2
    Pb0 = mult[idx["b0"]]
    prodb = I2
    for b in bs: prodb = mm(prodb, msub((0, 0, 0, 0), b, p), p)  # P(0) = prod(-b)
    v0 = (1, 0)
    def tok(c): a, b = c; return madd(msc(a, I2, p), msc(b, Th, p), p)
    def psi(v):
        g0 = mm(minv(mm(Pb0, prodb, p), p), tok(vec_cw(v, idx["b0"])), p)
        g1 = mm(minv(mult[idx["inf"]], p), tok(vec_cw(v, idx["inf"])), p)
        x = vm(v0, g1, p); y = vm(vm(v0, g0, p), D0, p)
        return x, y
    def lin(coeffs, basis): return [sum(c * b[r] for c, b in zip(coeffs, basis)) % p for r in range(10)]
    def kernel_in_ZT(j):
        rows = []
        for fnl in colfun(j): rows.append([sum(fnl[r] * z[r] for r in range(10)) % p for z in ZT])
        ker = nullspace(rows, 4, p)
        return [lin(c, ZT) for c in ker]
    # Identifikation der Komponenten
    ident = True
    S0 = kernel_in_ZT(idx["b0"]); Sinf = kernel_in_ZT(idx["inf"])
    for v in S0:
        x, y = psi(v); ident &= y == (0, 0)
    for v in Sinf:
        x, y = psi(v); ident &= x == (0, 0)
    for a, j in acols.items():
        m = msel[a]
        for v in kernel_in_ZT(j):
            x, y = psi(v); P1, P2 = (x[0], y[0]), (x[1], y[1])
            ident &= P2 == F.mul(m, P1) and P1 != (0, 0)
    # psi injektiv auf Z_T
    ident &= rank_mod([list(psi(z)[0]) + list(psi(z)[1]) for z in ZT], p) == 4
    res = dict(p=p, laenge=ncol, mds=f"{mds}/{tot}", identifikation=ident)
    fams = {}
    for X, Y, Wl in (("t1", "t2", "t3"), ("t1", "t3", "t2"), ("t2", "t3", "t1")):
        N = nullspace(colfun(idx[X]) + colfun(idx[Y]), 10, p); assert len(N) == 6
        comp = []
        for v in N:
            if rank_mod(ZT + comp + [v], p) > len(ZT) + len(comp): comp.append(v)
            if len(comp) == 2: break
        s0 = comp
        def sub_vec(a, b): return [(x - y) % p for x, y in zip(a, b)]
        def adjust(svec, anchors):
            # z in Z_T mit cw_j(z) = cw_j(svec) fuer alle Anker j
            target = []; cols = []
            for j in anchors: target.extend(vec_cw(svec, j))
            colsZ = [[c for j in anchors for c in vec_cw(z, j)] for z in ZT]
            if len(anchors) == 1:
                # unterbestimmt: waehle irgendeine Loesung (Nullraumfreiheit ist Translation in beta0)
                rows = [[colsZ[i][r] for i in range(4)] for r in range(2)]
                for coeffs in itertools.product(range(p), repeat=4):
                    if all(sum(c * rr for c, rr in zip(coeffs, row)) % p == target[r] for r, row in enumerate(rows)):
                        return sub_vec(svec, lin(coeffs, ZT))
                raise AssertionError
            x = solve(colsZ, target, p)
            return sub_vec(svec, lin(x, ZT))
        def point_in(Sbasis, j, val):
            cols = [vec_cw(z, j) for z in Sbasis]
            c = solve(cols, list(val), p)
            return [sum(cc * z[r] for cc, z in zip(c, Sbasis)) % p for r in range(10)]
        # zwei Anker: Hall-H
        s2 = [adjust(s, [idx["b0"], idx["inf"]]) for s in s0]
        hallH = True; Amats = {}; Bmats = {}
        for a, j in acols.items():
            m = msel[a]
            Arows = [psi(point_in(S0, j, vec_cw(s, j)))[0] for s in s2]
            Brows = [psi(point_in(Sinf, j, vec_cw(s, j)))[1] for s in s2]
            A = (Arows[0][0], Arows[0][1], Arows[1][0], Arows[1][1]); B = (Brows[0][0], Brows[0][1], Brows[1][0], Brows[1][1])
            Amats[m] = A; Bmats[m] = B
            hallH &= mdet(A, p) != 0 and B == mm(A, Dtab[m], p)
        # homogene Traeger (Lemma C respektiert)
        def carrier(mats):
            ms = list(mats.values()); r = rank_mod(ms, p)
            return r
        # Rang-1-Test ueber beta0 und ueber beta1 (nur ein Anker)
        def rank1(anchor):
            s1 = [adjust(s, [idx[anchor]]) for s in s0]
            Sb = S0 if anchor == "b0" else Sinf
            base = {}
            for a, j in acols.items():
                rows = []
                for s in s1:
                    x, y = psi(point_in(Sb, j, vec_cw(s, j)))
                    rows.append(x if anchor == "b0" else y)
                base[msel[a]] = rows
            return rank1_hits(F, p, base)
        fams[X + Y] = dict(hallH=hallH, rangA=carrier(Amats), rangB=carrier(Bmats),
                           rang1_beta0=rank1("b0"), rang1_beta1=rank1("inf"))
    res["familien"] = fams
    return res

def main():
    rng = random.Random(297)
    for p in (5, 7, 11):
        r = run(p, rng)
        print(r)
        ok = (r["identifikation"] and r["mds"].split("/")[0] == r["mds"].split("/")[1]
              and all(f["hallH"] and f["rang1_beta0"] == 0 and f["rang1_beta1"] == 0 for f in r["familien"].values()))
        print(f"p={p}: Positivkontrolle Rang-1-Test (synthetische Rang-1-Familie, Treffer > 0): {rank1_positive_control(p, rng)}")
        print(f"p={p}: echter additiver MDS-Code der Laenge {r['laenge']}, Hall-H und Rang 2 in allen drei Familien: {ok}")

if __name__ == "__main__":
    main()
