"""Satz H (Halbkegelschnitt), p = 3 mod 4:
  K = {(1, s^2, s): s Quadrat} cup {(1, x, 0): x Nichtquadrat oder 0}
  (= Graph von f(x) = x^((p+1)/4) auf Quadraten, 0 sonst).
Behauptet (Bericht §3): Z(K) = {(1, t^2, t): t Nichtquadrat} cup {(0,0,1)},
ein Bogen mit (p+1)/2 Punkten; M0 = (p+1)/2; m_k <= (p+1)/2, also keine reiche
Spalte fuer d >= 1; n(t0) = (p+1)/2. Hier exakt nachgerechnet (projektiv) fuer
alle p = 3 mod 4, 7 <= p <= 59, beide Darstellungen von K gegeneinander.
Ferner die Zwei-Klassen-Familie f = x^m (Quadrate), c x^m (Nichtquadrate) fuer
p <= 31: Hoechstwerte von b und R(Z) (exakt, vollstaendig ueber m, c)."""
import math
import kern


def legendre_sets(p):
    QR = {x * x % p for x in range(1, p)}
    NR = set(range(1, p)) - QR
    return QR, NR


def satz_h():
    for p in (7, 11, 19, 23, 31, 43, 47, 59):
        QR, NR = legendre_sets(p)
        Ls = kern.lines(p)
        K1 = sorted([(1, s * s % p, s) for s in QR] + [(1, x, 0) for x in NR | {0}])
        f = [pow(x, (p + 1) // 4, p) if x in QR else 0 for x in range(p)]
        assert K1 == sorted(kern.graph_K(f, p))
        Z = sorted(kern.zset_proj(K1, p))
        Zbeh = sorted([(1, t * t % p, t) for t in NR] + [(0, 0, 1)])
        occ = kern.line_occ(Z, p, Ls)
        M0, _ = kern.max_line(K1, p, Ls)
        mk = kern.m_k(K1, p)
        t0 = math.ceil((p + 4) / 3)
        print(f"p={p}: Z wie behauptet: {Z == Zbeh}; |Z|={len(Z)}; Bogen: {max(occ.values()) <= 2}; "
              f"b={kern.b_value(Z, p, Ls)}; M0={M0}; max m_k={max(mk)}; reich(d=1): "
              f"{sum(1 for m in mk if 2 * m >= p + 2)}; n(t0)={sum(1 for m in mk if m > t0)} (t0={t0})")


def zwei_klassen():
    for p in (13, 17, 19, 23, 29, 31):
        Ls = kern.lines(p)
        QR, _ = legendre_sets(p)
        best = (-1,)
        bestR = (-1,)
        for m in range(1, p - 1):
            for c in range(p):
                f = [(pow(x, m, p) if x in QR else c * pow(x, m, p)) % p for x in range(p)]
                Z = kern.zset_graph(f, p)
                if len(Z) < 4:
                    continue
                M0, _ = kern.max_line(kern.graph_K(f, p), p, Ls)
                if M0 >= p - 1:
                    continue
                b = kern.b_value(Z, p, Ls)
                if b < 3:
                    continue
                R, _, _ = kern.rho_profile(Z, p, Ls)
                best = max(best, (b, len(Z), R, m, c))
                bestR = max(bestR, (R, b, len(Z), m, c))
        print(f"Zwei-Klassen p={p}: max (b,|Z|,R,m,c)={best}; max (R,b,|Z|,m,c)={bestR}; p/4={p / 4}")


if __name__ == "__main__":
    satz_h()
    zwei_klassen()
