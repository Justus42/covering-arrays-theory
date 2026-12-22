#!/usr/bin/env python3
"""Typ der Relationen auf genau vier Klassen (Lemma F im Bericht).

Fuer eine Relation f_1(c_1) + ... + f_4(c_4) = 0 auf einem 4-Netz ohne zyklisches Tripel sagt Lemma F:
die Zahl der bijektiven f_j ist 0, 3 oder 4; ist sie 0, so haben alle vier f_j dieselbe Autokorrelation
(Anzahl der Paare (a, b) mit f_j(a) - f_j(b) = x, fuer jedes x).
Geprueft an: den Zeugen der p = 7-Aufzaehlung (p7_zeugen.txt), allen 55 Fuenfeck-Schnitten (p = 11),
allen zyklenfreien 4-Teilnetzen der Familie Z(p) fuer p = 11, 13, 17 und allen zyklenfreien 4-Teilnetzen
eines Evans/Pott-Netzes der Ordnung 13 (darunter solche mit v = 2).
"""
import itertools, os
from collections import Counter
import numpy as np
import netz as N
import familie_z as Z
import bekannte as B

HERE = os.path.dirname(os.path.abspath(__file__))


def relations_mod_const(cls, p):
    """Basis von V modulo Konstanten, jede Komponente so normiert, dass f_j(0) = 0."""
    K = N.kernel(N.inc(cls, p), p)
    k = len(cls)
    rows = []
    for r in K:
        f = [[int(r[j * p + a]) for a in range(p)] for j in range(k)]
        f = [[(x - fj[0]) % p for x in fj] for fj in f]
        rows.append([x for fj in f for x in fj])
    R, piv = N.rref(np.array(rows), p)
    return [[list(map(int, r[j * p:(j + 1) * p])) for j in range(k)] for r in R]


def autocorr(f, p):
    c = [0] * p
    for a in range(p):
        for b in range(p):
            c[(f[a] - f[b]) % p] += 1
    return tuple(c)


def classify(cls, p):
    """Fuer alle Relationen (bis auf Skalar) eines 4-Netzes: (Zahl bijektiver f_j, Autokorrelationen gleich?)."""
    basis = relations_mod_const(cls, p)
    out = Counter()
    v = len(basis)
    if v == 0:
        return out
    for coef in itertools.product(range(p), repeat=v):
        lead = next((c for c in coef if c), None)
        if lead != 1:
            continue
        f = [[sum(c * b[j][a] for c, b in zip(coef, basis)) % p for a in range(p)] for j in range(4)]
        assert all(any(fj) for fj in f), "Relation auf weniger als vier Klassen"
        nb = sum(len(set(fj)) == p for fj in f)
        same = len({autocorr(fj, p) for fj in f}) == 1
        assert nb in (0, 3, 4) and (nb != 0 or same), (nb, same)
        out[(nb, same if nb == 0 else None)] += 1
    return out


def report(name, nets, p):
    tally = Counter()
    for cls in nets:
        assert N.is_net(cls, p) and not N.cyclic_triples(cls, p)
        t = classify(cls, p)
        tally[(N.v0(cls, p), tuple(sorted(t.items(), key=str)))] += 1
    for (v, t), n in sorted(tally.items(), key=str):
        desc = ", ".join(f"{cnt} x {nb} bijektiv" + (" (Autokorrelationen gleich)" if nb == 0 else "") for (nb, same), cnt in t)
        print(f"{name}: {n} Netze mit v = {v}; Relationen bis auf Skalar: {desc or 'keine'}")


def main():
    # p = 7: Zeuge ohne zyklisches Tripel
    blocks = open(os.path.join(HERE, "p7_zeugen.txt")).read().strip().split("# ")
    for b in blocks:
        if not b:
            continue
        head, *rows = b.strip().split("\n")
        cls = [[int(ch) for ch in r] for r in rows]
        if "zyklische Tripel 0" in head:
            report("p = 7, Zeuge der Aufzaehlung", [cls], 7)
    # p = 11: Fuenfeck-Schnitte
    words = [tuple(int(t) for t in line.split()) for line in open(os.path.join(HERE, "..", "p11_tripelzwang", "fuenfeck_11.txt"))]
    report("p = 11, Fuenfeck-Schnitte", [cls for I, key, cls in B.slices(words, 11, 1)], 11)
    # Familie Z(p)
    for p in (11, 13, 17):
        cls, S = Z.family(p)
        report(f"p = {p}, 4-Teilnetze von Z({p})", [N.sub(cls, T) for T in itertools.combinations(range(len(cls)), 4)], p)
    # Evans/Pott p = 13: erstes maximales Netz mit zyklenfreiem 4-Teilnetz mit v = 2
    p = 13
    cl, Q = B.max_cliques(p)
    done = False
    for S in sorted(cl):
        if all(a == b for a, b in S) or len(S) != 6:
            continue
        maps = [[0] * p] + [B.theta(a, b, p, Q) for a, b in S]
        full, ynet = B.nets_from_maps(maps, p)
        cyc = set(N.cyclic_triples(ynet, p))
        subs = [T for T in itertools.combinations(range(len(ynet)), 4) if not any(t in cyc for t in itertools.combinations(T, 3))]
        if any(N.v0(N.sub(ynet, T), p) == 2 for T in subs):
            print(f"p = 13, Evans/Pott-Clique {sorted(S)} (mit 0):")
            report("p = 13, zyklenfreie 4-Teilnetze dieses y-Netzes", [N.sub(ynet, T) for T in subs], p)
            done = True
            break
    assert done


if __name__ == "__main__":
    main()
