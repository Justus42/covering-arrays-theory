"""Reine 1-Phantome im ebenen Modell, mit und ohne Abschlussbedingungen (Lemma A).

  python3 phantom1.py q typ [zeitlimit] [abschluss]

typ:  frobE  Spalten K = Graph(x^(p^E)),   spurS  Spalten K = Graph(Spur nach F_S),
      sq     Richtungen = alle Quadrate != 0 (q ungerade), ohne Spaltenmenge
abschluss = 1 (Standard): zusaetzlich jede Nebenklasse jeder Untergruppe mu*K, mu*K^ (bzw. bei
frobE aller V_{c,i} = Graph(c x^(s^i))) genau einmal, die Untergruppe selbst zweimal. Diese
Gleichungen folgen aus den Geradengleichungen (Lemma A); sie aendern die Loesungsmenge nicht.
Loeser: OR-Tools CP-SAT, 4 Worker. Ein gefundenes W wird ohne Loeser nachgeprueft."""
import sys, time
from ff import GF
from ortools.sat.python import cp_model

def phi_of(F, typ):
    q, p = F.q, F.p
    if typ.startswith("frob"):
        return [F.pw(x, p ** int(typ[4:])) for x in range(q)]
    if typ.startswith("spur"):
        return [F.trace(x, int(typ[4:])) for x in range(q)]
    raise ValueError(typ)

def adjoint(F, phi):
    """phi^ mit Tr(phi(x) y) = Tr(x phi^(y)) (absolute Spur)."""
    q, p, h = F.q, F.p, F.h
    tr = [F.trace(x) for x in range(q)]
    basis = [p ** i for i in range(h)]
    key = {tuple(tr[F.mul[b][z]] for b in basis): z for z in range(q)}
    return [key[tuple(tr[F.mul[phi[b]][y]] for b in basis)] for y in range(q)]

def richtungen(F, typ):
    q, mul, inv = F.q, F.mul, F.inv
    if typ == "sq":
        return sorted(set(mul[x][x] for x in range(1, q)))
    phi = phi_of(F, typ)
    return sorted({mul[phi[x]][inv[x]] for x in range(1, q)})

def untergruppen(F, typ, D):
    """Additive Untergruppen der Ordnung q, deren saemtliche Richtungen in D liegen."""
    q, mul, inv = F.q, F.mul, F.inv
    if typ == "sq":
        maps = [[F.pw(x, F.p ** i) for x in range(q)] for i in range(1, F.h)]
    elif typ.startswith("frob"):
        maps = [[F.pw(x, F.p ** i) for x in range(q)] for i in range(1, F.h)]
    else:
        phi = phi_of(F, typ); maps = [phi, adjoint(F, phi)]
    Ds = set(D); subs = set()
    for psi in maps:
        for lam in range(1, q):
            V = frozenset((x, mul[lam][psi[mul[inv[lam]][x]]]) for x in range(q))
            if all(mul[b][inv[a]] in Ds for (a, b) in V if a):
                subs.add(V)
    return sorted(subs, key=sorted)

def ist_phantom(F, W, D):
    q, mul, sub = F.q, F.mul, F.sub
    if len(W) != q + 1 or (0, 0) in W: return False
    for d in D:
        cnt = [0] * q
        for (a, b) in W: cnt[sub[b][mul[d][a]]] += 1
        if cnt[0] != 2 or any(c != 1 for c in cnt[1:]): return False
    return True

def solve(q, typ, tl=300.0, abschluss=True, workers=4):
    F = GF(q); add, mul = F.add, F.mul
    D = richtungen(F, typ)
    subs = untergruppen(F, typ, D) if abschluss else []
    m = cp_model.CpModel()
    x = {(a, b): m.NewBoolVar("") for a in range(q) for b in range(q)}
    m.Add(x[0, 0] == 0)
    ncon = 0
    for d in D:
        for c in range(q):
            m.Add(sum(x[a, add[mul[d][a]][c]] for a in range(q)) == (2 if c == 0 else 1)); ncon += 1
    for V in subs:
        Vl = sorted(V); seen = set()
        for a in range(q):
            for b in range(q):
                if (a, b) in seen: continue
                cos = [(add[a][v0], add[b][v1]) for v0, v1 in Vl]
                seen.update(cos)
                m.Add(sum(x[pt] for pt in cos) == (2 if (0, 0) in cos else 1)); ncon += 1
    m.Add(sum(x.values()) == q + 1)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = workers
    s.parameters.random_seed = 1
    t = time.time(); r = s.Solve(m); dt = time.time() - t
    W = None
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = sorted(p for p in x if s.Value(x[p]))
        assert ist_phantom(F, W, D), "Zeuge faellt in der Nachpruefung durch"
        for V in untergruppen(F, typ, D):          # Lemma A am Zeugen
            cnt = {}
            Vl = sorted(V)
            rep = {}
            for (a, b) in W:
                key = min((F.sub[a][v0], F.sub[b][v1]) for v0, v1 in Vl)
                cnt[key] = cnt.get(key, 0) + 1
            assert cnt.get((0, 0), 0) == 2 and all(v == 1 for k, v in cnt.items() if k != (0, 0)) and len(cnt) == q
    status = {cp_model.OPTIMAL: "ZEUGE", cp_model.FEASIBLE: "ZEUGE", cp_model.INFEASIBLE: "UNSAT"}.get(r, "OFFEN")
    return dict(q=q, typ=typ, D=len(D), subs=len(subs), ncon=ncon, status=status, t=dt, W=W)

if __name__ == "__main__":
    q = int(sys.argv[1]); typ = sys.argv[2]
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 300
    ab = (sys.argv[4] != "0") if len(sys.argv) > 4 else True
    r = solve(q, typ, tl, ab)
    zeit = f" t={r['t']:.0f}s" if "-t" in sys.argv else ""
    print(f"q={r['q']} typ={r['typ']} |D|={r['D']} Abschluss-Untergruppen={r['subs']} Gleichungen={r['ncon']} {r['status']}{zeit}")
    if r["W"] and "-w" in sys.argv: print("W =", r["W"])
