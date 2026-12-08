#!/usr/bin/env python3
"""R3R4-RECHNUNG Teil A1: Wortmodell M_k(q) per SAT mit DRAT-Zertifikat.

Modell (IDEEN_R3R4_BEWERTUNG_CLAUDE.md §2.4, K3): Woerter der Laenge <= k ueber L = {1..q-1};
gesucht Faerbung chi mit M Farben, so dass jede Familie {alpha x beta y gamma : x, y in L oder leer}
mit |alpha beta gamma| <= k-2 alle M Farben traegt.

Kodierung A ("direkt"): x_{w,c} (Wort w hat Farbe c), genau eine Farbe je Wort (ALO + paarweise AMO);
je minimale Familie F und Farbe c: OR_{w in F} x_{w,c}.
Kodierung B ("Ordnung", unabhaengige Gegenprobe): y_{w,c} <=> Farbe(w) >= c (Leiterkodierung);
"Farbe c in F" als OR_{w in F} (y_{w,c} AND NOT y_{w,c+1}) mit Hilfsvariablen.

Symmetriebrechung (Bericht §A1.2):
  --sym none   : nur Farbe(leer) = 0 (jede Faerbung laesst sich so umbenennen)
  --sym vp     : Wert-Praezedenz ueber die feste Wortordnung (Laenge, dann lexikografisch):
                 Farbe c > 0 darf an Wort i nur stehen, wenn c-1 an einem Wort j < i steht.
                 Jede Faerbung wird durch Umbenennen der Farben nach erstem Auftreten so.
Familien: nur inklusionsminimale (Obermengen sind dann automatisch voll) -- gleiche Loesungsmenge.

Aufruf:
  polychrom_sat.py cnf q k M --enc A|B --sym none|vp  > datei.cnf
"""
import itertools
import sys


def words_of(q, k):
    return [w for j in range(k + 1) for w in itertools.product(range(1, q), repeat=j)]


def families(q, k):
    words = words_of(q, k)
    idx = {w: i for i, w in enumerate(words)}
    opts = [()] + [(a,) for a in range(1, q)]
    fam = set()
    for tot in range(k - 1):
        for la in range(tot + 1):
            for lb in range(tot - la + 1):
                lc = tot - la - lb
                for al in itertools.product(range(1, q), repeat=la):
                    for be in itertools.product(range(1, q), repeat=lb):
                        for ga in itertools.product(range(1, q), repeat=lc):
                            fam.add(frozenset(idx[al + x + be + y + ga] for x in opts for y in opts))
    fam = sorted(fam, key=lambda f: (len(f), sorted(f)))
    minimal = [f for f in fam if not any(g < f for g in fam if len(g) < len(f))]
    return words, [sorted(f) for f in minimal]


def cnf_A(q, k, M, sym):
    words, fams = families(q, k)
    W = len(words)
    v = lambda w, c: w * M + c + 1
    nv = W * M
    cl = []
    for w in range(W):
        cl.append([v(w, c) for c in range(M)])
        for c in range(M):
            for d in range(c + 1, M):
                cl.append([-v(w, c), -v(w, d)])
    cl.append([v(0, 0)])
    for f in fams:
        for c in range(M):
            cl.append([v(w, c) for w in f])
    if sym == "vpl":
        # Zusatz Buchstabenpermutation: Praefix (leer, 1, ..., q-1) ist eine kanonische Partition:
        # Block von "leer" = {leer, 1..j}, danach Bloecke zusammenhaengend mit nicht steigender Groesse.
        # Jede Faerbung wird durch eine Permutation von L und anschliessendes Umbenennen so (Bericht §A1.2).
        def rgs(m):
            if m == 1:
                yield (0,)
                return
            for r in rgs(m - 1):
                for c in range(min(max(r) + 2, M)):
                    yield r + (c,)
        def canonical(r):
            j = 0
            while j + 1 < q and r[j + 1] == 0:
                j += 1
            rest = r[j + 1:]
            if 0 in rest:
                return False
            blocks = []
            for c in rest:
                if blocks and blocks[-1][0] == c:
                    blocks[-1][1] += 1
                elif any(b[0] == c for b in blocks):
                    return False
                else:
                    blocks.append([c, 1])
            return all(blocks[i][1] >= blocks[i + 1][1] for i in range(len(blocks) - 1))
        for r in rgs(q):
            if not canonical(r):
                cl.append([-v(i, c) for i, c in enumerate(r)])
        sym = "vp"
    if sym == "vp":
        # u(i,c) <=> some j <= i has colour c
        u = lambda i, c: nv + i * M + c + 1
        nv2 = nv + W * M
        for i in range(W):
            for c in range(M):
                cl.append([-v(i, c), u(i, c)])
                if i > 0:
                    cl.append([-u(i - 1, c), u(i, c)])
                    cl.append([-u(i, c), u(i - 1, c), v(i, c)])
                else:
                    cl.append([-u(i, c), v(i, c)])
        for i in range(1, W):
            for c in range(1, M):
                cl.append([-v(i, c), u(i - 1, c - 1)])
        nv = nv2
    return nv, cl, len(words), len(fams)


