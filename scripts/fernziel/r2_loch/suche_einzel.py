#!/usr/bin/env python3
"""Exakte Suche: maximale Lochzahl H bei CA(q^(n-2)+x; n-2, n, q), n=q+1.

Teile:  --part c1 | c2:5 | c2:7 | c2:9  --out DATEI   (Textblock schreiben)
        --assemble OUT BLOCK...                        (Bloecke verketten)
"""
import argparse, itertools, sys
from fractions import Fraction
from math import comb
from ortools.sat.python import cp_model

def bound_B(q, x):
    r = x % (q - 1)
    pi = r * (q - 1 - r)
    return -q * q * x + comb(q + 1, 2) * (q * x - pi)

C1_TL = 150

def new_solver(tl):
    s = cp_model.CpSolver()
    s.parameters.num_workers = 3
    s.parameters.random_seed = 1
    if tl: s.parameters.max_time_in_seconds = tl
    return s

# ---------------- C1 ----------------
def c1_verify(rows, q, n, x):
    U = set(rows)
    assert len(U) == len(rows) == q ** (n - 2) + x
    for i, j in itertools.combinations(range(n), 2):
        rest = [k for k in range(n) if k not in (i, j)]
        seen = {tuple(w[k] for k in rest) for w in U}
        if len(seen) != q ** (n - 2):
            return None
    holes = 0
    for v in itertools.product(range(q), repeat=n):
        ok = True
        if v in U: ok = False
        else:
            for p in range(n):
                for a in range(q):
                    if a != v[p] and v[:p] + (a,) + v[p + 1:] in U:
                        ok = False; break
                if not ok: break
        holes += ok
    return holes

def part_c1():
    q, n = 3, 4
    words = list(itertools.product(range(q), repeat=n))
    idx = {w: i for i, w in enumerate(words)}
    out = ["== C1: exakt, q=3, n=4, CA(9+x; 2, 4, 3), x=0..9 ==",
           "x | M | maxH (Status) | B(x) | H/(q^2 x) | Verifikation(H neu gezaehlt)"]
    arrays = []
    for x in range(10):
        m = cp_model.CpModel()
        r = [m.NewBoolVar(f"r{i}") for i in range(len(words))]
        h = [m.NewBoolVar(f"h{i}") for i in range(len(words))]
        m.Add(sum(r) == 9 + x)
        m.Add(h[idx[(0,) * n]] == 1)  # SB: H>=1 => (Symbolpermutation je Spalte) 0000 ist Loch
        for i, j in itertools.combinations(range(n), 2):
            for fix in itertools.product(range(q), repeat=n - 2):
                m.AddBoolOr([r[idx[w]] for w in words
                             if tuple(w[k] for k in range(n) if k not in (i, j)) == fix])
        for v in words:
            ball = {v}
            for p in range(n):
                for a in range(q):
                    ball.add(v[:p] + (a,) + v[p + 1:])
            for u in ball:
                m.AddBoolOr([h[idx[v]].Not(), r[idx[u]].Not()])
            m.AddBoolOr([h[idx[v]]] + [r[idx[u]] for u in ball])
        for p in range(n):  # gueltige Schnitte: Scheibe w_p=a ist CA(;2,3,3) -> >=3 Woerter
            for a in range(q):
                m.Add(sum(r[idx[w]] for w in words if w[p] == a) >= 3)
        cnt = lambda p, a: sum(r[idx[w]] for w in words if w[p] == a)
        for p in range(n - 1): m.Add(cnt(p, 0) >= cnt(p + 1, 0))  # SB Spaltenpermutation
        for p in range(n): m.Add(cnt(p, 1) >= cnt(p, 2))          # SB Symboltausch 1<->2
        m.Maximize(sum(h))
        s = new_solver(C1_TL)
        st = s.Solve(m)
        if st == cp_model.INFEASIBLE:
            # kein Array mit H>=1 -> max H = 0 (Existenz eines CA ohne Loch separat pruefen)
            m2 = cp_model.CpModel()
            r2 = [m2.NewBoolVar('') for _ in words]
            m2.Add(sum(r2) == 9 + x)
            for i, j in itertools.combinations(range(n), 2):
                for fix in itertools.product(range(q), repeat=n - 2):
                    m2.AddBoolOr([r2[idx[w]] for w in words
                                  if tuple(w[k] for k in range(n) if k not in (i, j)) == fix])
            s2 = new_solver(0); st2 = s2.Solve(m2)
            assert st2 in (cp_model.OPTIMAL, cp_model.FEASIBLE)
            rows = ["".join(map(str, w)) for w in words if s2.Value(r2[idx[w]])]
            ver = c1_verify([tuple(map(int, t_)) for t_ in rows], q, n, x)
            B = bound_B(q, x)
            ratio = "-" if x == 0 else "0 = 0.000000"
            print('c1 x=%d INFEASIBLE(H>=1) %.1fs' % (x, s.WallTime()), file=sys.stderr, flush=True)
            out.append(f"{x} | {9+x} | 0 (OPTIMAL; H>=1 bewiesen unmoeglich) | {B} | {ratio} | holes={ver} {'OK' if ver == 0 else 'MISMATCH'}")
            arrays.append((x, rows))
            continue
        print('c1 x=%d %s %.1fs' % (x, s.StatusName(st), s.WallTime()), file=sys.stderr, flush=True)
        H = int(round(s.ObjectiveValue()))
        ub = int(s.BestObjectiveBound() + 1e-6)
        sname = s.StatusName(st) if st == cp_model.OPTIMAL else f"{s.StatusName(st)}, UB {ub}, NICHT bewiesen optimal"
        rows = ["".join(map(str, w)) for w in words if s.Value(r[idx[w]])]
        ver = c1_verify([tuple(map(int, t)) for t in rows], q, n, x)
        B = bound_B(q, x)
        ratio = "-" if x == 0 else f"{Fraction(H, q*q*x)} = {float(Fraction(H, q*q*x)):.6f}"
        out.append(f"{x} | {9+x} | {H} ({sname}) | {B} | {ratio} | holes={ver} {'OK' if ver == H else 'MISMATCH'}")
        arrays.append((x, rows))
    out.append("")
    out.append("Optimale Arrays (je ein Beispiel, Zeilen sortiert):")
    for x, rows in arrays:
        out.append(f"x={x}: " + " ".join(rows))
    return "\n".join(out) + "\n"

