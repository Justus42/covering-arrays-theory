"""G2: gemischter Rechtecktest und Vier-Werte-Test (Nachtrag 357, §3) nachgerechnet.
Graph aus T: Ausgabepaar (a,b) zu jedem Eingabewort; Benennung der Ausgabesymbole in Z/p.
Fehler eines Rechtecks: f(x,y)-f(x,y')-f(x',y)+f(x',y') != 0 mod p, x,x',y,y' gleichverteilt (mit Wiederholung)."""
import itertools
import random
from fractions import Fraction
import numpy as np
from feld import Bau


def graph_werte(B, a, b, i, j, rest, wahl):
    """Gitter p x p der Ausgabepaare (sym_a, sym_b) fuer Eingaben (x_i, x_j); rest: dict Achse->Symbol.
    wahl: 'gew' (gewoehnliches Paar), 'stern' (Sternoption wo moeglich), 'zufall'."""
    p = B.p
    s0 = 0
    for ax, sym in rest.items():
        s0 = B.addv(s0, B.v[ax][sym])
    G = {}
    abweich = {}
    for x in range(p):
        for y in range(p):
            s = B.addv(B.addv(s0, B.v[i][x]), B.v[j][y])
            sols = B.face_solutions(a, b, B.negv(s))
            gew = [t for t in sols if t[0] != B.STAR and t[1] != B.STAR]
            assert len(gew) == 1
            andere = [t for t in sols if t not in gew]
            abweich[(x, y)] = andere
            if wahl == "gew" or not andere:
                G[(x, y)] = gew[0]
            elif wahl == "stern":
                G[(x, y)] = andere[0]
            else:
                G[(x, y)] = wahl.choice(sols)
    return G, abweich


def rechteckfehler(f, p):
    """f: p x p Array in Z/p. Zahl der fehlerhaften (x,x',y,y') von p^4."""
    fail = 0
    for x in range(p):
        for x2 in range(p):
            D = (f[x2] - f[x]) % p
            freq = np.bincount(D, minlength=p)
            fail += p * p - int((freq * freq).sum())
    return fail


def vierwert(fz, p, nam_i, nam_j):
    """rho_2 auf dem Block (i,j) in Namen: z,s,t gleichverteilt in (Z/p)^2. fz[x][y] Werte, Namen der Eingaben."""
    inv_i = np.argsort(nam_i)
    inv_j = np.argsort(nam_j)
    F = np.zeros((p, p), dtype=np.int64)
    for u in range(p):
        for w in range(p):
            F[u, w] = fz[inv_i[u]][inv_j[w]]
    idx = np.arange(p)
    fail = 0
    for s1 in range(p):
        for s2 in range(p):
            Fs = (np.roll(np.roll(F, -s1, 0), -s2, 1) - F) % p          # Delta_s f(z)
            for t1 in range(p):
                for t2 in range(p):
                    DD = (np.roll(np.roll(Fs, -t1, 0), -t2, 1) - Fs) % p
                    fail += int((DD != 0).sum())
    return Fraction(fail, p ** 6)


def R_p(p, n):
    h0 = n // 2 - 4
    return Fraction((n - 1) * (n - 2) * 2 * h0 * (p - h0), p ** 4)


