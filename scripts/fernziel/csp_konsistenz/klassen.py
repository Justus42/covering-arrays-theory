#!/usr/bin/env python3
"""Grundwahrheit q = 4: alle OA(64; 3, 4, 4) (lateinische Wuerfel der Ordnung 4),
Paratopieklassen, Automorphismengruppen, Profil der 16 Ableitungen, Ergaenzbarkeit.

Nur Standardbibliothek. Schreibt die CSP-Instanzen fuer konsistenz.cpp nach inst/.

Ergaenzbarkeit wird zweimal unabhaengig entschieden:
  (a) Exaktueberdeckung (Algorithmus X): Zeile -> Symbol der 5. Spalte, jedes
      (Spaltenpaar, Wertepaar, Symbol) genau einmal;
  (b) Faerbung des Konfliktgraphen (Kreise, die in zwei Spalten uebereinstimmen,
      erhalten verschiedene Werte), Zaehlung aller echten 4-Faerbungen.
Jede gefundene Ergaenzung wird direkt als OA(64; 3, 5, 4) nachgeprueft.
"""
import itertools, os, sys, random

Q = 4
HERE = os.path.dirname(os.path.abspath(__file__))
INST = os.path.join(HERE, "inst")


# ---------------------------------------------------------------- Wuerfel
def latin_cubes(q):
    """Alle f: [q]^3 -> [q], die in jeder Achsenrichtung bijektiv sind."""
    cells = [(x, y, z) for x in range(q) for y in range(q) for z in range(q)]
    f = {}
    out = []

    def ok(c, v):
        x, y, z = c
        for i in range(q):
            if (i, y, z) in f and f[(i, y, z)] == v: return False
            if (x, i, z) in f and f[(x, i, z)] == v: return False
            if (x, y, i) in f and f[(x, y, i)] == v: return False
        return True

    def rec(i):
        if i == len(cells):
            out.append(tuple(f[c] for c in cells)); return
        c = cells[i]
        for v in range(q):
            if ok(c, v):
                f[c] = v; rec(i + 1); del f[c]
    rec(0)
    return out


def cube_to_oa(cube, q):
    rows = []
    for idx, (x, y, z) in enumerate(itertools.product(range(q), repeat=3)):
        rows.append((x, y, z, cube[idx]))
    return rows


def code(row, q):
    c = 0
    for v in row: c = c * q + v
    return c


def decode(c, q, m):
    r = []
    for _ in range(m): r.append(c % q); c //= q
    return tuple(reversed(r))


def mask(rows, q):
    m = 0
    for r in rows: m |= 1 << code(r, q)
    return m


def rows_of(m, q, ncol):
    out = []
    while m:
        b = m & -m; out.append(decode(b.bit_length() - 1, q, ncol)); m ^= b
    return out


def is_oa(rows, q, t):
    ncol = len(rows[0])
    for cols in itertools.combinations(range(ncol), t):
        seen = set(tuple(r[c] for c in cols) for r in rows)
        if len(seen) != q ** t or len(rows) != q ** t: return False
    return True


# ---------------------------------------------------------------- Paratopie
def para_generators(q, ncol):
    """Erzeuger von S_q wr S_ncol als Abbildungen auf Zeilencodes."""
    gens = []
    perms_col = [(1, 0) + tuple(range(2, ncol)), tuple(range(1, ncol)) + (0,)]
    for pc in perms_col:
        gens.append(lambda r, pc=pc: tuple(r[pc[i]] for i in range(ncol)))
    sym = [(1, 0) + tuple(range(2, q)), tuple(range(1, q)) + (0,)]
    for s in sym:
        gens.append(lambda r, s=s: (s[r[0]],) + tuple(r[1:]))
    tabs = []
    for g in gens:
        tabs.append([code(g(decode(c, q, ncol)), q) for c in range(q ** ncol)])
    return tabs


def apply_tab(m, tab):
    out = 0
    while m:
        b = m & -m; out |= 1 << tab[b.bit_length() - 1]; m ^= b
    return out


