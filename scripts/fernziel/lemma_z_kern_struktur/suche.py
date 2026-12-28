"""Gezielte Suche nach p-Mengen K mit grossem, NICHT kollinearem Kern Z.

K = Graph von f im Chart eines Kernpunktes (ohne Einschraenkung, sobald Z
nichtleer). Simuliertes Abkuehlen auf f mit weicher Zielfunktion
   soft_b = sum_P w(P) - max_L sum_{P in L} w(P),  w(P) = 2^(-3 c(P)),
c(P) = Kollisionszahl der Projektion von K aus P (c = 0 <=> P in Z).
Harte Groesse b(Z) = min_L |Z \\ L| wird fuer jeden Bestwert exakt mit
kern.zset_proj (zweiter, unabhaengiger Weg) nachgerechnet.
Ausgeschlossen: K mit p-1 kollinearen Punkten (Typ Paragraph 3, b = p-1 bekannt).
Feste Seeds; Ausgabe ohne Zeiten.
"""
import math
import random
import sys
import kern


def prep(p):
    pts = kern.points(p)
    Ls = kern.lines(p)
    idx = {P: i for i, P in enumerate(pts)}
    onl = [[idx[P] for P in pts if kern.on(P, L, p)] for L in Ls]
    inv = [0] + [pow(x, p - 2, p) for x in range(1, p)]
    return pts, Ls, onl, inv


def collisions(f, p, inv):
    """c fuer alle Punkte in kern.points-Reihenfolge; K-Punkte erhalten None."""
    c = []
    for a in range(p):
        fa = f[a]
        row = [(x, inv[(x - a) % p]) for x in range(p) if x != a]
        for b in range(p):
            if b == fa:
                c.append(None)
                continue
            s = {(f[x] - b) * i % p for x, i in row}
            c.append(p - 1 - len(s))
    for m in range(p):
        c.append(p - len({(f[x] - m * x) % p for x in range(p)}))
    c.append(0)
    return c


def soft(c, onl):
    w = [0.0 if x is None else 2.0 ** (-3 * x) for x in c]
    tot = sum(w)
    mx = max(sum(w[i] for i in L) for L in onl)
    return tot - mx


def hard(f, p, Ls):
    K = kern.graph_K(f, p)
    Z = kern.zset_proj(K, p)
    M0, _ = kern.max_line(K, p, Ls)
    return len(Z), kern.b_value(Z, p, Ls), M0


def anneal(p, seed, steps, prepd):
    pts, Ls, onl, inv = prepd
    rng = random.Random(seed)
    f = [rng.randrange(p) for _ in range(p)]
    cur = soft(collisions(f, p, inv), onl)
    best = (-1, None)
    T0 = 1.0
    for s in range(steps):
        T = T0 * (1 - s / steps) + 1e-3
        x = rng.randrange(p)
        old = f[x]
        f[x] = rng.randrange(p)
        if f[x] == old:
            continue
        c = collisions(f, p, inv)
        new = soft(c, onl)
        if new >= cur or rng.random() < math.exp((new - cur) / T):
            cur = new
            Zs = [i for i, v in enumerate(c) if v == 0]
            if len(Zs) >= 3:
                Z = [pts[i] for i in Zs]
                b = kern.b_value(Z, p, Ls)
                if b > best[0]:
                    K = kern.graph_K(f, p)
                    M0, _ = kern.max_line(K, p, Ls)
                    if M0 <= p - 2:
                        best = (b, list(f))
        else:
            f[x] = old
    return best


def main():
    steps = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    runs = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    for p in (11, 13, 17, 19):
        prepd = prep(p)
        glob = (-1, None)
        for r in range(runs):
            b, f = anneal(p, 1000 * p + r, steps, prepd)
            if f is not None and b > glob[0]:
                glob = (b, f)
        b, f = glob
        nZ, bh, M0 = hard(f, p, prepd[1])
        assert bh == b
        print(f"p={p}: bestes b={b} |Z|={nZ} M0={M0} sqrt(p)={math.sqrt(p):.2f} f={f}")


if __name__ == "__main__":
    main()