# ---------------- C2 ----------------
class Field:
    def __init__(self, q):
        self.q = q
        if q in (5, 7):
            self.els = list(range(q))
            self.add = lambda a, b: (a + b) % q
            self.mul = lambda a, b: (a * b) % q
            self.neg = lambda a: (-a) % q
        elif q == 9:  # GF(3)[i]/(i^2+1), Element (a,b)=a+b*i
            self.els = [(a, b) for a in range(3) for b in range(3)]
            self.add = lambda u, v: ((u[0]+v[0]) % 3, (u[1]+v[1]) % 3)
            self.mul = lambda u, v: ((u[0]*v[0]-u[1]*v[1]) % 3, (u[0]*v[1]+u[1]*v[0]) % 3)
            self.neg = lambda u: ((-u[0]) % 3, (-u[1]) % 3)
        self.zero = self.els[0]
        self.one = 1 if q != 9 else (1, 0)

def setup_geometry(q):
    F = Field(q)
    els = F.els
    g = [(F.mul(a, a), a, F.one) for a in els] + [(F.one, F.zero, F.zero)]
    n = q + 1
    pts = list(itertools.product(els, repeat=3))
    pid = {p: i for i, p in enumerate(pts)}
    def vadd(p, c, d): return tuple(F.add(p[k], F.mul(c, d[k])) for k in range(3))
    # Geraden z + F g_i
    lines = []  # lines[z][i] = Liste Punktindizes
    for z in pts:
        lines.append([[pid[vadd(z, c, g[i])] for c in els] for i in range(n)])
    # Nebenklassen von span(g_i,g_j): Klassen-ID = Normalenfunktional . z
    def sub(a, b): return F.add(a, F.neg(b))
    def cross(u, v):
        return (sub(F.mul(u[1], v[2]), F.mul(u[2], v[1])),
                sub(F.mul(u[2], v[0]), F.mul(u[0], v[2])),
                sub(F.mul(u[0], v[1]), F.mul(u[1], v[0])))
    def dot(u, v):
        s = F.zero
        for k in range(3): s = F.add(s, F.mul(u[k], v[k]))
        return s
    cosets = []  # Liste von Listen Punktindizes
    for i, j in itertools.combinations(range(n), 2):
        c = cross(g[i], g[j])
        assert c != (F.zero,) * 3
        cl = {}
        for p in pts: cl.setdefault(dot(c, p), []).append(pid[p])
        assert len(cl) == q and all(len(v) == q * q for v in cl.values())
        cosets.extend(cl.values())
    return F, g, pts, pid, lines, cosets

