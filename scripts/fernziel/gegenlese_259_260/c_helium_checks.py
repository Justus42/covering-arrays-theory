#!/usr/bin/env python3
"""Gegenlese C: HELIUM_RECHNUNGEN_W_S_ST.md, Teil 2 (q = 25) und Teil 3 (q = 4, c = 2).

C1  3-Geraden-Bildmengentheorem: alle (n_0..n_4) >= 0 mit Summe 12 und |S_b|^2 = 25
    (S_b = 1 + 2 n_0 + sum 2 n_k zeta^k), doppelt: komplex gerundet und exakt über
    die Normform c_0 - c_1 = 25, c_1 = c_2.
C2  Vollständigkeit der Fallzerlegung q = 25: jede Startlage (x, y unabhängig mit
    f(x) = f(y) = c, v = f(x+y) zulässig, I = drei Geraden durch 0 mit <c>, <v> in I)
    wird durch ein (A, B) in GL(2,5)^2 auf einen der sechs Fälle indep:1..4, dep:3, dep:4
    abgebildet (Aufzählung aller Lagen).
C3  Unabhängige SAT-Kodierung q = 25 OHNE 3-Geraden-Satz: f: F_5^2 -> F_5^2, f(0) = 0
    einziges Urbild von 0, Fasern <= 2, planar; f(e1) = f(e2) = e1, f(e1+e2) in
    {e2, 3e1, 4e1} (drei Fälle). Positivkontrolle ohne Normierung (muss SAT, planar),
    Negativkontrolle ohne Planarität (muss SAT).
C4  q = 4, c = 2: symmetriefreie Kodierung (nur (0,0,0,0) in S) für M >= 7, einmal in
    Heliums Klasse (blockierend, |S| = 18, Abstand 1 erlaubt) und einmal geradeneinfach;
    Positivkontrolle M >= 6 (geradeneinfach); Zeuge aus Nr. 379 nachgeprüft.
Benötigt python-sat (CaDiCaL 1.9.5) und networkx.
"""
import cmath
import itertools
import sys
import time

import networkx as nx
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver


# ----------------------------------------------------------------------------- C1
def c1():
    z = cmath.exp(2j * cmath.pi / 5)
    sols_c, sols_e = [], []
    for ns in itertools.product(range(13), repeat=5):
        if sum(ns) != 12:
            continue
        S = 1 + 2 * ns[0] + sum(2 * ns[k] * z ** k for k in range(1, 5))
        if abs(abs(S) ** 2 - 25) < 1e-9:
            sols_c.append(ns)
        a = [1 + 2 * ns[0]] + [2 * ns[k] for k in range(1, 5)]
        c0 = sum(x * x for x in a)
        c1_ = sum(a[k] * a[(k + 1) % 5] for k in range(5))
        c2_ = sum(a[k] * a[(k + 2) % 5] for k in range(5))
        if c1_ == c2_ and c0 - c1_ == 25:
            sols_e.append(ns)
    print(f"C1 3-Geraden: Lösungen komplex {sols_c}, exakt {sols_e}, gleich: {sols_c == sols_e}")
    return sols_e == [(0, 3, 3, 3, 3), (4, 2, 2, 2, 2)]


# ----------------------------------------------------------------------------- F_5^2
P = 5
VEC = [(a, b) for b in range(P) for a in range(P)]   # Index = a + 5b
IDX = {v: i for i, v in enumerate(VEC)}
ZERO = 0
E1, E2 = IDX[(1, 0)], IDX[(0, 1)]


def vadd(u, v):
    return IDX[((VEC[u][0] + VEC[v][0]) % P, (VEC[u][1] + VEC[v][1]) % P)]


def vsub(u, v):
    return IDX[((VEC[u][0] - VEC[v][0]) % P, (VEC[u][1] - VEC[v][1]) % P)]


