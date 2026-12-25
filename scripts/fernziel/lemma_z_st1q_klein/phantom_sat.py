"""Reine m-Phantome in [q]^n (SAT) und ferne Schichten um ein Bezugs-OA.

Ein reines m-Phantom ist S in [q]^n ohne das Nullwort mit |S cap F| = 1 + m [0 in F] fuer jede Flaeche F
(Nr. 305 §3). Nach Nr. 305 Satz 2a liefert jede ferne Schicht in [q]^q mit c <= c0 (Korrekturmultiset
eindeutig) ein reines m-Phantom (m <= c0) in n >= q - c0 + m Spalten, und Festsetzen von Koordinaten auf 0
gibt reine m-Phantome in jeder kleineren Spaltenzahl >= 4. Nichtexistenz bei n Spalten schliesst also
ferne Schichten mit diesem m fuer alle q-spaltigen Schichten aus.

Modi:
  frei q n m [typ]     : freie Suche; fuer m = 1 Symmetriebrechung ueber die zwei Woerter in F_{01}(0):
                         typ 1: {10,01}, 2: {10,20}, 3: {10,21}, 4: {11,22} (Koordinaten 0, 1; sonst 0).
  fortsetzung q        : q = 9, n = 5, m = 1: Null-Scheibe auf Achse 0 = Phantom aus Nr. 288 (d) (geo.phantom288);
                         gesucht die acht guten Scheiben x_0 != 0 (jede ist dann ein exaktes OA(81; 2, 4, 9)).
  fenster q n ref s t  : m = 1: S stimmt ausserhalb der Platte {x_0 in {s, t}} mit dem Bezugs-OA (ref = lin | cstern)
                         ueberein; das Phantom p liegt in der Scheibe x_0 = s (als Variable). Gesucht S cap Platte.
  zeuge q n m datei    : Zeuge ohne Loeser pruefen (reines m-Phantom in [q]^n, Nullwort fehlt).
Ausgabe UNSAT / SAT (Zeuge ohne Loeser geprueft, nach witness/) / offen (Zeitgrenze, --zeit Sekunden).
"""
import sys, time, argparse, threading, os
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
import geo

TYPEN = {1: [(1, 0), (0, 1)], 2: [(1, 0), (2, 0)], 3: [(1, 0), (2, 1)], 4: [(1, 1), (2, 2)]}


def solve(cls, zeit, solver):
    with Solver(name=solver, bootstrap_with=cls, use_timer=True) as s:
        t = None
        if solver != 'cadical195':
            t = threading.Timer(zeit, lambda: s.interrupt()); t.start()
            r = s.solve_limited(expect_interrupt=True)
            t.cancel()
        else:
            r = s.solve()  # Zeitgrenze von aussen (timeout), CaDiCaL ignoriert interrupt()
        model = s.get_model() if r is True else None
        return r, s.time(), model


def eq(lits, k, pool, sel=None):
    """|lits| = k; mit sel: nur falls Literal sel wahr ist (bedingte Klauseln)."""
    if k < 0 or k > len(lits):
        return [[-sel]] if sel else [[]]
    if not lits:
        return [] if k == 0 else ([[-sel]] if sel else [[]])
    cl = CardEnc.equals(lits=lits, bound=k, vpool=pool, encoding=EncType.seqcounter).clauses
    return [c + [-sel] for c in cl] if sel else cl


def frei(q, n, m, typ, zeit, solver):
    N = q ** n
    pool = IDPool(start_from=N + 1)
    var = lambda x: geo.enc(x, q) + 1
    zero = (0,) * n
    cls = [[-var(zero)]]
    for f in geo.all_faces(q, n):
        mem = [x for x in geo.face_members(f, q) if x != zero]
        k = 1 + (m if f[1] == zero else 0)
        cls += eq([var(x) for x in mem], k, pool)
    if m == 1 and typ:
        ws = TYPEN[typ]
        F01 = [x for x in geo.face_members(((0, 1), zero), q) if x != zero]
        want = set()
        for a, b in ws:
            x = [0] * n; x[0] = a; x[1] = b; want.add(tuple(x))
        for x in F01:
            cls.append([var(x)] if x in want else [-var(x)])
    r, dt, model = solve(cls, zeit, solver)
    tag = f"frei q={q} n={n} m={m} typ={typ} solver={solver}"
    if r is True:
        S = [geo.dec(v - 1, q, n) for v in model if 0 < v <= N]
        assert geo.is_pure_phantom(S, q, n, m)
        fn = f"witness/phantom_q{q}_n{n}_m{m}_typ{typ}.txt"
        os.makedirs('witness', exist_ok=True)
        open(fn, 'w').write('\n'.join(' '.join(map(str, x)) for x in sorted(S)) + '\n')
        print(f"{tag}: REINES PHANTOM, |S| = {len(S)} -> {fn} [{dt:.0f}s]")
    else:
        print(f"{tag}: {'UNSAT' if r is False else 'offen'} [{dt:.0f}s]")