def main():
    print("== G2 Rechtecktest ==")
    # p = 5: alle Ausgabepaare, Eingabepaare, Restwerte, alle 120 Ausgabebenennungen, Kanal a
    B = Bau(4)
    p = 5
    werte = set()
    spezial = None
    for a, b in itertools.permutations(range(p), 2):
        for i, j in itertools.combinations([k for k in range(p) if k not in (a, b)], 2):
            r = [k for k in range(p) if k not in (a, b, i, j)][0]
            for perm in itertools.permutations(range(p)):
                tot = 0
                for rv in range(p):
                    G, _ = graph_werte(B, a, b, i, j, {r: rv}, "gew")
                    f = np.array([[perm[G[(x, y)][0]] for y in range(p)] for x in range(p)])
                    tot += rechteckfehler(f, p)
                werte.add(tot)
                if (a, b, i, j) == (3, B.INF, 0, 1):
                    spezial = (spezial or set()) | {tot}
    print(f"p=5, gewoehnlicher Graph, Kanal a, Summe ueber Restwert (von 3125): min={min(werte)} max={max(werte)}")
    print(f"p=5, Ausgaben (3,inf), Eingaben (0,1), Codierung F4=Bits mod x^2+x+1: Werte {sorted(spezial)}")
    # p = 17
    B = Bau(16)
    p, n = 17, 16
    rng = random.Random(357)
    Rgen = R_p(p, n)
    Rord = Fraction(n * (n - 1) * 2 * (n // 2) * (p - n // 2), p ** 4)
    print(f"p=17: R_p={float(Rgen):.6f}  Schranke gew. Graph={float(Rord):.6f}")
    konf = [(3, B.INF, 0, 1), (0, 1, 2, B.INF), (5, 9, 12, 14)]
    min_gew, min_dev = Fraction(1), Fraction(1)
    max_zeile, max_doppel = 0, 0
    for (a, b, i, j) in konf:
        for restart in range(2):
            rest = {k: (0 if restart == 0 else rng.randrange(p)) for k in range(p) if k not in (a, b, i, j)}
            Gg, ab = graph_werte(B, a, b, i, j, rest, "gew")
            # Abweichstellen auf dem gewoehnlichen Quadrat
            for x in range(n):
                max_zeile = max(max_zeile, sum(1 for y in range(n) for t in ab[(x, y)] if not (t[0] == B.STAR and t[1] == B.STAR)))
            max_doppel = max(max_doppel, sum(1 for x in range(n) for y in range(n) for t in ab[(x, y)] if t == (B.STAR, B.STAR)))
            graphs = [("gew", Gg), ("stern", graph_werte(B, a, b, i, j, rest, "stern")[0])]
            for k in range(3):
                graphs.append(("zufall", graph_werte(B, a, b, i, j, rest, random.Random(1000 * k + restart))[0]))
            for name, G in graphs:
                for kanal in (0, 1):
                    namen = [list(range(p))] + [rng.sample(range(p), p) for _ in range(40)]
                    for perm in namen:
                        f = np.array([[perm[G[(x, y)][kanal]] for y in range(p)] for x in range(p)])
                        rho = Fraction(rechteckfehler(f, p), p ** 4)
                        if name == "gew":
                            min_gew = min(min_gew, rho)
                        else:
                            min_dev = min(min_dev, rho)
    print(f"p=17: max. Abweichstellen mit genau einem Ausgabestern je gew. Zeile = {max_zeile} (<=2), Doppelsternstellen = {max_doppel} (<=1)")
    print(f"p=17: min Fehler gew. Graph = {float(min_gew):.6f} >= {float(Rord):.6f}: {min_gew >= Rord}")
    print(f"p=17: min Fehler abweichende Graphen = {float(min_dev):.6f} >= R_p: {min_dev >= Rgen}")
    # Vier-Werte-Test: rho_rect <= 4 rho_2 (Block = Eingaben i,j, Rest fest)
    ok = True
    worst = None
    for (a, b, i, j) in konf[:2]:
        rest = {k: 0 for k in range(p) if k not in (a, b, i, j)}
        G, _ = graph_werte(B, a, b, i, j, rest, "stern")
        for t in range(2):
            perm = rng.sample(range(p), p)
            ni, nj = rng.sample(range(p), p), rng.sample(range(p), p)
            fz = [[perm[G[(x, y)][0]] for y in range(p)] for x in range(p)]
            rho_r = Fraction(rechteckfehler(np.array(fz), p), p ** 4)
            rho2 = vierwert(fz, p, ni, nj)
            ok = ok and rho_r <= 4 * rho2 and rho2 >= Rgen / 4
            q = rho2 / rho_r
            worst = q if worst is None else min(worst, q)
    print(f"p=17: rho_rect <= 4 rho_2 und rho_2 >= R_p/4 an 4 Faellen: {ok}; min rho_2/rho_rect = {float(worst):.4f}")


if __name__ == "__main__":
    main()
