"""Unabhängiges Zweitprogramm für die Kette t=5 (ohne cand.c, dlx.c, pipeline.py; eigene Körperarithmetik).
(a) Geometrische Kandidatenzahl je Netzspezies (Defizienz 2): Geradentupel, eine je vorhandener Richtung,
    keine drei durch einen affinen Punkt.
(b) Lineare Vertreter neu gebaut: [q,3,q-2] (Kegelschnitt ohne einen Punkt), [q+1,4,q-2] (Normkurve);
    kanonische Form gleich der Klasse aus chain.py => Klassen linear.
(c) Letzter Schritt per Paritätsrelationen: Wörter mit <= 4 Übereinstimmungen zu allen Wörtern der Normkurven-Codes.
(d) Stufe 2->3 für die Spezies mit >= q^3-q^2 Kandidaten: eigene Exact-Cover-Suche (Algorithm X mit dicts)
    zählt Vereinigungen U und Schichtzerlegungen."""
import sys, itertools, json
import numpy as np
from planes import all_planes
from nets import net_code_missing
from nautyutil import canon_hash, orbits_under, aut
from species import code_graph, incidence

q = int(sys.argv[1])
R = json.load(open(f"chain_q{q}_m2.json"))
lev = {L["t"]: L for L in R["levels"]}

# ---------- (a) ----------
planes = all_planes(q)
def geo_count(lines, M, linf):
    n = len(lines)
    on = [[] for _ in range(n)]
    for j, L in enumerate(lines):
        for p in L: on[p].append(j)
    Linf = set(lines[linf])
    pencils = [[j for j in on[d] if j != linf] for d in lines[linf] if d not in M]
    cnt, tot = [0] * n, 0
    def rec(i):
        nonlocal tot
        if i == len(pencils): tot += 1; return
        for j in pencils[i]:
            aff = [p for p in lines[j] if p not in Linf]
            if all(cnt[p] < 2 for p in aff):
                for p in aff: cnt[p] += 1
                rec(i + 1)
                for p in aff: cnt[p] -= 1
    rec(0)
    return tot
print("(a) geometrische Kandidatenzahlen je Netzspezies (Stufe 2 -> 3):")
geo = {}
for name, X in lev[2]["classes"]:
    pl, linf, M = name.split(":")
    geo[name] = geo_count(planes[pl], set(map(int, M.split("-"))), int(linf))
    print(f"    {name}: {geo[name]}")

# ---------- eigene Körperarithmetik ----------
if q == 7:
    els = list(range(7)); add = lambda a, b: (a + b) % 7; mul = lambda a, b: (a * b) % 7
elif q == 8:
    def mul(a, b):
        r = 0
        for i in range(3):
            if b >> i & 1: r ^= a << i
        for i in (4, 3):
            if r >> i & 1: r ^= 0b1101 << (i - 3)
        return r
    els = list(range(8)); add = lambda a, b: a ^ b
