"""Prueft alle Zeugen in zeugen/ nur mit der Standardbibliothek (ohne Loeser).
exakt_*  : W-Schicht mit delta = 0, konfliktfrei, max. Hyperebenenbelegung.
schicht_*: W-Schicht mit Ueberschuss delta, tau_W exakt (Verzweigen), r = min |W \\ Pi|.
a3_*     : A3-Schicht (Fernebene x0 = 0), tau exakt."""
import glob
import os
import re
import k4lib as k
import e6_a3


def main():
    for path in sorted(glob.glob("zeugen/*.txt")):
        name = os.path.basename(path)
        W = k.read_W(path)
        if name.startswith("exakt_") or name.startswith("schicht_"):
            mt = re.match(r"(exakt|schicht)_p(\d+)_(\w+?)_(keine_hyperebene|d\d+)", name)
            p, fam = int(mt.group(2)), mt.group(3)
            geo = k.Geo(k.FAMILIEN[fam](p), p)
            B, G, d = k.check_layer(geo, W)
            E = k.conflict_edges(geo, W)
            t = k.tau_bb(len(W), E)
            mh = k.max_hyperplane(W, p)
            print("%-48s p=%d %-11s (B)=%s (G)=%s delta=%d Konflikte=%d tau=%s max|W cap Pi|=%d r=%d"
                  % (name, p, fam, B, G, d, len(E), t, mh[0], len(W) - mh[0]))
        elif name.startswith("a3_"):
            mt = re.match(r"a3_p(\d+)_(\w+?)_(schicht|phantom|exakt_nichteben)_d(\d+)_s(\d+)", name)
            p, fam, delta = int(mt.group(1)), mt.group(2), int(mt.group(4))
            geo = k.Geo(k.FAMILIEN[fam](p), p)
            D = e6_a3.richtungen(geo, p)
            V, L = e6_a3.linien(D, p)
            S = set(W)
            ok = all(any(v in S for v in line) for d in D for line in L[d])
            E = e6_a3.konflikte(W, D, p)
            t = k.tau_bb(len(W), E)
            print("%-48s p=%d A3 trifft alle D-Geraden=%s |W|-p^2=%d Konflikte=%d tau=%s"
                  % (name, p, ok, len(W) - p * p, len(E), t))


if __name__ == "__main__":
    main()
