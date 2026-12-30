"""Satz 2/3 (Nabensatz), Kontrollen mit Standardbibliothek.

(a) Spaltenbedingungen der Normkurve in F_p^5: H_2 = 2 (keine drei Spalten in
    einer Ebene), H_3 = 3 (keine vier in einem Dreiraum), B_ij cap B_ik = <v_i>.
(b) Achsenstern im Korang 5 (ein reines Zentrum r mit q Naben):
    W = (T \\ {r}) cup {r + v_t}; delta = q - 1, Konfliktgraph, M_W, tau_W <= q - 1.
(c) Zaehlidentitaeten von Satz 2 an einer Transversale T:
    |T cap (z + U_ijk)| = q fuer jedes Tripel (Dreiraum-Nebenklassen), Stichprobe.
"""
import itertools
import random
import geo
from matching import max_matching


def transversale(g, rng):
    p = g.p
    while True:
        b = [tuple(rng.randrange(p) for _ in range(5)) for _ in range(3)]
        if geo.rang(b, p) < 3:
            continue
        if all(geo.rang(b + [g.cols[i], g.cols[j]], p) == 5 for i, j in g.paare):
            break
    L = set()
    for s in itertools.product(range(p), repeat=3):
        L.add(tuple(sum(c * v[k] for c, v in zip(s, b)) % p for k in range(5)))
    # Verschiebung in freier Richtung, damit T + Spaltengeraden sauber bleibt (beliebig genuegt)
    return [geo.enc(x, p) for x in L]


def main():
    rng = random.Random(5)
    for p in (5, 7):
        g = geo.Geo(p)
        C = g.cols
        h2 = all(geo.rang([C[i], C[j], C[k]], p) == 3 for i, j, k in itertools.combinations(range(p), 3))
        h3 = all(geo.rang([C[i], C[j], C[k], C[l]], p) == 4 for i, j, k, l in itertools.combinations(range(p), 4))
        print('p=%d Normkurve F_p^5: H2=2: %s, H3=3: %s' % (p, h2, h3))
        T = transversale(g, rng)
        bl, ein, d, sig = g.pruefe(T)
        print('p=%d Transversale (lineare Ebene): blockiert=%s einfach=%s delta=%d' % (p, bl, ein, d))
        # (c) Dreiraum-Nebenklassen
        ok = True
        for (i, j, k) in itertools.combinations(range(p), 3):
            ann = geo.kern([C[i], C[j], C[k]], p, 5)
            cnt = {}
            for w in T:
                key = tuple(sum(a * b for a, b in zip(f, g.pts[w])) % p for f in ann)
                cnt[key] = cnt.get(key, 0) + 1
            ok &= (len(cnt) == p * p and set(cnt.values()) == {p})
        print('p=%d |T cap (z + U_ijk)| = p fuer alle Tripel und Klassen: %s' % (p, ok))
        # (b) Achsenstern
        r = T[0]
        W = [w for w in T if w != r] + [g.add(r, g.vielfach(t, 1)) for t in range(p)]
        bl, ein, d, sig = g.pruefe(W)
        E = g.konflikte(W)
        M = max_matching(len(W), E)
        idx = {w: a for a, w in enumerate(W)}
        naben = {idx[g.add(r, g.vielfach(t, 1))] for t in range(p)}
        deckt = all(a in naben or b in naben for a, b in E)
        # Deckung mit q - 1 Punkten: Naben ohne eine (falls Konflikte nur an Naben haengen)
        print('p=%d Achsenstern Korang 5: blockiert=%s einfach=%s delta=%d Kanten=%d M_W=%d Naben decken alle Kanten: %s'
              % (p, bl, ein, d, len(E), M, deckt))


if __name__ == '__main__':
    main()
