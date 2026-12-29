"""E1: Geometrie der Sekanten in PG(3,p): Satz-P-Varianz, Momentenfenster, Lemma I4,
sichere Geraden; Richtungsmenge D im Fernraum (A3-Modell) und Fernlinien-Schnitte |D cap m|.
Nur Standardbibliothek. Aufruf: python3 e1_geometrie.py p [familie ...]"""
import sys
from fractions import Fraction
import k4lib as k


def safe_lines(geo, p):
    pts = k.pg_points(p)
    Z = set(pts) - geo.Kset - geo.conf_dirs
    seen = set()
    cnt = 0
    for a in pts:
        if a not in Z:
            continue
        for b in pts:
            if b <= a or b not in Z:
                continue
            L = k.line_points(a, b, p)
            if L in seen:
                continue
            seen.add(L)
            if L <= Z:
                cnt += 1
    return cnt


def fern_richtungen(geo, p):
    """Fernebene x0 = 0; nur sinnvoll, wenn keine Spalte darauf liegt."""
    if any(kk[0] == 0 for kk in geo.K):
        return None
    D = set()
    for L in geo.sec:
        for P in L:
            if P[0] == 0:
                D.add(P[1:])
    return D


def main():
    p = int(sys.argv[1])
    fams = sys.argv[2:] or list(k.FAMILIEN)
    N = p ** 3 + p ** 2 + p + 1
    print("p = %d, |PG(3,p)| = %d" % (p, N))
    for name in fams:
        geo = k.Geo(k.FAMILIEN[name](p), p)
        L0 = len(geo.sec)
        mu = Fraction((p + 1) * L0, N)
        s = geo.s_count()
        offK = {P: c for P, c in s.items() if P not in geo.Kset}
        multi = sum(1 for c in offK.values() if c >= 2)
        Zsize = N - p - len(geo.conf_dirs)
        # Momentenfenster: groesstes t <= p-2 mit n(t) > t
        tmax = max([t for t in range(0, p - 1) if geo.n_of_t(t) > t] or [-1])
        # Lemma I4: fuer (t-1)^2 + t < p gilt n(t) > t oder lambda >= p - t
        i4 = all(geo.n_of_t(t) > t or geo.lam() >= p - t
                 for t in range(1, p) if (t - 1) ** 2 + t < p)
        print("%-12s |Sec|=%3d  Konfliktrichtungen=%4d  |Z|=%4d  mu=%s=%.3f  "
              "Punkte mit s>=2 ausserhalb K: %3d  lambda=%d  max t mit n(t)>t: %d  I4:%s"
              % (name, L0, len(geo.conf_dirs), Zsize, mu, float(mu), multi, geo.lam(), tmax, i4))
        if p <= 11:
            print("%-12s sichere Geraden (ganz in Z): %d" % ("", safe_lines(geo, p)))
        D = fern_richtungen(geo, p)
        if D is not None:
            plane_pts = k.pg_points(p, 3)
            lines = set()
            for a in plane_pts:
                for b in plane_pts:
                    if a < b:
                        lines.add(k.line_points(a, b, p))
            sizes = sorted(len(D & m) for m in lines)
            hist = {}
            for x in sizes:
                hist[x] = hist.get(x, 0) + 1
            reich = [m for m in lines if 3 * len(D & m) > p]
            cover = set().union(*[D & m for m in reich]) if reich else set()
            print("%-12s A3: |D|=%d, |D cap m| ueber %d Fernlinien: min %d, max %d, Verteilung %s; "
                  "(p+3)/2=%s; Linien mit |D cap m| > p/3 ueberdecken D: %s"
                  % ("", len(D), len(lines), sizes[0], sizes[-1],
                     dict(sorted(hist.items())), Fraction(p + 3, 2), cover == D))


if __name__ == "__main__":
    main()
