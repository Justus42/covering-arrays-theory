"""Lineare Vergleichsklassen für die Kette t = 7 (q = 9): [7,3,5]_9 und [8,4,5]_9 direkt über Bögen
(linear_arcs.py), [9,5,5]_9 und [10,6,5]_9 als Dualcodes aller Bögen-Bahnvertreter von [9,4,6]_9 bzw. [10,4,7]_9.
Reduktion der Bögen (mit Standardrahmen) vor dem Hashen: Bahnen unter Koordinatenpermutationen (Stabilisator
des Rahmens in PGL, Untergruppe S_(n+1)) und Frobenius x -> x^3; äquivalente Bögen liefern äquivalente Codes
(auch Dualcodes), die Reduktion ist also verlustfrei. Ergebnis: lin7.json {k: {hash: Herkunft}}."""
import json, itertools
from linear_arcs import linear_classes, setup
import linear_arcs
from species import code_graph
from nautyutil import canon_hash
q = 9
F = setup(q); add, mul, inv, neg = F
frob = [mul[mul[x][x]][x] for x in range(q)]

def norm(p):
    nz = next(x for x in p if x); iv = inv[nz]
    return tuple(mul[iv][x] for x in p)

def orbit_key(arc):
    n1 = len(arc[0]); best = None
    for perm in itertools.permutations(range(n1)):
        for fr in (False, True):
            img = sorted(norm(tuple((frob[p[i]] if fr else p[i]) for i in perm)) for p in arc)
            img = tuple(img)
            if best is None or img < best: best = img
    return best

def systematic(code_words, k, n):
    G = [list(code_words[q ** (n - 1 - i)]) for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if G[i][c]); G[c], G[p] = G[p], G[c]
        iv = inv[G[c][c]]; G[c] = [mul[iv][x] for x in G[c]]
        for i in range(n):
            if i != c and G[i][c]:
                f = neg[G[i][c]]; G[i] = [add[a][mul[f][b]] for a, b in zip(G[i], G[c])]
    return G

def dual_code(G, k, n):
    A = [row[n:] for row in G]
    H = [[neg[A[i][j]] for i in range(n)] + [1 if jj == j else 0 for jj in range(k - n)] for j in range(k - n)]
    words = []
    for msg in itertools.product(range(q), repeat=k - n):
        w = [0] * k
        for a, row in zip(msg, H):
            if a: w = [add[x][mul[a][y]] for x, y in zip(w, row)]
        words.append(tuple(w))
    return words

out = {}
for (n, k) in ((3, 7), (4, 8)):
    h, na = linear_classes(q, n - 1, k, orbit_key)
    out[k] = {x: f"[{k},{n}] direkt ({na} Bögen)" for x in h}
    print(f"[{k},{n},{k-n+1}]_9: {len(h)} Klassen aus {na} Bögen mit Rahmen", flush=True)
for (n, k) in ((4, 9), (4, 10)):
    # alle Bahnvertreter behalten (kein Zusammenfassen nach Primal-Hash), dann Dualcodes hashen
    store = []
    orig = linear_arcs.canon_hash
    linear_arcs.canon_hash = lambda *a, _c=[0]: (_c.__setitem__(0, _c[0] + 1), _c[0])[1]
    linear_arcs.code_graph = lambda code, k, q: (store.append(code), 0, 0)
    h, na = linear_classes(q, n - 1, k, orbit_key)
    linear_arcs.canon_hash = orig; linear_arcs.code_graph = code_graph
    res = {}
    for code in store:
        D = dual_code(systematic(code, k, n), k, n)
        assert len(D) == q ** (k - n) and len(set(D)) == len(D)
        res.setdefault(canon_hash(*code_graph(D, k, q)), f"dual zu [{k},{n}]")
    out[k] = res
    print(f"[{k},{k-n},{n+1}]_9 als Dualcodes von {len(store)} Bogen-Bahnvertretern ({na} Bögen mit Rahmen): {len(res)} Klassen", flush=True)
json.dump(out, open("lin7.json", "w"))