def cnf_B(q, k, M, sym):
    """Leiterkodierung: y(w,c) = [Farbe(w) >= c], c = 1..M-1; Farbe(w) = c <=> y(w,c) & -y(w,c+1)."""
    words, fams = families(q, k)
    W = len(words)
    y = lambda w, c: w * (M - 1) + c  # c in 1..M-1
    nv = W * (M - 1)
    cl = []
    for w in range(W):
        for c in range(1, M - 1):
            cl.append([-y(w, c + 1), y(w, c)])
    for c in range(1, M):
        cl.append([-y(0, c)])  # Farbe(leer) = 0
    # e(w,c) <=> Farbe(w) = c ; nur Richtung e -> (Farbe = c) noetig
    e = {}

    def eq(w, c):
        nonlocal nv
        if (w, c) not in e:
            nv += 1
            e[(w, c)] = nv
            if c >= 1:
                cl.append([-nv, y(w, c)])
            if c <= M - 2:
                cl.append([-nv, -y(w, c + 1)])
        return e[(w, c)]

    for f in fams:
        for c in range(M):
            cl.append([eq(w, c) for w in f])
    if sym == "vp":
        # z(i,c) = [max Farbe unter Woertern 0..i >= c]; Praezedenz: Farbe(i) >= c -> z(i-1, c-1)
        zb = nv
        z = lambda i, c: zb + i * (M - 1) + c
        nv += W * (M - 1)
        for i in range(W):
            for c in range(1, M):
                # z(i,c) <-> z(i-1,c) or y(i,c)
                cl.append([-y(i, c), z(i, c)])
                if i > 0:
                    cl.append([-z(i - 1, c), z(i, c)])
                    cl.append([-z(i, c), z(i - 1, c), y(i, c)])
                else:
                    cl.append([-z(i, c), y(i, c)])
        for i in range(1, W):
            for c in range(2, M):
                cl.append([-y(i, c), z(i - 1, c - 1)])
    return nv, cl, len(words), len(fams)


def write_dimacs(nv, cl, out, comment):
    out.write("c %s\n" % comment)
    out.write("p cnf %d %d\n" % (nv, len(cl)))
    for c in cl:
        out.write(" ".join(map(str, c)) + " 0\n")


def main():
    a = sys.argv[1:]
    if a[0] == "cnf":
        q, k, M = map(int, a[1:4])
        enc = a[a.index("--enc") + 1] if "--enc" in a else "A"
        sym = a[a.index("--sym") + 1] if "--sym" in a else "vp"
        nv, cl, nw, nf = (cnf_A if enc == "A" else cnf_B)(q, k, M, sym)
        write_dimacs(nv, cl, sys.stdout, "polychrom q=%d k=%d M=%d enc=%s sym=%s words=%d families=%d" % (q, k, M, enc, sym, nw, nf))


if __name__ == "__main__":
    main()
