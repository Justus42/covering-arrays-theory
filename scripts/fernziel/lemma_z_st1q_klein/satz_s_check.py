"""Satz S volldimensional an kleinen Faellen.

(a) min_rho: kleinstes rho = |C0 \\ T| ueber alle Schichten T in [q]^n mit |T| = Q + c und C0 nicht in T
    (SAT, glucose4, aufsteigend j = |R| mit Zeitgrenze je j; Modell: R = entfernte Codewoerter, E = hinzugefuegte Nichtcodewoerter, jede Flaeche durch
    ein Wort von R braucht ein Wort von E, |E| <= |R| + c; weitere Woerter sind frei auffuellbar).
    Vergleich mit der Schranke ceil(rho_plus) aus schranken.py.
(b) pruefe: an zufaellig gierig gebauten Schichten T = (C0 \\ R) + E die Zwischenungleichungen
    Lemma A', Lemma W, Sum a_r <= |E|, (S1)-Zaehlung, (S2*)-Zaehlung (keine Schranke, sondern die Zaehlungen selbst).
(c) achsenstern: T = (C0 \\ {r}) + {r + lambda_i e_i : i in A}, |A| = n-1, n: Schicht, geradeneinfach,
    rho = 1, c = |A| - 1, M (networkx), tau (CP-SAT), fern (enthaelt kein exaktes OA <=> tau > c).
Aufruf: satz_s_check.py min_rho q n c ref [zeit] [jmax] | pruefe q n ref anzahl saat | achsenstern q n ref
ref: lin | cstern (nur q = 9).
"""
import sys, random, time
from math import comb
from ortools.sat.python import cp_model
import networkx as nx
import geo
from schranken import rho_plus


def ref_code(q, n, ref):
    if ref == 'lin':
        return geo.lin(q, n)
    assert ref == 'cstern' and q == 9
    return geo.cstern(n)


def _sat_rho(q, n, c, C0, j, r0, zeit, solver='glucose4'):
    """Gibt es T mit C0 \\ T = R, |R| = j, r0 in R, |T \\ C0| <= j + c?  (SAT, Zeitgrenze per Unterbrechung)"""
    from pysat.formula import IDPool
    from pysat.card import CardEnc, EncType
    from pysat.solvers import Solver
    import threading
    Cset = set(C0)
    pool = IDPool()
    y = {r: pool.id(('y', r)) for r in C0}
    z = {}
    cls = []
    for r in C0:
        for f in geo.faces_of(r, n):
            lits = []
            for x in geo.face_members(f, q):
                if x not in Cset:
                    if x not in z:
                        z[x] = pool.id(('z', x))
                    lits.append(z[x])
            cls.append([-y[r]] + lits)
    if r0 is not None:
        cls.append([y[r0]])
    cls += CardEnc.equals(lits=list(y.values()), bound=j, vpool=pool, encoding=EncType.seqcounter).clauses
    cls += CardEnc.atmost(lits=list(z.values()), bound=j + c, vpool=pool, encoding=EncType.seqcounter).clauses
    with Solver(name=solver, bootstrap_with=cls, use_timer=True) as s:
        t = threading.Timer(zeit, lambda: s.interrupt()); t.start()
        r = s.solve_limited(expect_interrupt=True)
        t.cancel()
        if r is True:
            mod = set(v for v in s.get_model() if v > 0)
            R = [r_ for r_ in C0 if y[r_] in mod]; E = [x for x in z if z[x] in mod]
            T = (Cset - set(R)) | set(E)
            assert geo.is_layer(T, q, n) and len(R) == j and len(E) <= j + c
            return True, s.time()
        return r, s.time()


def min_rho(q, n, c, ref, zeit=60.0, jmax=None):
    """Aufsteigend j = 1, 2, ...: UNSAT bis zur ersten erfuellbaren Instanz (Zeuge ohne Loeser geprueft).
    lin: r0 = erstes Codewort (Translationen um Codewoerter wirken transitiv auf C0).
    cstern: kein r0 fixiert (keine Transitivitaet benutzt)."""
    C0 = ref_code(q, n, ref)
    r0 = C0[0] if ref == 'lin' else None
    rp = rho_plus(n, c)[2]
    tag = f"q={q} n={n} c={c} ref={ref}: Schranke ceil(rho_plus)={rp}"
    res = []
    for j in range(1, (jmax or 4 * rp + 8) + 1):
        r, dt = _sat_rho(q, n, c, C0, j, r0, zeit)
        res.append(f"{j}:{'SAT' if r is True else ('UNSAT' if r is False else 'offen')}")
        if r is True:
            break
    print(f"{tag}; " + ' '.join(res))