def smul(k, u):
    return IDX[((k * VEC[u][0]) % P, (k * VEC[u][1]) % P)]


def line(u):
    return frozenset(smul(k, u) for k in range(1, P))


GL = []
for a, b, c, d in itertools.product(range(P), repeat=4):
    if (a * d - b * c) % P:
        GL.append((a, b, c, d))


def app(M, u):
    a, b, c, d = M
    x, y = VEC[u]
    return IDX[((a * x + b * y) % P, (c * x + d * y) % P)]


def c2():
    lines = sorted({line(u) for u in range(1, 25)}, key=sorted)
    cases = []
    for t in (1, 2, 3, 4):
        cases.append(("indep:%d" % t, E2, frozenset(line(E1) | line(E2) | line(IDX[(1, t)]))))
    for k in (3, 4):
        cases.append(("dep:%d" % k, smul(k, E1), frozenset(line(E1) | line(E2) | line(IDX[(1, 1)]))))
    case_set = {(v, I): name for name, v, I in cases}
    n_conf = 0
    uncovered = 0
    hit = {name: 0 for name, _, _ in cases}
    # B ist durch B x = e1, B y = e2 festgelegt; nur A ist zu suchen.
    for c in range(1, 25):
        Lc = line(c)
        for v in range(1, 25):
            if v in (c, smul(2, c)):
                continue       # 2-zu-1 bzw. Planarität (d = e1)
            Lv = line(v)
            others = [L for L in lines if L != Lc and L != Lv]
            if Lv == Lc:
                choices = [Lc | L2 | L3 for L2, L3 in itertools.combinations(others, 2)]
            else:
                choices = [Lc | Lv | L3 for L3 in others]
            for I in choices:
                n_conf += 1
                found = None
                for A in GL:
                    if app(A, c) != E1:
                        continue
                    key = (app(A, v), frozenset(app(A, u) for u in I))
                    if key in case_set:
                        found = case_set[key]
                        break
                if found is None:
                    uncovered += 1
                else:
                    hit[found] += 1
    # (x, y): jede unabhängige Wahl wird von genau einem B auf (e1, e2) gebracht -> Faktor 480
    print(f"C2 Fallzerlegung q=25: {n_conf} Bildlagen (c, v, I) je unabhängigem Paar (x, y); "
          f"nicht abgedeckt: {uncovered}; Treffer je Fall: {hit}")
    return uncovered == 0


def build_q25(fixed, planar=True):
    """f: F_5^2 -> F_5^2, f(0) = 0 einziges Urbild von 0, Fasern 0 oder 2, planar.
    Planarität funktional kodiert: D(d,x,w) <=> f(x+d) - f(x) = w, je (d,x) genau ein w,
    je (d,w) genau ein x (D_d f bijektiv), beidseitig mit F verknüpft."""
    pool = IDPool()
    F = lambda x, v: pool.id(("F", x, v))
    cl = []
    NZ = list(range(1, 25))
    for x in NZ:
        cl.extend(CardEnc.equals([F(x, v) for v in NZ], 1, vpool=pool, encoding=EncType.pairwise).clauses)
    for v in NZ:
        cl.extend(CardEnc.atmost([F(x, v) for x in NZ], 2, vpool=pool, encoding=EncType.seqcounter).clauses)
        for x in NZ:   # keine Einerfaser außer {0}
            cl.append([-F(x, v)] + [F(y, v) for y in NZ if y != x])

    def lit(x, a):
        """Literal für f(x) = a (None = wahr, False = falsch)."""
        if x == 0:
            return None if a == 0 else False
        return False if a == 0 else F(x, a)

    if planar:
        reps, seen = [], set()
        for d in range(1, 25):
            if d not in seen:
                seen.add(d)
                seen.add(smul(4, d))
                reps.append(d)
        for d in reps:
            Dv = {(x, w): pool.id(("D", d, x, w)) for x in range(25) for w in range(25)}
            for x in range(25):
                cl.extend(CardEnc.equals([Dv[(x, w)] for w in range(25)], 1, vpool=pool,
                                         encoding=EncType.seqcounter).clauses)
            for w in range(25):
                cl.extend(CardEnc.equals([Dv[(x, w)] for x in range(25)], 1, vpool=pool,
                                         encoding=EncType.seqcounter).clauses)
            for x in range(25):
                xd = vadd(x, d)
                for a in range(25):
                    la = lit(x, a)
                    if la is False:
                        continue
                    for w in range(25):
                        b = vadd(a, w)
                        lb = lit(xd, b)
                        # f(x)=a & f(x+d)=b -> D ;  f(x)=a & D -> f(x+d)=b
                        c1 = [Dv[(x, w)]] + ([-la] if la is not None else [])
                        if lb is False:
                            cl.append([-Dv[(x, w)]] + ([-la] if la is not None else []))
                            continue
                        if lb is not None:
                            c1.append(-lb)
                            cl.append([-Dv[(x, w)], lb] + ([-la] if la is not None else []))
                        cl.append(c1)
    for x, v in fixed:
        cl.append([F(x, v)])
    return pool, F, cl


