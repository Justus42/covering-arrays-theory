"""Symmetriereduktion an der Wurzel für den Schritt (6,9^2,5) -> (7,9^3,5) (allgemein: Schicht X -> Vereinigung U).
G = Aut(X) (nauty-Erzeuger auf dem Codegraphen) wirkt auf Kandidaten und t-Muster. Jede Lösung U enthält genau eine
Zeile r durch die Wurzelspalte c0; mit g in Stab_G(c0) ist gU wieder Lösung mit g r durch c0 und liefert einen
äquivalenten Code. Also genügt je Bahn von Stab_G(c0) auf den Zeilen durch c0 ein Vertreter; markierte Zahlen
werden mit der Bahnlänge gewichtet. Bahnen von Stab(c0) auf Zeilen durch c0 = Bahnen von G auf Paaren (c, r) mit c
in der G-Bahn von c0 (Paar = Eintrag (Zeile, t-Menge), da jede Zeile genau eine Spalte je t-Menge hat).
c0 wird als Spalte gewählt, deren Stabilisator am wenigsten Zeilenbahnen hat."""
import itertools
from species import code_graph
from nautyutil import aut

class UF:
    def __init__(s, n): s.p = list(range(n))
    def f(s, x):
        p = s.p
        while p[x] != x:
            p[x] = p[p[x]]; x = p[x]
        return x
    def u(s, a, b):
        a, b = s.f(a), s.f(b)
        if a != b: s.p[a] = b

def word_actions(X, k, q):
    N = len(X)
    perms, grp = aut(*code_graph(X, k, q))
    acts = []
    for p in perms:
        cm = [None] * k; sm = [[None] * q for _ in range(k)]
        for i in range(k):
            for s in range(q):
                v = p[N + i * q + s] - N; i2, s2 = divmod(v, q)
                assert cm[i] in (None, i2); cm[i] = i2; sm[i][s] = s2
        acts.append((cm, sm))
    return acts, grp

def apply(act, w):
    cm, sm = act; out = [0] * len(w)
    for i, s in enumerate(w): out[cm[i]] = sm[i][s]
    return tuple(out)

def root_reduction(X, C, q, k, t, log=print):
    """Liefert (rows, ncols, c0, reps, weights, info): rows = Spaltenlisten je Kandidat (Form R), c0 Wurzelspalte,
    reps = Vertreterzeilen durch c0, weights[r] = Länge der Stab(c0)-Bahn von r."""
    subs = list(itertools.combinations(range(k), t)); sidx = {S: i for i, S in enumerate(subs)}
    qt = q ** t
    cmap, rows = {}, []
    for w in C:
        r = []
        for si, S in enumerate(subs):
            v = 0
            for i in S: v = v * q + w[i]
            r.append(cmap.setdefault(si * qt + v, len(cmap)))
        rows.append(r)
    ncols = len(cmap)
    acts, grp = word_actions(X, k, q)
    Xs = set(map(tuple, X)); cidx = {tuple(w): i for i, w in enumerate(C)}
    nsub = len(subs)
    # Erzeuger auf Zeilen und t-Mengen
    rimg, simg = [], []
    for a in acts:
        assert {apply(a, w) for w in X} == Xs, "Erzeuger bildet X nicht auf X ab"
        rimg.append([cidx[apply(a, w)] for w in C])
        cm = a[0]; simg.append([sidx[tuple(sorted(cm[i] for i in S))] for S in subs])
    # Bahnen auf Einträgen (Zeile, t-Menge) und auf Spalten
    nE = len(C) * nsub
    ue, uc = UF(nE), UF(ncols)
    for ri, si in zip(rimg, simg):
        for r in range(len(C)):
            r2 = ri[r]
            for s in range(nsub):
                s2 = si[s]
                ue.u(r * nsub + s, r2 * nsub + s2)
                uc.u(rows[r][s], rows[r2][s2])
    corb = {}
    for c in range(ncols): corb.setdefault(uc.f(c), []).append(c)
    eorb_of_col = {}   # Spaltenbahn -> Menge der Eintragsbahnen
    esize = {}
    for r in range(len(C)):
        for s in range(nsub):
            e = ue.f(r * nsub + s); esize[e] = esize.get(e, 0) + 1
            eorb_of_col.setdefault(uc.f(rows[r][s]), set()).add(e)
    best = min(corb, key=lambda o: (len(eorb_of_col.get(o, ())), -len(corb[o])))
    O = corb[best]; c0 = O[0]
    reps, weights = [], {}
    seen = set()
    for r in range(len(C)):
        for s in range(nsub):
            if rows[r][s] == c0:
                e = ue.f(r * nsub + s)
                assert esize[e] % len(O) == 0
                if e not in seen:
                    seen.add(e); reps.append(r); weights[r] = esize[e] // len(O)
    deg = sum(1 for r in range(len(C)) for s in range(nsub) if rows[r][s] == c0)
    assert sum(weights.values()) == deg
    info = f"|Aut(X)|={grp}, Spaltenbahnen {len(corb)}, Wurzelspalte: Bahnlänge {len(O)}, Zeilen {deg}, Vertreter {len(reps)}"
    log("  Symmetrie: " + info)
    return rows, ncols, c0, reps, weights, info
