#!/usr/bin/env python3
"""Positiv- und Negativkontrollen für check_mds_q9.py (nur Standardbibliothek, Zufall mit festem Startwert).
K1 Invarianz: zufällige Äquivalenz (Spaltenpermutation, Symbolpermutation je Spalte) auf Klassen mit <= 729 Wörtern;
   G muss gleich bleiben (für additive Klassen wird G hier ohne Transitivitätsabkürzung über alle Wörter berechnet).
   Bei größeren additiven Klassen: L an 3 zufälligen Wörtern der umbenannten Kopie = L am ersten Wort des Originals.
K2 Negativ: ein geändertes Symbol zerstört die MDS-Eigenschaft; eine umbenannte additive Klasse ist in der neuen
   Beschriftung kein Unterraum mehr; eine nicht additive Klasse ist kein GF(3)-Unterraum; eine umbenannte Kopie einer
   Klasse wäre vom Trennkriterium (gleiches G) nicht getrennt; die Zeugen der Nichtadditivität greifen bei additiven
   Klassen nicht (L an zufälligen Wortpaaren gleich)."""
import os, sys, json, random
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import check_mds_q9 as CK
rng = random.Random(20261221)
meta = json.load(open(os.path.join(D, "classes.json")))
def relabel(W, n):
    cp = list(range(n)); rng.shuffle(cp)
    sp = [rng.sample(range(9), 9) for _ in range(n)]
    return sorted(tuple(sp[i][w[cp[i]]] for i in range(n)) for w in W)
fails = 0
def ok(c, msg):
    global fails
    print(("  ok    " if c else "  FEHLER ") + msg); fails += (not c)
print("K1 Invarianz unter zufälliger Äquivalenz")
for e in meta:
    n, k = e["n"], e["k"]
    small = e["N"] <= 729
    if not (small and (e["n"] in (6, 10) or k >= 3)) and e["N"] < 6561: continue   # Auswahl: Zellen n=6,10 bei k=2, alle k>=3
    _, W = CK.load(os.path.join(D, e["file"])); V = relabel(W, n)
    if small:
        ok(CK.global_inv(V, n, k, False) == e["invariant"], f"{e['id']}: G nach Umbenennung gleich (alle Wörter)")
    elif e["status"] != "nicht additiv":
        L0 = CK.local_inv(W, n, k, W[0])
        ok(all(CK.local_inv(V, n, k, rng.choice(V)) == L0 for _ in range(3)), f"{e['id']}: L an 3 Zufallswörtern = L(x0)")
print("K2 Negativkontrollen")
e = next(x for x in meta if x["id"] == "n07k3-01"); _, W = CK.load(os.path.join(D, e["file"]))
W2 = list(W); w = list(W2[5]); w[3] = (w[3] + 1) % 9; W2[5] = tuple(w)
ok(not CK.is_mds(sorted(set(W2)), 7, 3) or len(set(W2)) < len(W2), "n07k3-01 mit einem geänderten Symbol: nicht MDS")
ok(not CK.is_additive(relabel(W, 7), 3), "n07k3-01 umbenannt: kein GF(3)-Unterraum in neuer Beschriftung")
L0 = CK.local_inv(W, 7, 3, W[0])
ok(all(CK.local_inv(W, 7, 3, rng.choice(W)) == L0 for _ in range(5)), "n07k3-01 (linear): L an 5 Zufallswörtern gleich")
for cid in ("n07k3-05", "n08k3-04", "n10k5-03"):
    e = next(x for x in meta if x["id"] == cid); _, W = CK.load(os.path.join(D, e["file"]))
    ok(not CK.is_additive(W, e["k"]) and not CK.is_linear(W, e["k"]), f"{cid} (nicht additiv): kein Unterraum in abgelegter Beschriftung")
for cid in ("n06k2-10", "n08k3-04"):
    e = next(x for x in meta if x["id"] == cid); _, W = CK.load(os.path.join(D, e["file"]))
    ok(CK.global_inv(relabel(W, e["n"]), e["n"], e["k"], False) == e["invariant"],
       f"{cid}: umbenannte Kopie hätte gleiches G, Trennkriterium würde die Kopie nicht trennen")
print("Kontrollen:", "BESTANDEN" if not fails else f"{fails} FEHLER")
sys.exit(1 if fails else 0)
