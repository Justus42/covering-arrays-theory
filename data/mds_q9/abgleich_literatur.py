#!/usr/bin/env python3
"""Abgleich des Datensatzes mit bekannten Fällen (nur Standardbibliothek, nutzt die Funktionen von check_mds_q9.py).
A1 Ball-Gamboa-Lavrauw (BGL), arXiv:2012.06183v1, §6: der additive, nicht lineare (8, 9^3, 6)_9-Code
   C = {(x, y, z, x+y+z, x+e^3y+y^3+e^3z-e^2z^3, x+e^3y-y^3+e^3z+e^2z^3, x+ey-e^2y^3+ez+z^3, x+ey+e^2y^3+ez-z^3)},
   e primitiv mit e^2 = e+1. Wird hier gebaut und Wort für Wort mit der Datei verglichen; Punktieren ergibt (7,9^3,5).
A2 Doppelt erweiterte RS-Codes [10, k, 11-k]_9 (k = 2..6) und Glynns 10-Bogen in PG(4,9): MDS, linear, und welche
   Klasse dieselbe Invariante G hat (G trennt innerhalb der Zelle; "gleich" heißt: dieselbe Klasse, sofern die
   Zelle vollständig ist).
A3 Klassenzahlen gegen BGL Tab. 3 (Bögen von Punkten in PG(2,9) / von Geraden in PG(5,3)) und Tab. 4 (PG(1,9) /
   PG(3,3)): linear = Punktbögen, additiv = Geradenbögen. BGL zählen bis auf PΓL-Äquivalenz; für additive MDS-Codes
   fällt das mit der Äquivalenz des Datensatzes zusammen (Begründung: LITERATURWACHE_324_325_CHATGPT.md §4.1).
   Außerdem: BGL (Text vor Tab. 4): additiv nicht linear mit k >= 3, d >= 4 nur (7,9^3,5), (8,9^3,6) und Duale."""
import os, sys, json, itertools
from collections import Counter
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import check_mds_q9 as CK
M, A, P = CK.gmul, CK.gadd, CK.gpow
meta = json.load(open(os.path.join(D, "classes.json")))
byid = {e["id"]: e for e in meta}
fails = 0
def ok(c, msg):
    global fails
    print(("  ok    " if c else "  WIDERSPRUCH ") + msg); fails += (not c)

print("A1 BGL-Code (8, 9^3, 6)_9")
e = next(s for s in range(9) if M(s, s) == A(s, 1) and len({P(s, j) for j in range(8)}) == 8)
neg = lambda s: M(2, s)
def S(*xs):
    r = 0
    for x in xs: r = A(r, x)
    return r
e2, e3 = P(e, 2), P(e, 3)
B = sorted((x, y, z, S(x, y, z), S(x, M(e3, y), P(y, 3), M(e3, z), neg(M(e2, P(z, 3)))),
            S(x, M(e3, y), neg(P(y, 3)), M(e3, z), M(e2, P(z, 3))), S(x, M(e, y), neg(M(e2, P(y, 3))), M(e, z), P(z, 3)),
            S(x, M(e, y), M(e2, P(y, 3)), M(e, z), neg(P(z, 3)))) for x, y, z in itertools.product(range(9), repeat=3))
ok(CK.is_mds(B, 8, 3) and CK.is_additive(B, 3) and not CK.is_linear(B, 3), "BGL-Code: MDS, GF(3)-Unterraum, kein GF(9)-Unterraum")
_, W = CK.load(os.path.join(D, byid["n08k3-01"]["file"]))
ok(W == B, "BGL-Code = Datei n08k3-01 (wortgleich)")
cell = [x for x in meta if (x["n"], x["k"]) == (8, 3)]
GB = CK.global_inv(B, 8, 3, True)
ok([x["id"] for x in cell if x["invariant"] == GB] == ["n08k3-01"], "Invariante des BGL-Codes nur bei n08k3-01")
_, W7 = CK.load(os.path.join(D, byid["n07k3-03"]["file"]))
ok(W7 == CK.derive(B, ["P 0"]), "BGL-Code, Spalte 0 punktiert = Datei n07k3-03 (additiv nicht linear, (7,9^3,5))")

print("A2 RS-Codes und Glynn")
pts = list(range(9))
for k in range(2, 7):
    W = sorted(tuple([S(*[M(c[j], P(x, j)) for j in range(k)]) for x in pts] + [c[k - 1]]) for c in itertools.product(range(9), repeat=k))
    G = CK.global_inv(W, 10, k, True)
    hit = [x["id"] for x in meta if (x["n"], x["k"]) == (10, k) and x["invariant"] == G]
    ok(CK.is_mds(W, 10, k) and CK.is_linear(W, k) and len(hit) == 1, f"RS [10,{k},{11-k}]_9: MDS, linear, Invariante = {hit}")
eta = next(s for s in range(9) if P(s, 4) == 2)
arc = [(1, x, A(P(x, 2), M(eta, P(x, 6))), P(x, 3), P(x, 4)) for x in pts] + [(0, 0, 0, 0, 1)]
W = sorted(tuple(S(*[M(c[i], p[i]) for i in range(5)]) for p in arc) for c in itertools.product(range(9), repeat=5))
G = CK.global_inv(W, 10, 5, True)
hit = [x["id"] for x in meta if (x["n"], x["k"]) == (10, 5) and x["invariant"] == G]
GR = CK.global_inv(sorted(tuple([S(*[M(c[j], P(x, j)) for j in range(5)]) for x in pts] + [c[4]]) for c in itertools.product(range(9), repeat=5)), 10, 5, True)
ok(CK.is_mds(W, 10, 5) and CK.is_linear(W, 5) and len(hit) == 1 and G != GR, f"Glynns 10-Bogen (eta^4 = -1): MDS, linear, von RS verschieden, Invariante = {hit}")

print("A3 Klassenzahlen gegen BGL Tab. 3/4 (linear, additiv)")
bgl = {(n, 3): v for n, v in zip(range(7, 11), [(3, 4), (2, 3), (1, 1), (1, 1)])}
bgl.update({(n, 2): v for n, v in zip(range(6, 11), [(2, 5), (1, 4), (1, 3), (1, 2), (1, 2)])})
cnt = Counter()
for x in meta:
    cnt[(x["n"], x["k"], "L")] += x["status"] == "linear"; cnt[(x["n"], x["k"], "A")] += x["status"] != "nicht additiv"
for (n, k), (l, a) in sorted(bgl.items()):
    ok((cnt[(n, k, "L")], cnt[(n, k, "A")]) == (l, a), f"({n}, 9^{k}): linear {cnt[(n, k, 'L')]} (BGL {l}), additiv {cnt[(n, k, 'A')]} (BGL {a})")
extra = sorted({(x["n"], x["k"]) for x in meta if x["status"] == "additiv" and x["k"] >= 3})
ok(extra == [(7, 3), (8, 3)], f"additiv nicht linear mit k >= 3 nur in {extra} (BGL: (7,9^3,5), (8,9^3,6))")
ok(not any(x["n"] == 11 for x in meta), "keine Klasse der Länge 11 (BGL Thm. 16 für additive Codes; hier ohne Annahme, Nr. 317-330)")
print("Abgleich:", "keine Widersprüche" if not fails else f"{fails} WIDERSPRÜCHE")
sys.exit(1 if fails else 0)
