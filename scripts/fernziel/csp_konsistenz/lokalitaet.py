#!/usr/bin/env python3
"""Lokalitaet der Widerlegung (je Bahn der Punktmengen unter Aut der Klasse ein Vertreter): Teilinstanzen auf Vereinigungen von Netzen (Kreise durch einen Punkt
(Spalte, Wert)) einer Klasse, Stufe k, alle Primzahlen <= 4. Eine widerlegte Teilinstanz widerlegt die volle
Instanz auf derselben Stufe (Einschraenkung einer Loesung des Systems ist eine Loesung des Teilsystems).
Aufruf: lokalitaet.py <klasse> <k> <anzahl punkte: 1 oder 2>. Nur Standardbibliothek + ./konsistenz."""
import sys, os, itertools, subprocess
from klassen import conflict_edges, latin_square_type, derived, write_instance, autoparatopisms


def colorable(n, edges, d):
    """Gibt es eine echte d-Faerbung? (Rueckverfolgung, Abbruch bei der ersten.)"""
    adj = [set() for _ in range(n)]
    for a, b in edges: adj[a].add(b); adj[b].add(a)
    col = [-1] * n

    def rec():
        best = -1; bestopts = None
        for v in range(n):
            if col[v] >= 0: continue
            used = {col[u] for u in adj[v] if col[u] >= 0}
            opts = [c for c in range(d) if c not in used]
            if bestopts is None or len(opts) < len(bestopts):
                best, bestopts = v, opts
        if best < 0: return True
        for c in bestopts:
            col[best] = c
            if rec(): return True
            col[best] = -1
        return False
    return rec()

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    c, k, npts = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rows = [tuple(map(int, l.split())) for l in open(os.path.join(HERE, "inst", "q4_k%d_rows.txt" % c))]
    E = conflict_edges(rows)
    pts = [(col, v) for col in range(4) for v in range(4)]
    typ = {(col, v): latin_square_type(derived(rows, col, v), 4)[0] for (col, v) in pts}
    tmp = os.path.join(HERE, "inst", "_lok_%d_%d_%d.txt" % (c, k, npts))
    # Bahnen der Punktmengen unter der Automorphismengruppe der Klasse: nur Vertreter rechnen
    net = {P: frozenset(j for j, r in enumerate(rows) if r[P[0]] == P[1]) for P in pts}
    back = {v: P for P, v in net.items()}
    auts = autoparatopisms(rows, 4)
    pmaps = [{P: back[frozenset(g[j] for j in net[P])] for P in pts} for g in auts]
    seen = set(); reps = []
    for P in itertools.combinations(pts, npts):
        key = frozenset(P)
        if key in seen: continue
        orb = {frozenset(pm[x] for x in P) for pm in pmaps}
        seen |= orb
        reps.append((P, len(orb)))
    assert sum(o for _, o in reps) == len(list(itertools.combinations(pts, npts)))
    stat = {}
    for P, osz in reps:
        sub = [j for j, r in enumerate(rows) if any(r[col] == v for (col, v) in P)]
        pos = {j: a for a, j in enumerate(sub)}
        Es = [(pos[a], pos[b]) for a, b in E if a in pos and b in pos]
        write_instance(tmp, len(sub), 4, Es, [], "Teilinstanz")
        out = subprocess.run([os.path.join(HERE, "konsistenz"), tmp, str(k)], capture_output=True, text=True, check=True).stdout
        res = [l for l in out.splitlines() if l.startswith("ERGEBNIS")][0]
        ver = "VERWORFEN" in res
        same = len(set(col for col, v in P)) == 1
        fb = colorable(len(sub), Es, 4)
        assert not (ver and fb)  # Soundness: widerlegt => nicht faerbbar
        key = ("".join(sorted(typ[p] for p in P)), "gleiche Richtung" if same else "verschiedene Richtungen", len(sub))
        stat.setdefault(key, [0, 0, 0, 0])
        stat[key][0 if ver else 1] += osz
        stat[key][2] += 1
        if fb: stat[key][3] += osz
    os.remove(tmp)
    print("Klasse %d, k=%d, Vereinigungen von %d Netz(en):" % (c, k, npts))
    for key in sorted(stat):
        print("   Typen %s, %s, %d Kreise: verworfen %d, nicht verworfen %d; 4-faerbbar %d (%d Bahnvertreter gerechnet)"
              % (key[0], key[1], key[2], stat[key][0], stat[key][1], stat[key][3], stat[key][2]))


if __name__ == "__main__":
    main()
