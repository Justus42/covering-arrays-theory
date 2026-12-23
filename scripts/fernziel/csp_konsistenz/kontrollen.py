#!/usr/bin/env python3
"""Kontrollen ungerader Ordnung: q = 3 und q = 5 (jede Laguerre-Fastebene ergaenzbar).

q = 3: OA(27; 3, 3, 3) = F_3^3 (einzige Klasse). q = 5: OA(125; 3, 5, 5) aus den Polynomen vom Grad <= 2
ueber F_5, ausgewertet in den 5 Punkten (nach Kokkala-Krotov-Oestergaard 2015, Thm III.7, einzige Klasse;
GDR-Bericht Abschnitt 1). Schreibt volle und lokale Instanzen mit Symmetrie-Erzeugern nach inst/ und zaehlt
die Ergaenzungen (echte q-Faerbungen) unabhaengig.
Nur Standardbibliothek.
"""
import itertools, os
from klassen import conflict_edges, count_colorings, is_oa, write_instance, generators_of

HERE = os.path.dirname(os.path.abspath(__file__))
INST = os.path.join(HERE, "inst")


def closure(gens, n):
    ident = tuple(range(n))
    G = {ident}; stack = [ident]
    while stack:
        a = stack.pop()
        for h in gens:
            b = tuple(h[a[i]] for i in range(n))
            if b not in G: G.add(b); stack.append(b)
    return G


def build(q, rows, maps, name):
    idx = {r: i for i, r in enumerate(rows)}
    n = len(rows)
    gens = [tuple(idx[m(r)] for r in rows) for m in maps]
    G = closure(gens, n)
    E = conflict_edges(rows)
    cols = count_colorings(n, E, q)
    for s in cols[:200]:
        assert is_oa([r + (s[j],) for j, r in enumerate(rows)], q, 3)
    print("q=%d: %s, %d Kreise, %d Kanten, Gruppe der Ordnung %d (%d Erzeuger), echte %d-Faerbungen = %d -> %s"
          % (q, name, n, len(E), len(G), len(gens), q, len(cols), "ergaenzbar" if cols else "NICHT ergaenzbar"))
    write_instance(os.path.join(INST, "q%d_voll.txt" % q), n, q, E, gens, "q=%d voll (%s)" % (q, name))
    # lokales Netz: Kreise durch den Punkt (Spalte 0, Wert 0)
    sub = [j for j, r in enumerate(rows) if r[0] == 0]
    pos = {j: a for a, j in enumerate(sub)}
    Es = [(pos[a], pos[b]) for a, b in E if a in pos and b in pos]
    stab = [g for g in G if all(rows[g[j]][0] == 0 for j in sub)]
    sgens = generators_of(sorted(set(tuple(pos[g[j]] for j in sub) for g in stab)))
    colsl = count_colorings(len(sub), Es, q)
    print("q=%d: lokales Netz (Spalte 0, Wert 0): %d Kreise, %d Kanten, Stabilisator der Ordnung %d, echte %d-Faerbungen = %d"
          % (q, len(sub), len(Es), len(set(tuple(pos[g[j]] for j in sub) for g in stab)), q, len(colsl)))
    write_instance(os.path.join(INST, "q%d_lok.txt" % q), len(sub), q, Es, sgens, "q=%d lokal (Spalte 0, Wert 0)" % q)


def main():
    os.makedirs(INST, exist_ok=True)
    # q = 3
    rows3 = list(itertools.product(range(3), repeat=3))
    maps3 = [lambda r: ((r[0] + 1) % 3, r[1], r[2]),
             lambda r: (r[1], r[0], r[2]),
             lambda r: (r[1], r[2], r[0]),
             lambda r: ((-r[0]) % 3, r[1], r[2])]
    build(3, rows3, maps3, "F_3^3")
    # q = 5: f = a + b x + c x^2, Spalten x = 0..4
    def ev(a, b, c): return tuple((a + b * x + c * x * x) % 5 for x in range(5))
    rows5 = [ev(a, b, c) for a in range(5) for b in range(5) for c in range(5)]
    assert is_oa(rows5, 5, 3)
    cw = [ev(1, 0, 0), ev(0, 1, 0), ev(0, 0, 1)]
    maps5 = [lambda r, c=c: tuple((r[i] + c[i]) % 5 for i in range(5)) for c in cw]
    maps5.append(lambda r: tuple((2 * v) % 5 for v in r))
    maps5.append(lambda r: tuple(r[(x + 1) % 5] for x in range(5)))
    maps5.append(lambda r: tuple(r[(2 * x) % 5] for x in range(5)))
    build(5, rows5, maps5, "Reed-Solomon, Grad <= 2")


if __name__ == "__main__":
    main()