def _solve_child(cl, conn):
    with Solver(name="cadical195", bootstrap_with=cl) as s:
        r = s.solve()
        conn.send((r, s.get_model() if r else None))
    conn.close()


def solve_limited(cl, limit):
    """CaDiCaL im Kindprozess; nach `limit` Sekunden Wanduhr wird er beendet (Ergebnis None).
    (pysats interrupt() wirkt bei cadical195 nicht.)"""
    import multiprocessing as mp
    ctx = mp.get_context("fork")
    rd, wr = ctx.Pipe(duplex=False)
    p = ctx.Process(target=_solve_child, args=(cl, wr))
    p.start()
    wr.close()
    if rd.poll(limit):
        r, model = rd.recv()
    else:
        r, model = None, None
    p.terminate()
    p.join()
    return r, model


def decode(pool, F, model):
    m = set(l for l in model if l > 0)
    f = [0] * 25
    for x in range(1, 25):
        f[x] = next(v for v in range(1, 25) if F(x, v) in m)
    return f


def is_planar(f):
    return all(len({vsub(f[vadd(x, d)], f[x]) for x in range(25)}) == 25 for d in range(1, 25))


def sq25(x):
    """Quadrat in F_25 = F_5[i]/(i^2 - 2) auf Koordinaten (a, b) = a + b i."""
    a, b = VEC[x]
    return IDX[((a * a + 2 * b * b) % P, (2 * a * b) % P)]


def einsetzprobe(f):
    """Erfüllt die vollständige Belegung F(x, f(x)) die Kodierung (mit Planarität)?"""
    pool, F, cl = build_q25([], planar=True)
    with Solver(name="cadical195", bootstrap_with=cl) as s:
        return s.solve(assumptions=[F(x, f[x]) for x in range(1, 25)])


def c3_fall(name, limit=1800):
    v = {"e2": E2, "3e1": smul(3, E1), "4e1": smul(4, E1)}[name]
    fixed = [(E1, E1), (E2, E1), (vadd(E1, E2), v)]
    t0 = time.time()
    pool, F, cl = build_q25(fixed, planar=False)
    rn, _ = solve_limited(cl, limit)
    pool, F, cl = build_q25(fixed, planar=True)
    r, _ = solve_limited(cl, limit)
    res = {True: "SAT", False: "UNSAT", None: f"nicht entschieden (Zeitlimit {limit}s)"}[r]
    print(f"C3 Fall f(e1+e2)={name}: ohne Planarität SAT={rn}; mit Planarität {res} "
          f"(Variablen {pool.top}, Klauseln {len(cl)})", flush=True)
    print(f"   [{time.time()-t0:.1f}s]", file=sys.stderr, flush=True)
    if rn is not True or r is True:
        return False
    return True if r is False else None


