"""Fallzerlegung fuer den Stapelwuerfel C0 = {0,1,2} durch s = 0 (Bericht §3).

Rohbelegungen: Teilmengen S0 von [q]^3 mit s = 000 in S0, die die Bedingungen von C0 erfuellen,
soweit sie nur C0 betreffen:
  (E) keine Gerade von C0 mit zwei Zeilen; jede der 3q Ebenen mindestens eine Zeile;
  Grenzprofil g (g aus --heavy): je Klasse genau eine Ebene mit g Zeilen, sonst genau 1;
  s auf keiner schweren Ebene; (T) fuer Punkte w von C0 ausserhalb S0 hoechstens T besetzte
  Wuerfelachsen (untere Schranke fuer t_w, also Obermenge der echten Einschraenkungen).
Da die Ebenen x_c = 0 nur s tragen, sind alle anderen Zeilen in {1..q-1}^3.
Gruppe G0: Tausch der Spalten 0 und 1 und Wertepermutationen (fest 0) in Spalten 0, 1, 2.
Sie erhaelt die CNF fuer --stack 1 (Bericht §3).
Methode A: Normierung der schweren Ebenen auf Wert 1, dann Minimum ueber die Restgruppe
           (S_{q-2} je Spalte, Spaltentausch).
Methode B: alle Rohbelegungen, Bahnen per Union-Find mit Erzeugern der vollen Gruppe G0.
Ausgabe: Anzahlen, Vergleich A = B, und je Bahn eine Fix-Datei faelle/<name>.fix
(alle q^3 Punkte von C0 als +wort / -wort, Wort der Laenge q+2).
"""
import argparse
import os
import sys
from itertools import combinations, permutations, product


def configs(q, g, T):
    pts = list(product(range(1, q), repeat=3))
    m = q + g - 2  # Zeilen ausser s
    out = []

    def ok_partial(chosen, p):
        for r in chosen:
            if sum(a != b for a, b in zip(r, p)) == 1:
                return False
        return True

    def rec(start, chosen):
        if len(chosen) == m:
            S = [(0, 0, 0)] + chosen
            for c in range(3):
                cnt = [0] * q
                for r in S:
                    cnt[r[c]] += 1
                if cnt[0] != 1 or sorted(cnt[1:]) != [1] * (q - 2) + [g]:
                    return
            Ss = set(S)
            for w in product(range(q), repeat=3):
                if w in Ss:
                    continue
                t = 0
                for i in range(3):
                    if any(w[:i] + (v,) + w[i + 1:] in Ss for v in range(q) if v != w[i]):
                        t += 1
                if t > T:
                    return
            out.append(frozenset(chosen))
            return
        for k in range(start, len(pts)):
            p = pts[k]
            if ok_partial(chosen, p):
                # Spaltenzaehlung beschraenken
                if all(sum(1 for r in chosen if r[c] == p[c]) + 1 <= g for c in range(3)):
                    rec(k + 1, chosen + [p])
    rec(0, [])
    return out


def act(cfg, swap, perms):
    res = []
    for r in cfg:
        r2 = (r[1], r[0], r[2]) if swap else r
        res.append(tuple(perms[c][r2[c]] for c in range(3)))
    return frozenset(res)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("--heavy", default="2")
    ap.add_argument("--T", type=int, default=2)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    q = a.q
    reps = []
    for g in sorted(int(t) for t in a.heavy.split(",")):
        raw = configs(q, g, a.T)
        # Methode B: Union-Find
        idx = {c: i for i, c in enumerate(raw)}
        par = list(range(len(raw)))

        def find(i):
            while par[i] != i:
                par[i] = par[par[i]]
                i = par[i]
            return i
        ident = [list(range(q)) for _ in range(3)]
        gens = [(True, ident)]
        for c in range(3):
            for v in range(1, q - 1):
                pm = [list(range(q)) for _ in range(3)]
                pm[c][v], pm[c][v + 1] = v + 1, v
                gens.append((False, pm))
        for c in raw:
            for sw, pm in gens:
                d = act(c, sw, pm)
                assert d in idx, "Gruppe fuehrt aus der Menge heraus"
                ra, rb = find(idx[c]), find(idx[d])
                if ra != rb:
                    par[ra] = rb
        orbB = {}
        for i, c in enumerate(raw):
            orbB.setdefault(find(i), []).append(c)
        # Methode A: schwere Ebenen auf Wert 1, Minimum ueber Restgruppe
        def heavyval(c, col):
            cnt = [0] * q
            for r in c:
                cnt[r[col]] += 1
            return max(range(1, q), key=lambda v: cnt[v])
        rest = list(permutations(range(2, q)))
        canon = {}
        for c in raw:
            if any(heavyval(c, col) != 1 for col in range(3)):
                continue
            best = None
            for sw in (False, True):
                for p0 in rest:
                    for p1 in rest:
                        for p2 in rest:
                            pm = [[0, 1] + [0] * (q - 2) for _ in range(3)]
                            for col, pp in enumerate((p0, p1, p2)):
                                for v, w in zip(range(2, q), pp):
                                    pm[col][v] = w
                            key = tuple(sorted(act(c, sw, pm)))
                            if best is None or key < best:
                                best = key
            canon[best] = canon.get(best, 0) + 1
        repsA = sorted(canon)
        # Vergleich: jede A-Bahn trifft genau eine B-Bahn und umgekehrt
        hitB = {}
        for key in repsA:
            hitB.setdefault(find(idx[frozenset(key)]), []).append(key)
        assert len(hitB) == len(orbB) == len(repsA), (len(hitB), len(orbB), len(repsA))
        print(f"g={g}: Rohbelegungen {len(raw)}, Bahnen Methode A {len(repsA)}, Methode B {len(orbB)}, "
              f"Bahngroessen {sorted(len(v) for v in orbB.values())}")
        for i, key in enumerate(repsA):
            reps.append((f"g{g}-{i:02d}", g, key))
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        n = q + 2
        for name, g, key in reps:
            S = {(0, 0, 0)} | set(key)
            with open(os.path.join(a.out, name + ".fix"), "w") as fh:
                for p in product(range(q), repeat=3):
                    w = "".join(map(str, p)) + "0" * (n - 3)
                    fh.write(("+" if p in S else "-") + w + "\n")
            print(name, " ".join("".join(map(str, r)) for r in sorted(S)))


if __name__ == "__main__":
    main()
