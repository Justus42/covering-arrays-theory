"""Gegenprobe (Bericht §5): wo greift die Uebertragung bei den gerechneten Ebenen?

(a) p = 7: die neun Typen aus Nr. 421 (Andre-Masken: Norm j ersetzt).
(b) q = 25: die von Fable gerechneten Ebenentypen mit Andre-/subregulaerer Bauart.
(c) q = 27: Andre-Ebene; 27 ist kein Quadrat, die ersetzten Komponenten y = m x^3 sind keine
    Baer-Teilebenen: Schnittmuster gewoehnlicher Geraden mit ihren Nebenklassen (exakt).
"""
from gf import GF
from ebene import andre_komp, linien
from schwellen import bl, pb_kappe, pb, fenster, groessen


def zeile(s, name, K):
    if K is None:
        return f"{name} | - | nicht subregulaer behandelt | - | - | -"
    if K == 0:
        return f"{name} | 0 | desarguessch: keine Baer-Familie, Methode leer (Boegen existieren) | - | - | -"
    Ke = min(K, s - 1 - K) if name.startswith('Andre') or name.startswith('Dickson') else K
    out = []
    for h in range(3):
        n, t, L, _ = groessen(s, Ke, h)
        out.append(f"h_I={h}: |K|={n+1}, 2t+2={2*t+2}, BL {'ja' if bl(s, Ke, h) else 'nein'}, "
                   f"PB_kappe {'ja' if pb_kappe(s, Ke, h) else 'nein'}, PB_block {'ja' if pb(s, Ke, h) else 'nein'}, "
                   f"Fenster {fenster(s, Ke, h) or 'leer'}")
    return f"{name} | K={K}, K_eff={Ke} | " + ' ; '.join(out)


def main():
    print("== (a) p = 7, neun Typen (Nr. 421)")
    typen7 = [("regulaer", 0), ("Hall {1}", 1), ("Dickson-FK {1,2,4}", 3), ("ausserg. FK", None),
              ("Andre {1,2}", 2), ("Andre {1,3}", 2), ("Andre {1,2,3}", 3), ("Andre {3,4}", 2),
              ("Andre {1,3,4}", 3)]
    for name, K in typen7:
        print(zeile(7, name, K))
    print()
    print("== (b) q = 25 (s = 5), Fables Ebenen mit Andre-/subregulaerer Bauart")
    for name, K in [("regulaer S1", 0), ("Hall S2", 1), ("Andre {1,2}", 2), ("Andre {1,4} (Fastkoerper)", 2),
                    ("subregulaer, 3 Reguli", 3)]:
        print(zeile(5, name, K))
    print()
    print("== (c) q = 27: Andre-Ebene, Norm 1 ersetzt durch y = m x^3")
    F = GF(3, 3)
    q = F.q
    kom = andre_komp(F, {1}, e=3)
    lineof = linien(F, kom)
    muster = {}
    for j, (nm, K) in enumerate(kom):
        if nm[0] != 'b':
            continue
        for m in range(q):
            if m and F.norm(m) == 1:
                continue
            for c in range(q):
                g = [x * q + F.add[F.mul[m][x]][c] for x in range(q)]
                h = [0] * q
                for P in g:
                    h[lineof[j][P]] += 1
                key = tuple(sorted(set(h)))
                muster[key] = muster.get(key, 0) + 1
    print(f"Schnittgroessen gewoehnlicher Geraden (Steigung nicht ersetzt) mit den Nebenklassen ersetzter "
          f"Komponenten: {dict(sorted(muster.items()))}")
    print("Keine Baer-Teilebenen (27 kein Quadrat): Kappe in PG(3,s), Ebenen <-> Geraden und Kurve (C) "
          "sind nicht definiert; die Methode ist bei q = 27 nicht anwendbar.")


if __name__ == '__main__':
    main()