def solve_c2(q, y, tl, geo):
    F, g, pts, pid, lines, cosets = geo
    n = q + 1
    N = len(pts)
    z0 = pid[(F.zero,) * 3]
    # Stufe 0: existiert ueberhaupt ein blockierendes Sigma? (SB: Translation, 0 in Sigma)
    m0 = cp_model.CpModel()
    s0 = [m0.NewBoolVar('') for _ in range(N)]
    m0.Add(sum(s0) == q + y)
    m0.Add(s0[z0] == 1)
    for c in cosets: m0.AddBoolOr([s0[i] for i in c])
    sv0 = new_solver(tl / 2)
    st0 = sv0.Solve(m0)
    if st0 == cp_model.INFEASIBLE:
        return "INFEASIBLE", None, None, None
    if st0 == cp_model.UNKNOWN:
        return "UNKNOWN(Stufe 0, Existenz unentschieden)", None, None, None
    sigma0 = sorted(pts[i] for i in range(N) if sv0.Value(s0[i]))
    # Stufe A: max h unter h[0]=1 (SB: ein Loch o.B.d.A. in 0, falls h>=1)
    m = cp_model.CpModel()
    s = [m.NewBoolVar(f"s{i}") for i in range(N)]
    h = [m.NewBoolVar(f"h{i}") for i in range(N)]
    m.Add(sum(s) == q + y)
    m.Add(h[z0] == 1)
    for c in cosets: m.AddBoolOr([s[i] for i in c])
    for z in range(N):
        W = set()
        for ln in lines[z]: W.update(ln)
        for w in W: m.AddBoolOr([h[z].Not(), s[w].Not()])
        m.AddBoolOr([h[z]] + [s[w] for w in W])
    m.Maximize(sum(h))
    sv = new_solver(tl)
    st = sv.Solve(m)
    name = sv.StatusName(st)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        hv = int(round(sv.ObjectiveValue()))
        ub = int(sv.BestObjectiveBound() + 1e-6)
        sigma = sorted(pts[i] for i in range(N) if sv.Value(s[i]))
        return name, hv, ub, sigma
    if st == cp_model.INFEASIBLE:
        return "OPTIMAL (h=0; h>=1 bewiesen unmoeglich)", 0, 0, sigma0
    # UNKNOWN in Stufe A: blockierendes Sigma existiert, h>=1 weder gefunden noch ausgeschlossen
    return "FEASIBLE (h>=1 unentschieden; h=0 Sigma aus Stufe 0)", 0, -1, sigma0

def validate_q5(sigma, q, y, hexp):
    n = q + 1
    S = set(sigma)
    g = [(a * a % q, a, 1) for a in range(q)] + [(1, 0, 0)]
    U = set()
    for u in itertools.product(range(q), repeat=n):
        z = tuple(sum(u[i] * g[i][k] for i in range(n)) % q for k in range(3))
        if z in S: U.add(u)
    M = len(U)
    ok_size = (M == (q + y) * q ** (n - 3))
    ok_ca = True
    for i, j in itertools.combinations(range(n), 2):
        rest = [k for k in range(n) if k not in (i, j)]
        if len({tuple(w[k] for k in rest) for w in U}) != q ** (n - 2):
            ok_ca = False
    holes = 0
    for v in itertools.product(range(q), repeat=n):
        if v in U: continue
        bad = False
        for p in range(n):
            for a in range(q):
                if a != v[p] and v[:p] + (a,) + v[p+1:] in U:
                    bad = True; break
            if bad: break
        holes += (not bad)
    return M, ok_size, ok_ca, holes, holes == hexp * q ** (n - 3)