def orbits(masks, tabs):
    idx = {m: i for i, m in enumerate(masks)}
    comp = [-1] * len(masks)
    orbs = []
    for i, m in enumerate(masks):
        if comp[i] >= 0: continue
        cid = len(orbs); comp[i] = cid; stack = [m]; mem = [i]
        while stack:
            a = stack.pop()
            for t in tabs:
                b = apply_tab(a, t)
                j = idx[b]
                if comp[j] < 0:
                    comp[j] = cid; stack.append(b); mem.append(j)
        orbs.append(mem)
    return orbs, comp


def autoparatopisms(rows, q):
    """Alle (pi, s_0..s_3), die die Zeilenmenge festhalten, als Permutation der 64 Zeilen.
    s_3 ist durch die uebrigen bestimmt (vierte Spalte = Funktion der ersten drei)."""
    ncol = len(rows[0])
    rowset = {r: i for i, r in enumerate(rows)}
    f = {r[:3]: r[3] for r in rows}
    auts = []
    perms = list(itertools.permutations(range(q)))
    for pc in itertools.permutations(range(ncol)):
        # Bildzeile: r' [i] = s_i( r[pc[i]] )
        for s0 in perms:
            for s1 in perms:
                for s2 in perms:
                    s3 = [None] * q
                    good = True
                    for r in rows:
                        a = (s0[r[pc[0]]], s1[r[pc[1]]], s2[r[pc[2]]])
                        w = r[pc[3]]
                        target = f[a]
                        if s3[w] is None:
                            s3[w] = target
                        elif s3[w] != target:
                            good = False; break
                    if not good or len(set(s3)) != q: continue
                    img = []
                    for r in rows:
                        rr = (s0[r[pc[0]]], s1[r[pc[1]]], s2[r[pc[2]]], s3[r[pc[3]]])
                        img.append(rowset[rr])
                    auts.append(tuple(img))
    return auts


def generators_of(group):
    """Kleine Erzeugermenge einer Permutationsgruppe (Liste aller Elemente)."""
    n = len(group[0])
    ident = tuple(range(n))
    gens = []
    closure = {ident}
    rnd = random.Random(1)
    elems = list(group)
    rnd.shuffle(elems)
    for g in elems:
        if g in closure: continue
        gens.append(g)
        frontier = list(closure)
        closure = set(closure)
        stack = list(closure)
        while stack:
            a = stack.pop()
            for h in gens:
                b = tuple(h[a[i]] for i in range(n))
                if b not in closure:
                    closure.add(b); stack.append(b)
        if len(closure) == len(group): break
    assert len(closure) == len(group)
    return gens


# ---------------------------------------------------------------- Ableitungen
def latin_square_type(sq_rows, q):
    """sq_rows: q^2 Tripel (r, c, s). V = hat Transversale (Z2^2), C = keine (Z4)."""
    cells = list(sq_rows)
    cnt = 0
    for combo in itertools.combinations(range(len(cells)), q):
        ok = True
        for i in range(3):
            if len(set(cells[j][i] for j in combo)) != q: ok = False; break
        if ok: cnt += 1
    return ("V" if cnt > 0 else "C"), cnt


def derived(rows, col, val):
    return [tuple(r[i] for i in range(len(r)) if i != col) for r in rows if r[col] == val]


# ---------------------------------------------------------------- Ergaenzung
def conflict_edges(rows):
    n = len(rows); E = []
    for i in range(n):
        for j in range(i + 1, n):
            if sum(1 for a, b in zip(rows[i], rows[j]) if a == b) == 2:
                E.append((i, j))
    return E


def count_colorings(n, edges, d, limit=None):
    adj = [set() for _ in range(n)]
    for a, b in edges: adj[a].add(b); adj[b].add(a)
    col = [-1] * n
    sols = []

    def rec():
        best = -1; bestopts = None
        for v in range(n):
            if col[v] >= 0: continue
            used = {col[u] for u in adj[v] if col[u] >= 0}
            opts = [c for c in range(d) if c not in used]
            if bestopts is None or len(opts) < len(bestopts):
                best, bestopts = v, opts
                if len(opts) <= 1: break
        if best < 0:
            sols.append(tuple(col)); return
        for c in bestopts:
            col[best] = c; rec(); col[best] = -1
    rec()
    return sols


