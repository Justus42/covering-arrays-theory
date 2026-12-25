#!/usr/bin/env python3
"""sat_s.py -- Vermutung (S) fuer ALLE planaren Funktionen auf GF(p)^n per SAT (STAERKE5-S).

Gesucht: f: W -> W planar (x -> f(x+d) - f(x) bijektiv fuer d != 0), hoechstens 2-zu-1, nicht punktsymmetrisch.
Normierung (Verschiebung in x und y): Einzelpunkt 0, f(0) = 0, 0 hat nur das Urbild 0.  Eine punktsymmetrische
Funktion hat ihr Zentrum im Einzelpunkt (Lemma 0), also heisst "nicht punktsymmetrisch" hier: f nicht gerade.
Symmetriebrechung (f -> A f B^{-1}, A, B in GL(W)): Es gibt x mit Partner y != -x.  Mit B bringt man x nach e_1,
mit A f(x) nach e_1.  Ist y kein Vielfaches von x, bringt B (Stabilisator von e_1) y nach e_2; sonst y = lambda e_1,
lambda != -1.  Faelle: "unabh" (f(e_1) = f(e_2) = e_1) und "lam=L" (f(e_1) = f(L e_1) = e_1).
Planaritaet: fuer d aus einem Vertretersystem von W*/{+-1} und jedes w hoechstens ein x mit f(x+d) - f(x) = w
(Hilfsvariable P[d,x,w] <= F[x,a] und F[x+d,a+w]); fuer -d folgt sie.
Positivkontrolle "kontrolle": ohne die Bedingung "nicht gerade" und ohne Faelle; muss erfuellbar sein (x^2).
Negativkontrolle "ohneplanar:FALL": wie FALL, aber ohne Planaritaet; muss erfuellbar sein (Zeuge nicht gerade).

Aufruf: sat_s.py p n FALL [zeitlimit_s]     FALL: unabh | lam=L | kontrolle
Ausgabe: SAT mit nachgeprueftem Zeugen (planar, 2-zu-1, gerade?) oder UNSAT.
"""
import sys, time, itertools
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

p, n, fall = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
ohneplanar = fall.startswith('ohneplanar:')  # Negativkontrolle: Planaritaet weglassen, muss SAT sein
if ohneplanar: fall = fall[len('ohneplanar:'):]
limit = float(sys.argv[4]) if len(sys.argv) > 4 else 3000.0
q = p ** n

def dig(x): return [(x // p ** i) % p for i in range(n)]
def num(v): return sum((c % p) * p ** i for i, c in enumerate(v))
def add(a, b): return num([u + v for u, v in zip(dig(a), dig(b))])
def neg(a): return num([-u for u in dig(a)])
def smul(c, a): return num([c * u for u in dig(a)])
ADD = [[add(a, b) for b in range(q)] for a in range(q)]
NEG = [neg(a) for a in range(q)]

pool = IDPool()
F = lambda x, v: pool.id(('F', x, v))
P = lambda d, x, w: pool.id(('P', d, x, w))
cls = []
def card(lits, k, kind):
    enc = (CardEnc.atmost if kind == 'le' else CardEnc.equals)(lits=lits, bound=k, vpool=pool, encoding=EncType.seqcounter)
    cls.extend(enc.clauses)

# f ist Funktion, f(0) = 0, f(x) != 0 fuer x != 0
for x in range(q):
    card([F(x, v) for v in range(q)], 1, 'eq')
cls.append([F(0, 0)])
for x in range(1, q):
    cls.append([-F(x, 0)])
# hoechstens 2-zu-1
for v in range(1, q):
    card([F(x, v) for x in range(1, q)], 2, 'le')
# Planaritaet
reps, seen = [], set()
for d in range(1, q):
    if d in seen: continue
    seen.add(d); seen.add(NEG[d]); reps.append(d)
for d in ([] if ohneplanar else reps):
    for x in range(q):
        xd = ADD[x][d]
        for a in range(q):
            for w in range(q):
                cls.append([-F(x, a), -F(xd, ADD[a][w]), P(d, x, w)])
    for w in range(q):
        card([P(d, x, w) for x in range(q)], 1, 'le')

e1, e2 = 1, p
if fall == 'kontrolle':
    pass
else:
    # nicht gerade: ein x mit f(x) != f(-x)
    N = lambda x: pool.id(('N', x))
    cls.append([N(x) for x in range(1, q)])
    for x in range(1, q):
        for v in range(q):
            cls.append([-N(x), -F(x, v), -F(NEG[x], v)])
    if fall == 'unabh':
        if n < 2: print("unabh braucht n >= 2"); sys.exit(2)
        cls += [[F(e1, e1)], [F(e2, e1)]]
    elif fall.startswith('lam='):
        L = int(fall[4:]) % p
        assert L not in (0, 1, p - 1)
        cls += [[F(e1, e1)], [F(smul(L, e1), e1)]]
    else:
        print("unbekannter Fall"); sys.exit(2)

nv = pool.top
print(f"q = {q} (p = {p}, n = {n}), Fall {fall}{' OHNE Planaritaet' if ohneplanar else ''}: {nv} Variablen, {len(cls)} Klauseln", flush=True)
t0 = time.time()
with Solver(name='cadical195', bootstrap_with=cls) as s:
    erg = s.solve()
    dt = time.time() - t0
    if not erg:
        print("  UNSAT"); print(f"  [{dt:.1f} s]", file=sys.stderr)
    else:
        m = set(l for l in s.get_model() if l > 0)
        f = [next(v for v in range(q) if F(x, v) in m) for x in range(q)]
        planar = all(len({ADD[f[ADD[x][d]]][NEG[f[x]]] for x in range(q)}) == q for d in range(1, q))
        cnt = {}
        for x in range(q): cnt[f[x]] = cnt.get(f[x], 0) + 1
        zwei = max(cnt.values()) <= 2
        gerade = all(f[NEG[x]] == f[x] for x in range(q))
        sym = any(all(f[ADD[a][x]] == f[ADD[a][NEG[x]]] for x in range(q)) for a in range(q))
        print(f"  SAT: Zeuge planar {planar}, hoechstens 2-zu-1 {zwei}, gerade {gerade}, punktsymmetrisch {sym}")
        print(f"  [{dt:.1f} s] f = {f}", file=sys.stderr)