def pruefe(q, n, ref, anzahl, saat):
    """Zaehlungen aus Lemma A', Lemma W an gierig gebauten Schichten."""
    rnd = random.Random(saat)
    C0 = ref_code(q, n, ref); Cset = set(C0)
    words = [geo.dec(w, q, n) for w in range(q ** n)]
    non = [x for x in words if x not in Cset]
    # Schatten: Flaeche -> Codewort
    sh = {}
    for r in C0:
        for f in geo.faces_of(r, n):
            sh[f] = r
    P = comb(n, 2)
    worst = None
    for it in range(anzahl):
        rho = min(rnd.choice([1, 2, 3, 5, 8, 13, 21, 40]), len(C0))
        R = set(rnd.sample(C0, rho))
        # gierig: Loecher (Flaechen durch R) mit Nichtcodewoertern ueberdecken
        holes = {f for r in R for f in geo.faces_of(r, n)}
        E = set()
        cand = [x for x in non]
        rnd.shuffle(cand)
        while holes:
            f = rnd.choice(sorted(holes, key=str))
            best = max((x for x in geo.face_members(f, q) if x not in Cset),
                       key=lambda x: (sum(g in holes for g in geo.faces_of(x, n)), rnd.random()))
            E.add(best)
            for g in geo.faces_of(best, n):
                holes.discard(g)
        T = (Cset - R) | E
        assert geo.is_layer(T, q, n)
        c = len(T) - q ** (n - 2)
        # Lemma A': hoechstens ein Codewort im Abstand 1; Schattenzahl
        for e in E:
            d1 = [r for r in set(sh[f] for f in geo.faces_of(e, n)) if geo.dist(e, r) == 1]
            assert len(d1) <= 1
            nsh = len(set(sh[f] for f in geo.faces_of(e, n)))
            assert nsh == (1 + comb(n - 1, 2) if d1 else P)
        # Lemma W
        sum_a = 0; sum_w = 0
        for r in R:
            A = {i for i in range(n) for e in E if geo.dist(e, r) == 1 and e[i] != r[i]}
            W = [e for e in E if geo.dist(e, r) <= 2]
            assert len(W) >= len(A) + comb(n - len(A), 2)
            sum_a += len(A); sum_w += len(W)
        assert sum_a <= len(E)
        u = sum(sum(1 for r in R if geo.dist(e, r) <= 2) for e in E)
        assert u == sum_w and u <= len(E) * min(len(R), P)
        # (S1)-Zaehlung
        s1cnt = sum(sum(1 for f in geo.faces_of(e, n) if sh[f] in R) for e in E)
        assert s1cnt >= len(R) * P and s1cnt <= len(E) * (n - 2 + len(R))
        worst = c if worst is None else min(worst, c)
    print(f"pruefe q={q} n={n} ref={ref}: {anzahl} gierige Schichten, alle Zaehlungen (Lemma A', Lemma W, S1, S2*) ok; kleinstes c = {worst}")


def achsenstern(q, n, ref, A_size):
    C0 = ref_code(q, n, ref); Cset = set(C0)
    r = C0[len(C0) // 3]
    new = []
    for i in range(A_size):
        x = list(r); x[i] = (x[i] + 1) % q; new.append(tuple(x))
    T = (Cset - {r}) | set(new)
    c = len(T) - q ** (n - 2)
    lay = geo.is_layer(T, q, n)
    gerade = all(geo.dist(a, b) != 1 for a in new for b in T if a != b)
    # Konfliktgraph (Abstand <= 2); C0 \ {r} ist konfliktfrei, Kanten gehen nur an neue Woerter
    G = nx.Graph()
    for a in new:
        for b in T:
            if a != b and geo.dist(a, b) <= 2:
                G.add_edge(a, b)
    Msz = len(nx.max_weight_matching(G, maxcardinality=True))
    # tau exakt (CP-SAT auf dem Konfliktgraphen)
    m = cp_model.CpModel(); v = {x: m.NewBoolVar('') for x in G.nodes}
    for a, b in G.edges:
        m.AddBoolOr([v[a], v[b]])
    m.Minimize(sum(v.values()))
    s = cp_model.CpSolver(); s.parameters.num_workers = 4; st = s.Solve(m)
    assert st == cp_model.OPTIMAL
    tau = round(s.ObjectiveValue())
    print(f"Achsenstern q={q} n={n} ref={ref} |A|={A_size}: Schicht={lay}, geradeneinfach={gerade}, "
          f"rho=1, c={c}, M={Msz}, tau={tau}, fern={tau > c}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == 'min_rho':
        min_rho(int(a[1]), int(a[2]), int(a[3]), a[4], float(a[5]) if len(a) > 5 else 600.0, int(a[6]) if len(a) > 6 else None)
    elif a[0] == 'pruefe':
        pruefe(int(a[1]), int(a[2]), a[3], int(a[4]), int(a[5]))
    elif a[0] == 'achsenstern':
        q, n = int(a[1]), int(a[2])
        for A_size in (n - 1, n):
            achsenstern(q, n, a[3], A_size)