def fortsetzung(q, zeit, solver):
    assert q == 9
    n = 5
    q_, B = geo.phantom288(3)
    Bset = set(B)
    N = q ** n
    pool = IDPool(start_from=N + 1)
    var = lambda x: geo.enc(x, q) + 1
    zero = (0,) * n
    cls = []
    for w in range(N):
        x = geo.dec(w, q, n)
        if x[0] == 0:
            cls.append([var(x)] if x[1:] in Bset else [-var(x)])
    for f in geo.all_faces(q, n):
        mem = geo.face_members(f, q)
        k = 1 + (1 if f[1] == zero else 0)
        fixed = sum(1 for x in mem if x[0] == 0 and x[1:] in Bset)
        free = [var(x) for x in mem if x[0] != 0]
        cls += eq(free, k - fixed, pool)
    r, dt, model = solve(cls, zeit, solver)
    tag = f"fortsetzung q=9 n=5 (Null-Scheibe = Phantom Nr. 288 (d)) solver={solver}"
    if r is True:
        S = [geo.dec(v - 1, q, n) for v in model if 0 < v <= N]
        assert geo.is_pure_phantom(S, q, n, 1)
        fn = "witness/phantom_q9_n5_fortsetzung288.txt"
        os.makedirs('witness', exist_ok=True)
        open(fn, 'w').write('\n'.join(' '.join(map(str, x)) for x in sorted(S)) + '\n')
        print(f"{tag}: REINES PHANTOM -> {fn} [{dt:.0f}s]")
    else:
        print(f"{tag}: {'UNSAT' if r is False else 'offen'} [{dt:.0f}s]")


def fenster(q, n, ref, s0, t0, zeit, solver):
    C0 = geo.lin(q, n) if ref == 'lin' else geo.cstern(n)
    assert geo.is_exact_oa(C0, q, n)
    slab = {s0, t0}
    outside = [x for x in C0 if x[0] not in slab]
    pool = IDPool()
    sv = {}
    pv = {}
    for w in range(q ** n):
        x = geo.dec(w, q, n)
        if x[0] in slab:
            sv[x] = pool.id(('s', x))
        if x[0] == s0:
            pv[x] = pool.id(('p', x))
    cls = []
    cls += CardEnc.equals(lits=list(pv.values()), bound=1, vpool=pool, encoding=EncType.seqcounter).clauses
    for x in pv:
        cls.append([-pv[x], -sv[x]])           # Phantom ist kein Wort von S
    out_cnt = geo.face_counts(outside, n)
    for f in geo.all_faces(q, n):
        mem = geo.face_members(f, q)
        inside = [x for x in mem if x[0] in slab]
        if not inside:
            continue  # Flaeche ausserhalb der Platte: genau ein C0-Wort, p liegt nicht darin
        k = 1 - out_cnt.get(f, 0)
        ps = [pv[x] for x in mem if x in pv]
        lits = [sv[x] for x in inside]
        if not ps:
            cls += eq(lits, k, pool)
        else:
            pi = pool.id(('pi', f))
            cls.append([-pi] + ps)
            for v in ps:
                cls.append([-v, pi])
            cls += eq(lits, k + 1, pool, sel=pi)
            cls += eq(lits, k, pool, sel=-pi)
    r, dt, model = solve(cls, zeit, solver)
    tag = f"fenster q={q} n={n} ref={ref} Platte x0 in {{{s0},{t0}}}, Phantom in x0={s0}, solver={solver}"
    if r is True:
        ms = set(v for v in model if v > 0)
        S = set(outside) | {x for x in sv if sv[x] in ms}
        p = [x for x in pv if pv[x] in ms][0]
        # verschiebe so, dass p = 0 (Symbolpermutation je Spalte p_i <-> 0) und pruefe
        sw = lambda v, a: 0 if v == a else (a if v == 0 else v)
        S0 = [tuple(sw(x[i], p[i]) for i in range(n)) for x in S]
        assert geo.is_pure_phantom(S0, q, n, 1)
        fn = f"witness/fenster_q{q}_n{n}_{ref}_{s0}_{t0}.txt"
        os.makedirs('witness', exist_ok=True)
        open(fn, 'w').write('\n'.join(' '.join(map(str, x)) for x in sorted(S)) + '\n')
        print(f"{tag}: FERNE SCHICHT (reines Phantom bei p={p}) -> {fn} [{dt:.0f}s]")
    else:
        print(f"{tag}: {'UNSAT' if r is False else 'offen'} [{dt:.0f}s]")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument('modus'); ap.add_argument('rest', nargs='*')
    ap.add_argument('--zeit', type=float, default=1800.0); ap.add_argument('--solver', default='cadical195')
    a = ap.parse_args()
    R = a.rest
    if a.modus == 'frei':
        frei(int(R[0]), int(R[1]), int(R[2]), int(R[3]) if len(R) > 3 else 0, a.zeit, a.solver)
    elif a.modus == 'fortsetzung':
        fortsetzung(int(R[0]), a.zeit, a.solver)
    elif a.modus == 'zeuge':
        q, n, m = int(R[0]), int(R[1]), int(R[2])
        S = [tuple(map(int, l.split())) for l in open(R[3]) if l.strip()]
        ok = geo.is_pure_phantom(S, q, n, m)
        print(f"zeuge {os.path.basename(R[3])}: |S| = {len(S)}, reines {m}-Phantom in [{q}]^{n}: {ok}")
    elif a.modus == 'fenster':
        fenster(int(R[0]), int(R[1]), R[2], int(R[3]), int(R[4]), a.zeit, a.solver)