else:
    def add(u, v): return ((u % 3 + v % 3) % 3) + 3 * ((u // 3 + v // 3) % 3)
    def mul(u, v):
        a0, a1, b0, b1 = u % 3, u // 3, v % 3, v // 3
        c0 = a0 * b0 + a1 * b1; c1 = a0 * b1 + a1 * b0 + 2 * a1 * b1   # x^2 = 2x + 1
        return c0 % 3 + 3 * (c1 % 3)
    els = list(range(9))
assert all(mul(a, add(b, c)) == add(mul(a, b), mul(a, c)) for a in els for b in els for c in els)
assert all(any(mul(a, b) == 1 for b in els) for a in els if a)
def pw(x, e):
    r = 1
    for _ in range(e): r = mul(r, x)
    return r
def lincode(cols, dim):
    out = []
    for msg in itertools.product(els, repeat=dim):
        w = []
        for c in cols:
            s = 0
            for a, b in zip(msg, c): s = add(s, mul(a, b))
            w.append(s)
        out.append(tuple(w))
    return out

# ---------- (b) ----------
conic = [(1, x, pw(x, 2)) for x in els] + [(0, 0, 1)]
nrc = [(1, x, pw(x, 2), pw(x, 3)) for x in els] + [(0, 0, 0, 1)]
C3 = lincode(conic[1:], 3)             # Kegelschnitt ohne einen Punkt, Länge q
C4 = lincode(nrc, 4)                   # Normkurve, Länge q+1
h3 = canon_hash(*code_graph(C3, q, q)); h4 = canon_hash(*code_graph(C4, q + 1, q))
H3 = [canon_hash(*code_graph([tuple(w) for w in c], q, q)) for _, c in lev[3]["classes"]]
H4 = [canon_hash(*code_graph([tuple(w) for w in c], q + 1, q)) for _, c in lev[4]["classes"]]
print(f"(b) [{q},3,{q-2}] Kegelschnitt-ohne-Punkt in Stufe-3-Klassen {[i for i,h in enumerate(H3) if h==h3]} von {len(H3)}; "
      f"[{q+1},4,{q-2}] Normkurve in Stufe-4-Klassen {[i for i,h in enumerate(H4) if h==h4]} von {len(H4)}")

# ---------- (c) ----------
def relation(cols, S, dim):
    for lam in itertools.product(els, repeat=len(S)):
        if not any(lam): continue
        if all(np.all(True) and (lambda r: r == 0)(
                __import__("functools").reduce(add, [mul(l, cols[i][r]) for l, i in zip(lam, S)], 0)) for r in range(dim)):
            return lam
ADD = np.array([[add(a, b) for b in els] for a in els], dtype=np.uint8)
MUL = np.array([[mul(a, b) for b in els] for a in els], dtype=np.uint8)
def deep(cols, dim, n):
    # Wörter mit Übereinstimmung <= dim mit allen Codewörtern <=> keine (dim+1)-Menge S mit verschwindender Relation
    rels = [(S, relation(cols, S, dim)) for S in itertools.combinations(range(n), dim + 1)]
    assert all(lam is not None and all(lam) for _, lam in rels)
    free = n - dim
    grid = np.indices((q,) * free, dtype=np.uint8).reshape(free, -1).T
    W = np.zeros((grid.shape[0], n), dtype=np.uint8); W[:, dim:] = grid
    hit = np.zeros(W.shape[0], dtype=bool)
    for S, lam in rels:
        s = np.zeros(W.shape[0], dtype=np.uint8)
        for l, i in zip(lam, S): s = ADD[s, MUL[l][W[:, i]]]
        hit |= (s == 0)
    return int((~hit).sum()), W.shape[0]
nd, nw = deep(nrc, 4, q + 1)
print(f"(c) Wörter mit <= 4 Übereinstimmungen zu allen Wörtern des Normkurven-Codes [{q+1},4,{q-2}]: {nd} von {nw} geprüften")
# Gegenprobe: dieselbe Prüfung findet beim Kegelschnitt-ohne-Punkt [q,3] (Stufe 3 -> 4) die nötigen Wörter
nd3, nw3 = deep(conic[1:], 3, q)
print(f"    Gegenprobe Stufe 3->4: Wörter mit <= 3 Übereinstimmungen zum [{q},3,{q-2}]-Code: {nd3} von {nw3} (je Nebenklasse; gesamt {nd3}*{q**3} = {nd3*q**3}, benötigt {q**4-q**3})")

# ---------- (d) ----------
def algx(cols_of_row, universe):
    """alle exakten Überdeckungen; cols_of_row: dict row -> set(cols)."""
    Y = cols_of_row
    Xd = {c: set() for c in universe}
    for r, cs in Y.items():
        for c in cs: Xd[c].add(r)
    sols = []
    def select(r):
        removed = []
        for j in Y[r]:
            for i in Xd[j]:
                for k in Y[i]:
                    if k != j: Xd[k].discard(i)
            removed.append(Xd.pop(j))
        return removed
    def deselect(r, removed):
        for j in reversed(Y[r]):
            Xd[j] = removed.pop()
            for i in Xd[j]:
                for k in Y[i]:
                    if k != j: Xd[k].add(i)
    def solve(part):
        if not Xd:
            sols.append(list(part)); return
        c = min(Xd, key=lambda c: len(Xd[c]))
        for r in list(Xd[c]):
            part.append(r); rem = select(r); solve(part); deselect(r, rem); part.pop()
    Y = {r: sorted(cs) for r, cs in Y.items()}
    solve([])
    return sols
need = q ** 3 - q ** 2
for name, X in lev[2]["classes"]:
    if geo[name] < need: continue
    X = [tuple(w) for w in X]; k = len(X[0])
    # Kandidaten unabhängig: alle Wörter per itertools mit Übereinstimmungsprüfung (vektorisiert)
    Xa = np.array(X, dtype=np.uint8)
    grid = np.indices((q,) * k, dtype=np.uint8).reshape(k, -1).T
    cands = []
    for chunk in range(0, grid.shape[0], 200000):
        G = grid[chunk:chunk + 200000]
        agree = (G[:, None, :] == Xa[None, :, :]).sum(axis=2)
        cands += [tuple(r) for r in G[agree.max(axis=1) <= 2]]
    subs = list(itertools.combinations(range(k), 3))
    covered = {(S, tuple(w[i] for i in S)) for w in X for S in subs}
    rows = {i: {(S, tuple(w[i2] for i2 in S)) for S in subs} for i, w in enumerate(cands)}
    universe = {(S, v) for S in subs for v in itertools.product(range(q), repeat=3)} - covered
    hit = set().union(*rows.values())
    if hit != universe:
        print(f"(d) {name}: {len(cands)} Kandidaten, {len(universe - hit)} Tripelmuster ohne Kandidat -> keine Vereinigung")
        continue
    unions = algx(rows, universe)
    parts_total = 0
    for U in unions:
        W = [cands[i] for i in U]
        pairs = list(itertools.combinations(range(k), 2))
        prow = {i: {(P, (w[P[0]], w[P[1]])) for P in pairs} for i, w in enumerate(W)}
        puniv = {(P, (a, b)) for P in pairs for a in range(q) for b in range(q)}
        nets = algx(prow, puniv)
        parts = algx({ni: set(nt) for ni, nt in enumerate(nets)}, set(range(len(W))))
        parts_total += len(parts)
    print(f"(d) {name}: {len(cands)} Kandidaten, Vereinigungen {len(unions)}, markierte Codes {parts_total} (chain.py: {lev[2]['labelled'][name]})")
