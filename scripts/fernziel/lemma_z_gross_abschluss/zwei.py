"""Ueberschuss 2 im ebenen Modell, Richtungen = alle Quadrate != 0 (q ungerade).

  python3 zwei.py disk q         alle Polynome Delta(X) vom Grad <= 2 mit Delta(d) in Quadrate u {0} fuer alle Quadrate d
  python3 zwei.py zentren q [tl] reine Zwei-Zentren-Phantome: Zentren 0 und p2, beide nicht in W
  python3 zwei.py hyperbel q [tl] Huellkurve xy = -1: Tangenten (c^2 = 4d) tragen zwei Punkte, sonst einer
  python3 zwei.py ganz q         Satz H3: Sollzahl 3*N/q der Punkte je Nebenklasse von V_{c,1} im Hyperbelfall
                                 (Lemma A), exakt als Bruch; nicht ganz = Widerspruch (q = 3^h)
Bei 'zentren' kommen in Charakteristik 3 die Gleichungen des Zusatzes zu Lemma T dazu (Schalter -ohne
laesst sie weg): jede Nebenklasse von V_{c,i} = Graph(c x^(3^i)) traegt 1 + (Zahl der Zentren darin) Punkte.
Loeser: OR-Tools CP-SAT. Ein Zeuge wird ohne Loeser nachgeprueft."""
import sys, time
from ff import GF
from ortools.sat.python import cp_model

def quadrate(F):
    return sorted(set(F.mul[x][x] for x in range(1, F.q)))

def disk(q):
    F = GF(q); add, mul = F.add, F.mul
    sq = quadrate(F); ok = set(sq) | {0}
    typen = {}
    for u in range(q):
        for v in range(q):
            for w in range(q):
                if all(add[add[mul[u][mul[d][d]]][mul[v][d]]][w] in ok for d in sq):
                    if u == 0 and v == 0: t = "konstant (Quadrat oder 0)"
                    elif u == 0 and w == 0: t = "gamma*X"
                    elif u == 0: t = "linear, Nullstelle != 0"
                    else:
                        dis = F.sub[mul[v][v]][mul[mul[add[add[1][1]][add[1][1]]][u]][w]]   # v^2 - 4uw
                        t = "gamma*(X-a)^2" if dis == 0 else "quadratisch, zwei Nullstellen"
                    typen[t] = typen.get(t, 0) + 1
    print(f"q={q}: Delta mit Quadratwerten auf allen Quadraten:", dict(sorted(typen.items())))

def modell(F, soll, groesse, verboten=(), zentren=None):
    q = F.q; add, mul = F.add, F.mul
    m = cp_model.CpModel()
    x = {(a, b): m.NewBoolVar("") for a in range(q) for b in range(q)}
    for p in verboten: m.Add(x[p] == 0)
    for (d, c), v in soll.items():
        m.Add(sum(x[a, add[mul[d][a]][c]] for a in range(q)) == v)
    m.Add(sum(x.values()) == groesse)
    if zentren and F.p == 3:
        for i in range(1, F.h):
            for c in quadrate(F):
                Vl = [(a, mul[c][F.pw(a, 3 ** i)]) for a in range(q)]
                seen = set()
                for a0 in range(q):
                    for b0 in range(q):
                        if (a0, b0) in seen: continue
                        cos = [(add[a0][va], add[b0][vb]) for (va, vb) in Vl]
                        seen.update(cos); cs = set(cos)
                        m.Add(sum(x[pt] for pt in cos) == 1 + sum(1 for z in zentren if z in cs))
    return m, x

def loese(F, soll, groesse, verboten, tl, zentren=None):
    m, x = modell(F, soll, groesse, verboten, zentren)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    s.parameters.random_seed = 1
    t = time.time(); r = s.Solve(m); dt = time.time() - t
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = sorted(p for p in x if s.Value(x[p]))
        for (d, c), v in soll.items():
            assert sum(1 for (a, b) in W if F.sub[b][F.mul[d][a]] == c) == v
        return "ZEUGE", dt, W
    return ("UNSAT" if r == cp_model.INFEASIBLE else "OFFEN"), dt, None

def zentren(q, tl):
    F = GF(q); mul, sub = F.mul, F.sub
    sq = quadrate(F); ns = next(t for t in range(1, q) if t not in set(sq))
    faelle = [(1, 0), (0, 1), (1, 1), (1, ns)]        # p2 bis auf (x, y) -> (ax, by), b/a Quadrat
    for p2 in faelle:
        soll = {(d, c): 1 for d in sq for c in range(q)}
        for d in sq:
            soll[d, 0] += 1; soll[d, sub[p2[1]][mul[d][p2[0]]]] += 1
        st, dt, W = loese(F, soll, q + 2, [(0, 0), p2], tl, None if "-ohne" in sys.argv else [(0, 0), p2])
        print(f"q={q} Zentren (0,0), {p2}: {st}" + (f" t={dt:.0f}s" if "-t" in sys.argv else ""), flush=True)
        if W and "-w" in sys.argv: print("W =", W)

def hyperbel(q, tl):
    F = GF(q); add, mul = F.add, F.mul
    sq = quadrate(F); four = add[add[1][1]][add[1][1]]
    soll = {(d, c): (2 if mul[c][c] == mul[four][d] else 1) for d in sq for c in range(q)}
    st, dt, W = loese(F, soll, q + 2, [], tl)
    print(f"q={q} Hyperbel xy = -1, {sum(v == 2 for v in soll.values())} Tangenten: {st}" + (f" t={dt:.0f}s" if "-t" in sys.argv else ""), flush=True)
    if W and "-w" in sys.argv: print("W =", W)

def ganz(q):
    """Hyperbelfall: nach Lemma A muesste |W n (v + V_{c,1})| = 1 + (3 S(v) - 2(n-1))/q sein, S(v) die Zahl der
    Tangenten (Steigung d, Achsenabschnitte +-2 sqrt(d)) in v + V + l_d. Gezaehlt wird direkt."""
    from fractions import Fraction
    from collections import Counter
    F = GF(q); add, mul, sub = F.add, F.mul, F.sub
    assert F.p == 3
    sq = quadrate(F); two = add[1][1]; n = (q - 1) // 2
    tang = {d: {mul[two][e] for e in range(1, q) if mul[e][e] == d} for d in sq}
    werte = Counter()
    for c in sq:
        Vl = [(a, mul[c][F.pw(a, 3)]) for a in range(q)]
        seen = set()
        for a0 in range(q):
            for b0 in range(q):
                if (a0, b0) in seen: continue
                cos = [(add[a0][va], add[b0][vb]) for (va, vb) in Vl]
                seen.update(cos)
                S = sum(len(tang[d] & {sub[y][mul[d][x]] for (x, y) in cos}) for d in sq)
                werte[1 + Fraction(3 * S - 2 * (n - 1), q)] += 1
    nicht = sum(v for k, v in werte.items() if k.denominator != 1)
    print(f"q={q}: Sollzahlen je Nebenklasse von V_(c,1), alle c: " +
          ", ".join(f"{k}: {v}" for k, v in sorted(werte.items())) + f"; nicht ganz: {nicht} von {sum(werte.values())}")

if __name__ == "__main__":
    was = sys.argv[1]; q = int(sys.argv[2])
    tl = float(sys.argv[3]) if len(sys.argv) > 3 and not sys.argv[3].startswith("-") else 300
    {"disk": lambda: disk(q), "zentren": lambda: zentren(q, tl), "hyperbel": lambda: hyperbel(q, tl),
     "ganz": lambda: ganz(q)}[was]()
