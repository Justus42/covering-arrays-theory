"""Vollstaendige Aufzaehlung fuer p = 5, 7: alle f mit f(0) = f(1) = 0
(jede p-Menge mit nichtleerem Kern ist bis auf Affinitaet so ein Graph).
Ausgeschlossen: K kollinear. Tabelle (M0, |Z|, b) -> Anzahl, dazu je M0 der
Hoechstwert von b und R(Z) = min_l max_{z nicht auf l} rho(z). Exakt."""
import collections
import itertools
import kern

for p in (5, 7):
    Ls = kern.lines(p)
    stat = collections.Counter()
    best = {}
    for tail in itertools.product(range(p), repeat=p - 2):
        f = [0, 0] + list(tail)
        K = kern.graph_K(f, p)
        M0, _ = kern.max_line(K, p, Ls)
        if M0 == p:
            continue
        Z = kern.zset_graph(f, p)
        b = kern.b_value(Z, p, Ls)
        stat[(M0, len(Z), b)] += 1
        if b > best.get(M0, (-1,))[0]:
            R, _, _ = kern.rho_profile(Z, p, Ls)
            best[M0] = (b, len(Z), R, tuple(f))
    print(f"p={p}: (M0, |Z|, b): Anzahl")
    for k in sorted(stat):
        print(f"  {k}: {stat[k]}")
    for M0 in sorted(best):
        b, nz, R, f = best[M0]
        print(f"  M0={M0}: max b={b} (|Z|={nz}, R={R}) bei f={list(f)}")