def algorithm_x_completions(rows, q):
    """Exaktueberdeckung: Optionen (Zeile, Symbol), Elemente Zeile und (Spaltenpaar, Werte, Symbol)."""
    ncol = len(rows[0])
    pairs = list(itertools.combinations(range(ncol), 2))
    options = []
    for i, r in enumerate(rows):
        for s in range(q):
            items = [("row", i)] + [("p", a, b, r[a], r[b], s) for (a, b) in pairs]
            options.append(((i, s), items))
    items = {}
    for k, (_, its) in enumerate(options):
        for it in its: items.setdefault(it, set()).add(k)
    sols = []
    chosen = []

    def select(k, removed):
        for it in options[k][1]:
            for k2 in items[it]:
                for it2 in options[k2][1]:
                    if it2 != it and k2 in items[it2]:
                        items[it2].discard(k2); removed.append((it2, k2))
            removed.append(("__item__", it, items.pop(it)))

    def restore(removed):
        for e in reversed(removed):
            if e[0] == "__item__":
                items[e[1]] = e[2]
            else:
                items[e[0]].add(e[1])

    def rec():
        if not items:
            sols.append(sorted(options[k][0] for k in chosen)); return
        it = min(items, key=lambda x: len(items[x]))
        if not items[it]: return
        for k in list(items[it]):
            removed = []
            chosen.append(k); select(k, removed)
            rec()
            restore(removed); chosen.pop()
    rec()
    return sols


# ---------------------------------------------------------------- Instanzdateien
def write_instance(path, n, d, edges, gens, comment):
    with open(path, "w") as fh:
        fh.write("# %s\n" % comment)
        fh.write("%d %d %d %d\n" % (n, d, len(edges), len(gens)))
        for a, b in edges: fh.write("%d %d\n" % (a, b))
        for g in gens: fh.write(" ".join(map(str, g)) + "\n")


def graph_auts_small(n, edges):
    """Alle Automorphismen eines kleinen Graphen (Rueckverfolgung); fuer die Netze (n <= 25)."""
    adj = [[False] * n for _ in range(n)]
    for a, b in edges: adj[a][b] = adj[b][a] = True
    deg = [sum(r) for r in adj]
    res = []
    img = [-1] * n; used = [False] * n

    def rec(i):
        if i == n:
            res.append(tuple(img)); return
        for c in range(n):
            if used[c] or deg[c] != deg[i]: continue
            if all(adj[i][j] == adj[c][img[j]] for j in range(i)):
                img[i] = c; used[c] = True; rec(i + 1); used[c] = False; img[i] = -1
    rec(0)
    return res


