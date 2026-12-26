"""Satz F3 (q = 3^h): reine 1-Phantome, deren blockierte Richtungen alle Quadrate != 0 enthalten.

  python3 satz_f3.py q [q ...]

Nach den Schritten 1-3 des Beweises hat jedes solche Phantom mit Zentrum 0 die Normalform
  W(w0, eps) = {+-eps*(y0/d - x0)*(1, d) : d Quadrat} u {+-w0},   w0 = (x0, y0) nicht auf Q, eps != 0.
Das Skript laeuft ueber alle (w0, eps) (eps bis auf Vorzeichen), prueft die Phantomeigenschaft
direkt (ohne Loeser) und an jedem Fund die Zwischenschritte: W = -W, genau zwei Punkte ausserhalb Q,
V_{c,i} = Graph(c x^(3^i)) transversal fuer alle Quadrate c und alle i (Lemma A), Normalform (Schritt 3).
Nur Standardbibliothek."""
import sys
from ff import GF

def run(q):
    F = GF(q); mul, inv, neg, sub = F.mul, F.inv, F.neg, F.sub
    assert F.p == 3
    sq = sorted(set(mul[x][x] for x in range(1, q))); sqs = set(sq)
    half = [e for e in range(1, q) if e < neg[e]]
    def is_phantom(W):
        if len(W) != q + 1 or (0, 0) in W: return False
        for d in sq:
            cnt = [0] * q
            for (a, b) in W: cnt[sub[b][mul[d][a]]] += 1
            if cnt[0] != 2 or any(c != 1 for c in cnt[1:]): return False
        return True
    found = set(); cand = 0
    for x0 in range(q):
        for y0 in range(q):
            if (x0, y0) == (0, 0): continue
            if x0 and mul[y0][inv[x0]] in sqs: continue
            for eps in half:
                cand += 1
                W = {(x0, y0), (neg[x0], neg[y0])}; ok = True
                for d in sq:
                    xd = mul[eps][sub[mul[y0][inv[d]]][x0]]
                    if xd == 0: ok = False; break
                    W.add((xd, mul[xd][d])); W.add((neg[xd], neg[mul[xd][d]]))
                if not ok or len(W) != q + 1: continue
                cnt = [0] * q                              # Schnelltest an d = 1
                for (a, b) in W: cnt[sub[b][a]] += 1
                if cnt[0] != 2 or any(c != 1 for c in cnt[1:]): continue
                if is_phantom(W): found.add(frozenset(W))
    typ = {"Achse": 0, "allgemein": 0}
    for W in found:
        assert all((neg[a], neg[b]) in W for (a, b) in W)
        offs = [(a, b) for (a, b) in W if a == 0 or mul[b][inv[a]] not in sqs]
        assert len(offs) == 2
        for i in range(F.h):
            for c in sq:
                cnt = [0] * q
                for (a, b) in W: cnt[sub[b][mul[c][F.pw(a, 3 ** i)]]] += 1
                assert cnt[0] == 2 and all(v == 1 for v in cnt[1:])
        typ["Achse" if (offs[0][0] == 0 or offs[0][1] == 0) else "allgemein"] += 1
    print(f"q={q}: Kandidaten (w0, eps) = {cand}; reine Phantome mit B >= Quadrate: {len(found)}"
          + (f"; Typen {typ}; Zwischenschritte an allen Funden ok" if found else ""))
    return found

def zaehle_summen(q):
    """Zahl der geordneten Paare (d', d'') verschiedener Quadrate != d mit d' + d'' = -d (fuer d = 1)."""
    F = GF(q); sq = set(F.mul[x][x] for x in range(1, q))
    e = F.neg[1]
    return sum(1 for a in sq for b in sq if a != b and a != 1 and b != 1 and F.add[a][b] == e)

if __name__ == "__main__":
    for q in map(int, sys.argv[1:]):
        run(q)
        print(f"   Achsenfall: Paare verschiedener Quadrate d', d'' != 1 mit d' + d'' = -1: {zaehle_summen(q)}")