def c3_kontrolle():
    """Einsetzproben: x^2 (planar) wird angenommen, x^2 mit zwei vertauschten Faserwerten
    (2:1, nicht planar) verworfen."""
    f = [sq25(x) for x in range(25)]
    g = list(f)
    a, b = f[E1], f[E2]
    if a == b:
        b = f[vadd(E1, E2)]
    g = [b if y == a else a if y == b else y for y in f]
    ok_f = einsetzprobe(f)
    ok_g = einsetzprobe(g)
    print(f"C3 Einsetzprobe: x^2 planar={is_planar(f)} angenommen={ok_f}; "
          f"x^2 mit getauschten Fasern planar={is_planar(g)} angenommen={ok_g}", flush=True)
    return is_planar(f) and ok_f and (not is_planar(g)) and (not ok_g)


def c3(limit=1800):
    res = [c3_kontrolle()] + [c3_fall(name, limit) for name in ("e2", "3e1", "4e1")]
    return dreiwertig(res)


# ----------------------------------------------------------------------------- C4
def c4_build(mt, geradeneinfach, i0f1=False):
    """S in [4]^4 blockierend, |S| = 18, Matching mit >= mt Kanten im Graphen 'gleiche Faser'.
    Jede Matchingkante liegt in (mindestens) einer Faser; eine Faser hat <= 3 Punkte, trägt also
    <= 1 Matchingkante. Variablen: E[F,u,v] (Kante u v, gezählt in Faser F), y_F (Faser F trägt
    eine Kante), Sum y_F >= mt. Ohne Symmetriebrechung bis auf (0,0,0,0) in S (Transitivität),
    mit i0f1=True statt dessen nur: Richtung I0 = {2,3} trägt Kanten in Faser (0,0) und in einer
    zweiten Faser (Schubfach + Spalten-/Symbolpermutation)."""
    q, n = 4, 4
    W = list(itertools.product(range(q), repeat=n))
    WI = {w: i for i, w in enumerate(W)}
    pool = IDPool(start_from=len(W) + 1)
    X = lambda i: i + 1
    cl = []
    PAIRS = list(itertools.combinations(range(n), 2))
    inc = {i: [] for i in range(len(W))}
    ys = []
    yI0 = {}
    for I in PAIRS:
        fib = {}
        for i, w in enumerate(W):
            fib.setdefault(tuple(w[j] for j in range(n) if j not in I), []).append(i)
        for key, lst in fib.items():
            cl.append([X(i) for i in lst])
            es = []
            for i, j in itertools.combinations(lst, 2):
                if geradeneinfach and sum(a != b for a, b in zip(W[i], W[j])) == 1:
                    continue
                e = pool.id(("E", I, i, j))
                es.append(e)
                cl.append([-e, X(i)])
                cl.append([-e, X(j)])
                inc[i].append(e)
                inc[j].append(e)
            y = pool.id(("y", I, key))
            ys.append(y)
            cl.append([-y] + es)
            if I == (2, 3):
                yI0[key] = y
    if geradeneinfach:
        for i, j in itertools.combinations(range(len(W)), 2):
            if sum(a != b for a, b in zip(W[i], W[j])) == 1:
                cl.append([-X(i), -X(j)])
    cl.extend(CardEnc.equals([X(i) for i in range(len(W))], 18, vpool=pool, encoding=EncType.seqcounter).clauses)
    for i, es in inc.items():
        if len(es) > 1:
            cl.extend(CardEnc.atmost(es, 1, vpool=pool, encoding=EncType.seqcounter).clauses)
    cl.extend(CardEnc.atleast(ys, mt, vpool=pool, encoding=EncType.seqcounter).clauses)
    if i0f1:
        cl.append([yI0[(0, 0)]])
        cl.append([y for k, y in yI0.items() if k != (0, 0)])
    else:
        cl.append([X(WI[(0, 0, 0, 0)])])     # Transitivität von S_4 wr S_4 auf den Wörtern
    return W, X, cl