def part_c2(q):
    n = q + 1
    tl = {5: 60, 7: 90, 9: 120}[q]
    geo = setup_geometry(q)
    out = [f"== C2: q={q}, n={n}, Sigma in F^3 (|F|={q}), y=1..{2*q}, CP-SAT num_workers=3 seed=1 Zeitlimit {tl}s ==",
           "y | |Sigma| | Status | h_best | h_UB | h/(q^2 y) | dezimal | B2-H/q^(n-3) | Sigma"]
    res = {}
    best_ratio = None
    for y in range(1, 2 * q + 1):
        name, hv, ub, sigma = solve_c2(q, y, tl, geo)
        print('c2 q=%d y=%d %s %s' % (q, y, name, hv), file=sys.stderr, flush=True)
        Bq = Fraction(bound_B(q, y * q ** (n - 3)), q ** (n - 3))
        if hv is None:
            out.append(f"{y} | {q+y} | {name} | - | - | - | - | {Bq} | -")
            res[y] = None
            infe = globals().setdefault('_INF', set())
            if name == 'INFEASIBLE': infe.add((q, y))
            continue
        ratio = Fraction(hv, q * q * y)
        stat = name if ub in (hv, -1) else f"{name} (UB {ub})"
        out.append(f"{y} | {q+y} | {stat} | {hv} | {'?' if ub == -1 else ub} | {ratio} | {float(ratio):.6f} | {Bq} | "
                   + " ".join("".join(map(str, p)) if q <= 9 and q != 9 else str(p) for p in sigma))
        res[y] = (hv, sigma, name, ub)
        if best_ratio is None or ratio > best_ratio[0]: best_ratio = (ratio, y)
    feas = [y for y in res if res[y] is not None]
    out.append("")
    if feas:
        y0 = feas[0]
        below = [y for y in range(1, y0) if res[y] is None]
        out.append(f"Kleinstes y mit gefundenem blockierendem Sigma: y={y0}; "
                   f"Status unterhalb (y<{y0}) alle INFEASIBLE-bewiesen: {all((q, yy) in globals().get('_INF', set()) for yy in below)}")
        out.append(f"Groesstes Verhaeltnis h/(q^2 y): {best_ratio[0]} = {float(best_ratio[0]):.6f} bei y={best_ratio[1]}")
    else:
        out.append("Kein blockierendes Sigma gefunden.")
    if q == 5 and feas:
        out.append("")
        out.append("Validierung (Brute Force, plain Python, Q^6, q=5):")
        ys = [feas[0]] + [y for y in feas if y != feas[0]][2:3] + [feas[-1]]
        ys = sorted(set(ys))
        for y in ys:
            hv, sigma, name, ub = res[y]
            M, ok_size, ok_ca, holes, ok_h = validate_q5(sigma, q, y, hv)
            out.append(f"y={y}: M={M} (erwartet {(q+y)*q**3}: {ok_size}), CA(M;4,6,5)={ok_ca}, "
                       f"Loecher direkt={holes}, h*q^3={hv*q**3}: {ok_h}")
    return "\n".join(out) + "\n"

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--part"); ap.add_argument("--out")
    ap.add_argument("--assemble", nargs="+")
    a = ap.parse_args()
    if a.assemble:
        out, *blocks = a.assemble
        txt = "Exakte Suche Einzelarrays (R2-Loch), Bound B2-H: H <= -q^2 x + C(q+1,2)(q x - pi_q(x))\n\n"
        txt += "\n".join(open(b).read() for b in blocks)
        open(out, "w").write(txt)
    else:
        if a.part == "c1": txt = part_c1()
        else: txt = part_c2(int(a.part.split(":")[1]))
        open(a.out, "w").write(txt)