def main():
    os.makedirs(INST, exist_ok=True)
    cubes = latin_cubes(Q)
    print("q=4: lateinische Wuerfel der Ordnung 4 (OA(64;3,4,4) mit Spaltenordnung):", len(cubes))
    reduced = [c for c in cubes if all(c[x * 16] == x for x in range(4)) and all(c[y * 4] == y for y in range(4))
               and all(c[z] == z for z in range(4))]
    print("q=4: reduzierte Wuerfel:", len(reduced))
    oas = [cube_to_oa(c, Q) for c in cubes]
    for r in oas[:50]: assert is_oa(r, Q, 3)
    masks = [mask(r, Q) for r in oas]
    tabs = para_generators(Q, 4)
    orbs, comp = orbits(masks, tabs)
    G = 24 ** 5
    print("q=4: Paratopieklassen:", len(orbs), " (|S4 wr S4| = %d)" % G)
    red_idx = {masks[cubes.index(c)] for c in reduced}
    info = []
    for mem in orbs:
        rep = min(masks[i] for i in mem)
        nred = sum(1 for i in mem if masks[i] in red_idx)
        rows = sorted(rows_of(rep, Q, 4))
        prof = []
        for col in range(4):
            prof.append("".join(latin_square_type(derived(rows, col, v), Q)[0] for v in range(4)))
        info.append(dict(size=len(mem), aut=G // len(mem), nred=nred, rows=rows, prof=prof))
    # Nummerierung wie im GDR-Bericht: nach (|Aut|, Profil)
    def gdr_key(c):
        nV = sum(p.count("V") for p in c["prof"])
        allV = sum(1 for p in c["prof"] if p == "VVVV")
        return (-nV, allV, -c["aut"])
    info.sort(key=gdr_key)
    print("Klasse | Bahnlaenge | |Aut| | reduzierte Wuerfel | Profil je Richtung (Werte 0..3) | V/C gesamt")
    for i, c in enumerate(info, 1):
        nV = sum(p.count("V") for p in c["prof"])
        print("  %d | %6d | %5d | %2d | %s | %dV %dC" % (i, c["size"], c["aut"], c["nred"], " ".join(c["prof"]), nV, 16 - nV))
        assert c["size"] * c["aut"] == G
    # Automorphismen (direkt) und Ergaenzbarkeit
    for i, c in enumerate(info, 1):
        rows = c["rows"]
        auts = autoparatopisms(rows, Q)
        assert len(auts) == c["aut"], (len(auts), c["aut"])
        gens = generators_of(auts)
        E = conflict_edges(rows)
        degs = [0] * 64
        for a, b in E: degs[a] += 1; degs[b] += 1
        assert set(degs) == {18} and len(E) == 576
        dist = [0] * 5
        for a in rows:
            for b in rows:
                dist[sum(1 for u, v in zip(a, b) if u != v)] += 1
        assert all(x % 64 == 0 for x in dist)
        print("Klasse %d: Abstandsverteilung je Kreis (Abstand 0..4) = %s" % (i, tuple(x // 64 for x in dist)))
        cols = count_colorings(64, E, Q)
        xs = algorithm_x_completions(rows, Q)
        # jede Ergaenzung pruefen
        for s in cols:
            ext = [r + (s[j],) for j, r in enumerate(rows)]
            assert is_oa(ext, Q, 3)
        for sol in xs:
            sym = dict(sol)
            ext = [r + (sym[j],) for j, r in enumerate(rows)]
            assert is_oa(ext, Q, 3)
        assert len(cols) == len(xs)
        print("Klasse %d: |Aut| direkt = %d (%d Erzeuger); Konfliktgraph 64 Ecken, 576 Kanten, 18-regulaer; "
              "echte 4-Faerbungen = %d, Exaktueberdeckungen = %d, je als OA(64;3,5,4) geprueft -> %s"
              % (i, len(auts), len(gens), len(cols), len(xs), "ERGAENZBAR" if cols else "NICHT ergaenzbar"))
        write_instance(os.path.join(INST, "q4_k%d_voll.txt" % i), 64, Q, E, gens,
                       "q=4 Klasse %d voll: 64 Kreise, Werte Fin 4" % i)
        with open(os.path.join(INST, "q4_k%d_rows.txt" % i), "w") as fh:
            for r in rows: fh.write(" ".join(map(str, r)) + "\n")
        # lokale Instanzen: die 16 Kreise durch einen Punkt (Spalte col, Wert val)
        for col in range(4):
            for val in range(4):
                sub = [j for j, r in enumerate(rows) if r[col] == val]
                pos = {j: a for a, j in enumerate(sub)}
                Es = [(pos[a], pos[b]) for a, b in E if a in pos and b in pos]
                typ = latin_square_type(derived(rows, col, val), Q)[0]
                write_instance(os.path.join(INST, "q4_k%d_lok_s%d_w%d.txt" % (i, col, val)), 16, Q, Es, [],
                               "q=4 Klasse %d lokal: Kreise durch Punkt (Spalte %d, Wert %d), Ableitung %s" % (i, col, val, typ))
    # Netzvertreter mit Symmetrie: Z4 (C) und Z2^2 (V)
    for name, lsq in (("C", lambda r, c: (r + c) % 4), ("V", lambda r, c: r ^ c)):
        cells = [(r, c, lsq(r, c)) for r in range(4) for c in range(4)]
        E = [(a, b) for a in range(16) for b in range(a + 1, 16)
             if sum(1 for u, v in zip(cells[a], cells[b]) if u == v) == 1]
        auts = graph_auts_small(16, E)
        gens = generators_of(auts)
        cl = count_colorings(16, E, Q)
        print("Netz %s (Lateinquadrat %s): Latin-Quadrat-Graph 16 Ecken, %d Kanten, |Aut(Graph)| = %d, echte 4-Faerbungen = %d"
              % (name, "Z4" if name == "C" else "Z2^2", len(E), len(auts), len(cl)))
        write_instance(os.path.join(INST, "netz_%s.txt" % name), 16, Q, E, gens,
                       "Netz %s: Latin-Quadrat-Graph der Ordnung 4" % name)


if __name__ == "__main__":
    main()
