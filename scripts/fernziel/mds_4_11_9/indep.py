"""Unabhängiges Zweitprogramm (andere Algorithmen, eigene Körperarithmetik, kein cand.c/dlx.c).
(a) Geometrisch: Kandidatenzahl je Spezies = Zahl der Linientupel (eine Linie je Richtung != P, ohne l_inf),
    von denen keine drei durch einen affinen Punkt gehen (duale Bögen); Backtracking über Inzidenzen.
(b) Doppelt erweiterter RS-Code [q+1,3,q-1]_q neu gebaut (GF(9) = GF(3)[x]/(x^2+x+2) statt i^2=-1);
    Gleichheit der Klasse mit Stufe B (kanonische Form) => die einzige Klasse ist linear.
(c) Stufe C per Paritätsprüfung: Ein Wort w hat genau dann >= 4 Übereinstimmungen mit einem RS-Codewort,
    wenn für eine 4-Menge S von Spalten die (bis auf Skalar eindeutige) lineare Relation der Spalten von G
    auf w|S verschwindet. Vollständige Prüfung aller w (nach Abzug des Codeworts auf den ersten 3 Spalten).
(d) Zerlegung von U \\ X in q-1 Teilnetze: Zählung per Färbungs-Backtracking."""
import sys, itertools, json
import numpy as np
from planes import all_planes
from species import main as species, net_code, code_graph
from nautyutil import canon_hash

q = int(sys.argv[1])

# ---------- (a) ----------
def geometric_count(lines, P, linf):
    n = len(lines)
    on = [[] for _ in range(n)]
    for j, L in enumerate(lines):
        for p in L: on[p].append(j)
    dirs = [d for d in lines[linf] if d != P]
    Linf = set(lines[linf])
    pencils = [[j for j in on[d] if j != linf] for d in dirs]
    cnt = [0] * n
    total = 0
    def rec(i):
        nonlocal total
        if i == len(pencils):
            total += 1; return
        for j in pencils[i]:
            aff = [p for p in lines[j] if p not in Linf]
            if all(cnt[p] < 2 for p in aff):
                for p in aff: cnt[p] += 1
                rec(i + 1)
                for p in aff: cnt[p] -= 1
    rec(0)
    return total

planes = all_planes(q)
print("(a) geometrische Kandidatenzahlen (duale Bögen) je Spezies:")
for name, P, linf, L in species(q):
    print(f"    {name} P={P} l={linf}: {geometric_count(planes[name], P, linf)}")

