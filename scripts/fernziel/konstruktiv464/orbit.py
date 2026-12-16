"""KONSTRUKTIV-464 (Opus): Orbit-/Quotientenmodell fuer CA(N;4,6,4).

Zeilen sind Elemente von GF(4)^6 = GF(2)^12, kodiert als 12-Bit-Zahl:
Spalte i belegt die Bits 2i, 2i+1, Symbol = (x >> 2i) & 3, Addition = XOR.
GF(4): 0,1,2=w,3=w^2 mit w^2 = w+1.
Ein additiver Unterraum U (Liste von Ints, enthaelt 0) definiert Orbits x+U.
Ein Orbit x+U deckt in der Vierermenge I genau die Klasse pi_I(x)+pi_I(U).
"""
import itertools as it

MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
QUADS = list(it.combinations(range(6), 4))


def sym(x, i):
    return (x >> (2 * i)) & 3


def mask(I):
    m = 0
    for i in I:
        m |= 3 << (2 * i)
    return m


def span2(gens):
    """GF(2)-Spann einer Liste von Ints."""
    S = {0}
    for g in gens:
        S |= {s ^ g for s in S}
    return sorted(S)


def gf4_subspace(cols):
    """GF(4)-linearer 2-dim. Unterraum aus Generator-Spalten cols[i] = (a_i, b_i) in GF(4)^2:
    U = {(alpha*a_i + beta*b_i)_i}."""
    U = set()
    for al in range(4):
        for be in range(4):
            x = 0
            for i, (a, b) in enumerate(cols):
                x |= (MUL[al][a] ^ MUL[be][b]) << (2 * i)
            U.add(x)
    return sorted(U)


def proj_sizes(U):
    return [len({u & mask(I) for u in U}) for I in QUADS]


class Model:
    """Quotientenmodell: Variablen = Nebenklassen von U, Bedingungen = (I, Klasse)."""

    def __init__(self, U):
        self.U = list(U)
        rep = [-1] * 4096
        reps = []
        for x in range(4096):
            if rep[x] < 0:
                cid = len(reps)
                reps.append(x)
                for u in self.U:
                    rep[x ^ u] = cid
        self.coset = rep          # Zeile -> Orbit-Index
        self.reps = reps          # Orbit-Index -> Repraesentant
        self.nv = len(reps)
        cons = []                 # Liste von Listen von Orbit-Indizes
        self.cons_of = [[] for _ in range(self.nv)]
        for I in QUADS:
            m = mask(I)
            PU = {u & m for u in self.U}
            cls = {}
            for c, x in enumerate(reps):
                key = min((x & m) ^ p for p in PU)
                cls.setdefault(key, []).append(c)
            for key in sorted(cls):
                self.cons_of_append(len(cons), cls[key])
                cons.append(cls[key])
        self.cons = cons

    def cons_of_append(self, k, lst):
        for c in lst:
            self.cons_of[c].append(k)

    def expand(self, sel):
        rows = set()
        for c in sel:
            for u in self.U:
                rows.add(self.reps[c] ^ u)
        return sorted(rows)


def check_rows(rows):
    """Zaehlt fehlende Tupel ueber alle 15 Viererprojektionen."""
    miss = 0
    for I in QUADS:
        seen = {tuple(sym(r, i) for i in I) for r in rows}
        miss += 256 - len(seen)
    return miss


def write_rows(rows, path):
    with open(path, "w") as f:
        for r in rows:
            f.write(" ".join(str(sym(r, i)) for i in range(6)) + "\n")


def solve(model, budget, time_limit, seed=0, workers=4, hint=None, log=False):
    """CP-SAT: Machbarkeit 'hoechstens budget Orbits', Nullorbit fixiert."""
    from ortools.sat.python import cp_model
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{c}") for c in range(model.nv)]
    for con in model.cons:
        m.AddBoolOr([x[c] for c in con])
    m.Add(sum(x) <= budget)
    m.Add(x[model.coset[0]] == 1)
    if hint:
        for c in range(model.nv):
            m.AddHint(x[c], 1 if c in hint else 0)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = time_limit
    s.parameters.num_search_workers = workers
    s.parameters.random_seed = seed
    s.parameters.log_search_progress = log
    st = s.Solve(m)
    name = s.StatusName(st)
    sel = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel = [c for c in range(model.nv) if s.Value(x[c])]
    return name, sel, s.WallTime()


def minimize(model, time_limit, seed=0, workers=4):
    """CP-SAT: minimale Orbitzahl (fuer Positivkontrolle / Incumbents)."""
    from ortools.sat.python import cp_model
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{c}") for c in range(model.nv)]
    for con in model.cons:
        m.AddBoolOr([x[c] for c in con])
    m.Add(x[model.coset[0]] == 1)
    m.Minimize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = time_limit
    s.parameters.num_search_workers = workers
    s.parameters.random_seed = seed
    st = s.Solve(m)
    sel = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel = [c for c in range(model.nv) if s.Value(x[c])]
    return s.StatusName(st), sel, s.ObjectiveValue(), s.BestObjectiveBound(), s.WallTime()