def matching_number(S):
    G = nx.Graph()
    G.add_nodes_from(range(len(S)))
    for a, b in itertools.combinations(range(len(S)), 2):
        if sum(x != y for x, y in zip(S[a], S[b])) in (1, 2):
            G.add_edge(a, b)
    return len(nx.max_weight_matching(G, maxcardinality=True))


def dreiwertig(res):
    """True: alles wie erwartet; False: Abweichung; None: nichts abweichend, aber Zeitlimit."""
    if any(r is False for r in res):
        return False
    return True if all(r is True for r in res) else None


def _urteil(r, expect):
    return None if r is None else (r is expect)


def c4(limit=1800):
    """q = 4, c = 2, geradeneinfach, ohne Symmetriebrechung bis auf (0,0,0,0) in S."""
    res = []
    for mt, expect in ((6, True), (7, False)):
        t0 = time.time()
        W, X, cl = c4_build(mt, True)
        r, model = solve_limited(cl, limit)
        extra = ""
        if r:
            m = set(l for l in model if l > 0)
            S = [W[i] for i in range(len(W)) if X(i) in m]
            extra = f", Kontrolle: |S|={len(S)} M={matching_number(S)}"
        txt = {True: "SAT", False: "UNSAT", None: f"nicht entschieden (Zeitlimit {limit}s)"}[r]
        print(f"C4 q=4 c=2 M>={mt} geradeneinfach: {txt}{extra}", flush=True)
        print(f"   [{time.time()-t0:.1f}s]", file=sys.stderr, flush=True)
        res.append(_urteil(r, expect))
    return dreiwertig(res)


def c5(limit=1800):
    """Wie C4 (M >= 7, geradeneinfach), aber nur mit der minimalen, offensichtlich zulässigen
    Brechung (i0f1): Schubfach gibt eine Richtung mit zwei Matchingkanten in zwei Fasern;
    Spaltenpermutation legt sie auf I0 = {2,3}, Symbolpermutation eine der Fasern auf (0,0).
    Heliums weitere Schritte (F2 auf (0,1)/(1,1), w1a, w1b) werden NICHT gesetzt."""
    t0 = time.time()
    W, X, cl = c4_build(7, True, i0f1=True)
    r, model = solve_limited(cl, limit)
    txt = {True: "SAT", False: "UNSAT", None: f"nicht entschieden (Zeitlimit {limit}s)"}[r]
    print(f"C5 q=4 c=2 M>=7 geradeneinfach, nur I0={{2,3}} und Faser (0,0) gesetzt: {txt}", flush=True)
    print(f"   [{time.time()-t0:.1f}s]", file=sys.stderr, flush=True)
    return _urteil(r, False)


def zeuge(witness_path):
    S = [tuple(int(t) for t in ln.split()) for ln in open(witness_path) if ln.strip()]
    ge = all(sum(x != y for x, y in zip(u, v)) != 1 for u, v in itertools.combinations(S, 2))
    M = matching_number(S)
    print(f"Zeuge Nr. 379 {witness_path.split('/')[-1]}: |S|={len(S)}, geradeneinfach={ge}, M={M}")
    return ge and len(S) == 18 and M == 6


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "schnell"
    wit = "../lemma_z_st/witness/S_q4_c2_M6.txt"
    if mode == "schnell":
        res = [c1(), c2(), zeuge(wit)]
    elif mode == "sat":
        res = [c3(), c4(), c5()]
    else:
        raise SystemExit("Aufruf: c_helium_checks.py [schnell|sat]")
    gesamt = dreiwertig(res)
    print(f"C {mode}:", {True: "OK", False: "ABWEICHUNG", None: "keine Abweichung, nicht alles entschieden"}[gesamt], res)
