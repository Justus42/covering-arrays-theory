"""E5: Normkurve im A3-Modell (Fernebene x0 = 0 = Schmiegebene im fehlenden Kurvenpunkt):
Verteilung von |D cap m| ueber alle Fernlinien m und Ueberdeckung von D durch reiche Linien.
Vorhersage (Handrechnung, §4.3): p = 1 mod 3: p Linien mit |D cap m| = p-1 (ueberdecken D),
sonst (p-3)/2, (p-1)/2, 0; p = 2 mod 3: Werte (p-1)/2, (p+1)/2, 0, Maximum (p+1)/2 < (p+3)/2.
Nur Standardbibliothek. Aufruf: python3 e5_scheiben.py p1 p2 ..."""
import sys
import k4lib as k


def main():
    for p in map(int, sys.argv[1:]):
        D = set()
        for s in range(p):
            for t in range(s + 1, p):
                D.add(k.normalize((1, s + t, s * s + s * t + t * t), p))
        lines = []
        for a in k.pg_points(p, 3):            # Linie a.x = 0 in PG(2,p)
            lines.append(frozenset(d for d in D if k.dot(a, d, p) == 0))
        hist = {}
        for Dm in lines:
            hist[len(Dm)] = hist.get(len(Dm), 0) + 1
        voll = [Dm for Dm in lines if len(Dm) == p - 1]
        cover = set().union(*voll) if voll else set()
        vorh = ({0: 1, p - 1: p, (p - 3) // 2: None, (p - 1) // 2: None} if p % 3 == 1
                else {0: p + 1, (p - 1) // 2: None, (p + 1) // 2: None})
        ok = set(hist) <= set(vorh) and all(v is None or hist.get(s) == v for s, v in vorh.items())
        print("p=%2d (p mod 3 = %d): |D|=%d, Verteilung |D cap m|: %s; max=%d, (p+3)/2=%d; "
              "Linien mit p-1 Richtungen: %d, ueberdecken D: %s; Vorhersage erfuellt: %s"
              % (p, p % 3, len(D), dict(sorted(hist.items())), max(hist), (p + 3) // 2,
                 len(voll), cover == D, ok))


if __name__ == "__main__":
    main()