# ---------- eigene Körperarithmetik ----------
def field(q):
    if q in (7,):
        els = list(range(q)); add = lambda a, b: (a + b) % q; mul = lambda a, b: (a * b) % q
        return els, add, mul
    if q == 8:   # GF(2)[x]/(x^3+x^2+1) (anderes Polynom als planes.py)
        def mul(a, b):
            r = 0
            for i in range(3):
                if b >> i & 1: r ^= a << i
            for i in (4, 3):
                if r >> i & 1: r ^= 0b1101 << (i - 3)
            return r
        return list(range(8)), lambda a, b: a ^ b, mul
    if q == 9:   # Paare (a0,a1) = a0 + a1 x mit x^2 = -x - 2 = 2x + 1
        def add(u, v): return ((u % 3 + v % 3) % 3) + 3 * ((u // 3 + v // 3) % 3)
        def mul(u, v):
            a0, a1, b0, b1 = u % 3, u // 3, v % 3, v // 3
            c0 = a0 * b0; c1 = a0 * b1 + a1 * b0; c2 = a1 * b1
            c0 += c2 * 1; c1 += c2 * 2          # x^2 = 2x + 1
            return c0 % 3 + 3 * (c1 % 3)
        return list(range(9)), add, mul
els, add, mul = field(q)
neg = {a: next(b for b in els if add(a, b) == 0) for a in els}
inv = {a: next(b for b in els if mul(a, b) == 1) for a in els if a}
# Prüfe Körperaxiome knapp (Distributivität, Inverse)
assert all(mul(a, add(b, c)) == add(mul(a, b), mul(a, c)) for a in els for b in els for c in els)
assert len(inv) == q - 1

# ---------- (b) ----------
cols = [(1, x, mul(x, x)) for x in els] + [(0, 0, 1)]          # Spalten der Erzeugermatrix (Kegelschnitt)
def encode(m):
    out = []
    for c in cols:
        s = 0
        for a, b in zip(m, c): s = add(s, mul(a, b))
        out.append(s)
    return tuple(out)
RS = [encode(m) for m in itertools.product(els, repeat=3)]
assert len(set(RS)) == q ** 3
assert min(sum(a != b for a, b in zip(u, v)) for u, v in itertools.combinations(RS[:200], 2)) >= q - 1
hRS = canon_hash(*code_graph(RS, q + 1, q))
classes = [list(map(tuple, c)) for c in json.load(open(f"codes_b_q{q}.json"))]
hB = [canon_hash(*code_graph(c, q + 1, q)) for c in classes]
print(f"(b) RS-Code [{q+1},3,{q-1}]_{q} gehört zu Stufe-B-Klasse(n): {[i for i, h in enumerate(hB) if h == hRS]} von {len(hB)}")

# ---------- (c) ----------
# Relation der Spalten c_S (4 Vektoren in GF(q)^3): Kern berechnen per Brute force über GF(q)^4 / Skalar
def relation(S):
    for lam in itertools.product(els, repeat=4):
        if not any(lam): continue
        ok = True
        for r in range(3):
            s = 0
            for l, i in zip(lam, S): s = add(s, mul(l, cols[i][r]))
            if s: ok = False; break
        if ok: return lam
lin = list(range(q))
ADD = np.array([[add(a, b) for b in els] for a in els], dtype=np.uint8)
MUL = np.array([[mul(a, b) for b in els] for a in els], dtype=np.uint8)
rels = [(S, relation(S)) for S in itertools.combinations(range(q + 1), 4)]
assert all(all(l != 0 for l in lam) for S, lam in rels)       # MDS: Relation hat volle Trägermenge
# alle Wörter (0,0,0,w_3..w_q): q^(q-2) Stück
free = q + 1 - 3
grid = np.indices((q,) * free, dtype=np.uint8).reshape(free, -1).T
W = np.zeros((grid.shape[0], q + 1), dtype=np.uint8); W[:, 3:] = grid
hit = np.zeros(W.shape[0], dtype=bool)
for S, lam in rels:
    s = np.zeros(W.shape[0], dtype=np.uint8)
    for l, i in zip(lam, S):
        s = ADD[s, MUL[l][W[:, i]]]
    hit |= (s == 0)
print(f"(c) Wörter mit <= 3 Übereinstimmungen mit jedem RS-Codewort (deep holes, Abstand {q-2}): {int((~hit).sum())} von {W.shape[0]} geprüften")

# ---------- (d) ----------
def partitions(C0, ci):
    X = [w[:-1] for w in C0 if w[-1] == 0]
    Xs = set(X)
    Uw = [w[:-1] for w in C0 if w[-1] != 0]
    n = len(Uw)
    agree = np.array([[sum(a == b for a, b in zip(u, v)) for v in Uw] for u in Uw])
    conf = [set(np.nonzero(agree[i] >= 2)[0]) - {i} for i in range(n)]
    size = q * q
    # DSATUR-artig: stets das ungefärbte Wort mit den wenigsten zulässigen Schichten wählen
    layers, count = [], 0
    colour = [-1] * n
    def allowed(v):
        opts = [li for li, L in enumerate(layers) if len(L) < size and not (conf[v] & L)]
        if len(layers) < q - 1:
            opts.append(len(layers))
        return opts
    def bt(done):
        nonlocal count
        if done == n:
            count += 1; return
        best, bo = None, None
        for v in range(n):
            if colour[v] < 0:
                o = allowed(v)
                if best is None or len(o) < len(bo):
                    best, bo = v, o
                    if len(o) <= 1: break
        for li in bo:
            if li == len(layers): layers.append(set())
            layers[li].add(best); colour[best] = li
            bt(done + 1)
            layers[li].discard(best); colour[best] = -1
            if not layers[li] and li == len(layers) - 1: layers.pop()
    bt(0)
    print(f"(d) Zerlegungen von U \\ X (Klasse {ci}) in {q-1} Teilnetze: {count}")

for ci, C0 in enumerate(classes):
    partitions(C0, ci)
