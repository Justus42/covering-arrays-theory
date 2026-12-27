"""(Ph_{3,3}): reines Phantom eines MRD-Codes in M_3(F_3), mit Abschlussbedingungen (Lemma A).

  python3 mrd3.py zeitlimit [stufe] [nsym]

W in M_3(F_3) ohne 0, |W| = 3^6 + 1. Grundmodell (stufe 0): jede Nebenklasse jedes V_d = {y d^T}
(d in PG(2,3)) genau einmal, V_d selbst zweimal. Aus Lemma A folgen dieselben Gleichungen fuer
  stufe 1: die Spaltenfamilie {y d^T : d} zu festem y,
  stufe 2: alle Bloecke P (x) Q (P, Q Ebenen von F_3^3): je Nebenklasse 3 Punkte, der Block selbst 4,
  nsym:    nsym Familien Sym_3 * C (C invertierbar): je Nebenklasse 27 Punkte, die Untergruppe selbst 28,
denn der Annullator besteht jeweils aus singulaeren Matrizen. Symmetriebrechung: e1 e1^T in W
(GL_3 x GL_3 ist transitiv auf den Matrizen vom Rang 1, und W enthaelt welche).
Loeser: OR-Tools CP-SAT, 4 Worker. Ein Zeuge wird gegen das Grundmodell nachgeprueft."""
import sys, time, itertools, random
from ortools.sat.python import cp_model
S = 3; H = 3; N = S ** (H * H)

def vec(i): return tuple((i // S ** k) % S for k in range(H * H))
def idx(v): return sum(c * S ** k for k, c in enumerate(v))
VEC = [vec(i) for i in range(N)]
def addv(a, b): return tuple((x + y) % S for x, y in zip(a, b))
def span(gens):
    cur = {tuple([0] * (H * H))}
    for g in gens:
        new = set()
        for c in range(S):
            gc = tuple((c * x) % S for x in g)
            for v in cur: new.add(addv(v, gc))
        cur = new
    return cur
def outer(y, d): return tuple((y[i] * d[j]) % S for i in range(H) for j in range(H))
def proj_points():
    return [v for v in itertools.product(range(S), repeat=H) if any(v) and next(x for x in v if x) == 1]
def cosets(Vset):
    Vv = list(Vset); seen = bytearray(N); out = []
    for i in range(N):
        if seen[i]: continue
        cos = [idx(addv(VEC[i], v)) for v in Vv]
        for j in cos: seen[j] = 1
        out.append(cos)
    return out

def familien(stufe, nsym, seed=1):
    P = proj_points(); E = [tuple(int(i == j) for j in range(H)) for i in range(H)]
    fam = [(span([outer(e, d) for e in E]), 1) for d in P]
    if stufe >= 1:
        fam += [(span([outer(y, e) for e in E]), 1) for y in P]
    if stufe >= 2:
        lines = []
        for a, b in itertools.combinations(P, 2):
            L = frozenset(span([tuple(a), tuple(b)]))
            if L not in lines: lines.append(L)
        def basis(L):
            Ll = sorted(v for v in L if any(v)); b1 = Ll[0]
            return b1, next(v for v in Ll if v not in span([b1]))
        for LP in lines:
            for LQ in lines:
                p1, p2 = basis(LP); q1, q2 = basis(LQ)
                fam.append((span([outer(p, q) for p in (p1, p2) for q in (q1, q2)]), S))
    if nsym:
        rnd = random.Random(seed)
        sym = [outer(E[i], E[j]) if i == j else addv(outer(E[i], E[j]), outer(E[j], E[i]))
               for i in range(H) for j in range(i, H)]
        def matmul(A, B):
            return tuple(sum(A[i * H + k] * B[k * H + j] for k in range(H)) % S for i in range(H) for j in range(H))
        def det(A):
            a, b, c, d, e, f, g, h, i = A
            return (a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)) % S
        Cs = [(1, 0, 0, 0, 1, 0, 0, 0, 1)]
        while len(Cs) < nsym:
            C = tuple(rnd.randrange(S) for _ in range(H * H))
            if det(C): Cs.append(C)
        fam += [(span([matmul(g, C) for g in sym]), S ** 3) for C in Cs]
    return fam

def main(tl, stufe, nsym):
    fam = familien(stufe, nsym)
    E0 = tuple(int(i == 0) for i in range(H))
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in range(N)]
    m.Add(x[0] == 0); m.Add(x[idx(outer(E0, E0))] == 1)
    ncon = 0
    for Vset, soll in fam:
        for cos in cosets(Vset):
            m.Add(sum(x[j] for j in cos) == soll + (1 if 0 in cos else 0)); ncon += 1
    m.Add(sum(x) == S ** (H * (H - 1)) + 1)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    s.parameters.random_seed = 1
    t = time.time(); r = s.Solve(m); dt = time.time() - t
    status = {cp_model.OPTIMAL: "ZEUGE", cp_model.FEASIBLE: "ZEUGE", cp_model.INFEASIBLE: "UNSAT"}.get(r, "OFFEN")
    if status == "ZEUGE":
        W = {i for i in range(N) if s.Value(x[i])}
        for Vset, soll in familien(0, 0):
            for cos in cosets(Vset):
                assert sum(1 for j in cos if j in W) == soll + (1 if 0 in cos else 0)
        print("W =", sorted(W))
    zeit = f" t={dt:.0f}s Konflikte={s.NumConflicts()}" if "-t" in sys.argv else ""
    print(f"(Ph_3,3) stufe={stufe} nsym={nsym}: Familien={len(fam)} Gleichungen={ncon} {status}{zeit}", flush=True)

if __name__ == "__main__":
    a = [z for z in sys.argv[1:] if not z.startswith("-")]
    main(float(a[0]), int(a[1]) if len(a) > 1 else 2, int(a[2]) if len(a) > 2 else 0)
