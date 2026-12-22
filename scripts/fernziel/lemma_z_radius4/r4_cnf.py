"""Lemma Z, Radius 4: Abschluss der Kugel um eine Zeile als CNF, Geradenkodierung.

Gleiches Modell wie scripts/fernziel/lemma_z_stapelhoehe/ball_cnf.py (Bericht
LEMMA_Z_STAPELHOEHE_OPUS.md, Abschnitte 1, 2, 6), andere Kodierung:
  Punkte p der Kugel vom Radius R um s = 0 in [q]^n, n = q+2: Variable x_p, x_s = 1.
  Gerade L (Richtung i, Basiswort mit Abstand <= R-1, alle q Punkte in der Kugel):
      (E) hoechstens eine Zeile (paarweise), Variable y_L <=> L traegt eine Zeile.
  Flaeche F (Richtungen i<j, Restwort mit Abstand <= R-2, ganz in der Kugel):
      m_F = Summe der y_L ueber die q Geraden von F in Richtung i (wegen (E) exakt).
      Zaehler f_F[g] <=> m_F >= g.  (D) f_F[1].  (M) mit --mbound: nicht f_F[h+1].
  (T) fuer w != s:  x_w oder  Summe der y_L ueber die Geraden durch w  <= T.
      (Ist x_w falsch, so ist y_L genau "Achse von w in Richtung i besetzt".)
      Gezaehlt werden die Geraden in der Kugel: bei Abstand <= R-1 alle n, bei
      Abstand R nur die Richtungen des Traegers (wie ball_cnf.py).
  Wuerfel C (Richtungen D, Restwort Abstand <= R-3): Ebenen sind Flaechen.
      Typ lateinisch: alle 3q Ebenen m = 1.  Typ Grenzprofil g (g aus --heavy):
      je Klasse genau eine Ebene mit m = g, alle anderen m = 1.
      Liste (--stack k: {0,1,l}, l = 2..k+1, Restwort 0): Grenzprofil, s auf keiner
      schweren Ebene (Streuner).  --closure: alle anderen Wuerfel der Kugel
      lateinisch oder Grenzprofil.
  --nabe: keine Zeile ausser s im Abstand <= 2.
  --fix DATEI: Zeilen "+wort" / "-wort" setzen x_wort fest (Fallzerlegung).
  --sb: Wertesymmetrie brechen (Spalten 1..n-1, Schluessel aus Spalte 0; Bericht §2).
Ausgabe: DIMACS auf stdout, Kommentarzeilen "c var <id> <wort>".
Nur Standardbibliothek, deterministisch.
"""
import argparse
import sys
from itertools import combinations, product


def ball_points(q, n, r):
    pts = []
    for k in range(r + 1):
        for supp in combinations(range(n), k):
            for vals in product(range(1, q), repeat=k):
                p = [0] * n
                for c, v in zip(supp, vals):
                    p[c] = v
                pts.append(tuple(p))
    return pts


class CNF:
    def __init__(self):
        self.nv = 0
        self.cl = []

    def new(self):
        self.nv += 1
        return self.nv

    def add(self, c):
        self.cl.append(list(c))

    def totalizer(self, lits, K):
        """r[j-1] <=> sum(lits) >= j fuer j = 1..min(len, K)."""
        if len(lits) == 1:
            return [lits[0]]
        mid = len(lits) // 2
        a = self.totalizer(lits[:mid], K)
        b = self.totalizer(lits[mid:], K)
        L = min(len(a) + len(b), K)
        r = [self.new() for _ in range(L)]
        A, Bn = len(a), len(b)
        for i in range(A + 1):
            for j in range(Bn + 1):
                k = i + j
                if k >= 1:
                    c = []
                    if i:
                        c.append(-a[i - 1])
                    if j:
                        c.append(-b[j - 1])
                    c.append(r[min(k, L) - 1])
                    self.add(c)
                k1 = k + 1
                if k1 <= L:
                    c = [-r[k1 - 1]]
                    if i + 1 <= A:
                        c.append(a[i])
                    if j + 1 <= Bn:
                        c.append(b[j])
                    self.add(c)
        return r


def wt(p):
    return sum(1 for v in p if v)


def build(q, cubes, T=None, mbound=False, heavy=None, nabe=False, R=4, closure=False, fix=(), sb=False, sym=(), inU=None, sb_from=1, sbcol=False, sbcol_from=3, tmin=False, tmin_r=3):
    n = q + 2
    h = (q + 1) // 2
    heavy = sorted(heavy or [h])
    assert all(2 <= g <= q for g in heavy)
    gmax = max(heavy)
    f = CNF()
    inU = inU or (lambda p: True)
    pts = [p for p in ball_points(q, n, R) if inU(p)]
    x = {p: f.new() for p in pts}
    s = (0,) * n
    f.add([x[s]])
    # Geraden
    line = {}
    for i in range(n):
        for b in ball_points(q, n - 1, R - 1):
            L = [b[:i] + (v,) + b[i:] for v in range(q)]
            if not all(inU(p) for p in L):
                continue
            P = [x[p] for p in L]
            y = f.new()
            line[(i, b)] = y
            for u, v in combinations(P, 2):
                f.add([-u, -v])
            f.add([-y] + P)
            for u in P:
                f.add([-u, y])

    def line_of(p, i):
        return line.get((i, p[:i] + p[i + 1:]))

    # Flaechen
    fc = {}
    K = max(gmax, h if mbound else 0) + 1
    for i, j in combinations(range(n), 2):
        for rest in ball_points(q, n - 2, R - 2):
            ys = []
            for a in range(q):
                p = list(rest)
                p.insert(i, 0)
                p.insert(j, a)
                ys.append(line_of(tuple(p), i))
            if not all(ys):      # Flaeche nicht ganz im Teilraum
                continue
            r = f.totalizer(ys, K)
            fc[(i, j, rest)] = r
            f.add([r[0]])
            if mbound:
                f.add([-r[h]])
    # (T)
    if T is not None:
        for w in pts:
            if w == s:
                continue
            ys = [line_of(w, i) for i in range(n)]
            ys = [y for y in ys if y]
            if len(ys) > T:
                r = f.totalizer(ys, T + 1)
                f.add([x[w], -r[T]])
    if tmin:
        # keine unbedeckten Punkte bis Abstand tmin_r: x_w oder eine Achse von w besetzt
        for w in pts:
            if w != s and wt(w) <= min(tmin_r, R - 1):
                ys = [line_of(w, i) for i in range(n)]
                if all(ys):
                    f.add([x[w]] + ys)
    if nabe:
        for p in pts:
            if p != s and wt(p) <= 2:
                f.add([-x[p]])

    def plane(D, rest, c, v):
        """Ebene x_c = v des Wuerfels (D, rest) als Flaechenzaehler."""
        others = [e for e in range(n) if e not in D]
        full = [0] * n
        for e, val in zip(others, rest):
            full[e] = val
        full[c] = v
        i, j = [e for e in D if e != c]
        r = tuple(full[e] for e in range(n) if e not in (i, j))
        return fc.get((i, j, r))

    listed = set(cubes)
    for D in combinations(range(n), 3):
        for rest in ball_points(q, n - 3, R - 3):
            is_listed = D in listed and not any(rest)
            if not is_listed and not closure:
                continue
            if not all(plane(D, rest, c, v) for c in D for v in range(q)):
                assert not is_listed
                continue         # Wuerfel nicht ganz im Teilraum
            lat = f.new()
            gs = [f.new() for _ in heavy]
            if is_listed:
                f.add([-lat])
            f.add([lat] + gs)
            for u, v in combinations([lat] + gs, 2):
                f.add([-u, -v])
            for c in D:
                ys = [f.new() for _ in range(q)]
                f.add([lat] + ys)
                for u, v in combinations(ys, 2):
                    f.add([-u, -v])
                for v, y in zip(range(q), ys):
                    r = plane(D, rest, c, v)
                    f.add([-y, -lat])
                    f.add([y, -r[1]])                # nicht schwer -> m <= 1
                    for g, gv in zip(heavy, gs):     # schwer und Typ g -> m = g
                        f.add([-y, -gv, r[g - 1]])
                        if g < len(r):
                            f.add([-y, -gv, -r[g]])
                    if is_listed and v == 0:
                        f.add([-y])                  # s auf keiner schweren Ebene
    if sb:
        # Wertesymmetrie: fuer c = 1..n-1 und e = e(c) (2 fuer c = 1, sonst 1) sei
        # a[v][t] <=> der Wuerfel {0,c,e} durch s hat eine Zeile mit x_c = v, x_0 = t.
        # key_c(v) = min{t : a[v][t]}; verlangt: key_c(1) <= key_c(2) <= ... <= key_c(q-1).
        # Zulaessig, weil key_c nur von den Werten in Spalte 0 und c abhaengt (siehe Bericht).
        for c in range(sb_from, n):
            e = 2 if c == 1 else 1
            a = {}
            if not all(inU(p) for p in pts if all(p[cc] == 0 for cc in range(n) if cc not in (0, c, e))):
                continue
            for v in range(1, q):
                for t in range(q):
                    P = []
                    for u in range(q):
                        p = [0] * n
                        p[c], p[0], p[e] = v, t, u
                        P.append(x[tuple(p)])
                    av = f.new()
                    f.add([-av] + P)
                    for u in P:
                        f.add([-u, av])
                    a[(v, t)] = av
            for v in range(1, q - 1):
                for t in range(q):
                    f.add([-a[(v + 1, t)]] + [a[(v, t2)] for t2 in range(t + 1)])
    if sbcol:
        # Spaltensymmetrie auf {3,..,n-1}: Schluessel K_c = (Bit je u in [q]^3 mit Gewicht 1 oder 2:
        # es gibt eine Zeile p mit p|{0,1,2} = u, p_c != 0, Traeger in {0,1,2,c}).
        # K_c haengt nicht von den Werten in Spalte c ab; verlangt K_3 >=lex K_4 >=lex ... (Bericht §2).
        us = [u for u in product(range(q), repeat=3) if 1 <= sum(1 for t in u if t) <= 2]
        keys = []
        for c in range(sbcol_from, n):
            vec = []
            for u in us:
                P = []
                for v in range(1, q):
                    p = [0] * n
                    p[0], p[1], p[2] = u
                    p[c] = v
                    P.append(x[tuple(p)])
                b = f.new()
                f.add([-b] + P)
                for t in P:
                    f.add([-t, b])
                vec.append(b)
            keys.append(vec)
        for A, B in zip(keys, keys[1:]):
            e = f.new()
            f.add([e])
            for at, bt in zip(A, B):
                f.add([-e, at, -bt])
                e2 = f.new()
                f.add([-e, -at, -bt, e2])
                f.add([-e, at, bt, e2])
                e = e2
    for gen in sym:
        # erzwungene Symmetrie (nur Suche nach Zeugen): x_p = x_{gen(p)}
        for p in pts:
            g = gen(p)
            if g != p:
                f.add([-x[p], x[g]])
                f.add([x[p], -x[g]])
    for sign, p in fix:
        f.add([x[p] if sign > 0 else -x[p]])
    return f, x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("q", type=int)
    ap.add_argument("--stack", type=int, default=0)
    ap.add_argument("--cubes", default=None, help="gelistete Wuerfel durch s, z. B. 036,046,056 (statt --stack)")
    ap.add_argument("--ball", action="store_true", help="alle C(n,3) Wuerfel durch s in der Liste")
    ap.add_argument("--T", type=int, default=None)
    ap.add_argument("--mbound", action="store_true")
    ap.add_argument("--heavy", default=None)
    ap.add_argument("--nabe", action="store_true")
    ap.add_argument("--radius", type=int, default=4)
    ap.add_argument("--closure", action="store_true")
    ap.add_argument("--fix", default=None)
    ap.add_argument("--sb", action="store_true", help="Wertesymmetrie in Spalten 1..n-1 brechen")
    ap.add_argument("--sbcol", action="store_true", help="Spaltensymmetrie auf {3..n-1} brechen (nur fuer --stack <= 1)")
    ap.add_argument("--sb3", action="store_true", help="Wertesymmetrie nur in Spalten 3..n-1 brechen (mit --fix des Wuerfels {0,1,2})")
    ap.add_argument("--sub", default=None, help="Teilraum: Traeger in diesen Spalten, z. B. 01234")
    ap.add_argument("--slab", default=None, help="Teilraum: hoechstens eine Spalte ausserhalb {0,1,2}, aus dieser Liste, z. B. 3456")
    ap.add_argument("--tmin", type=int, default=None, help="t_w >= 1 fuer alle Punkte bis zu diesem Abstand (hoechstens R-1)")
    ap.add_argument("--outer", type=int, default=None, help="Teilraum: hoechstens so viele Spalten ausserhalb von --core besetzt")
    ap.add_argument("--core", default="012", help="Kernspalten fuer --outer (Standard 012)")
    ap.add_argument("--sbcol-from", type=int, default=3, help="erste Spalte fuer --sbcol (Standard 3)")
    ap.add_argument("--sym", default="", help="erzwungene Symmetrien, z. B. cyc,scal,cyc2 (nur Zeugensuche)")
    a = ap.parse_args()
    q, n = a.q, a.q + 2
    cubes = list(combinations(range(n), 3)) if a.ball else [(0, 1, l) for l in range(2, 2 + a.stack)]
    if a.cubes:
        cubes = [tuple(sorted(int(ch) for ch in t)) for t in a.cubes.split(",")]
    heavy = [int(t) for t in a.heavy.split(",")] if a.heavy else None
    fix = []
    if a.fix:
        for line in open(a.fix):
            line = line.strip()
            if line and line[0] in "+-":
                fix.append((1 if line[0] == "+" else -1, tuple(int(ch) for ch in line[1:])))
    gens = []
    for name in filter(None, a.sym.split(",")):
        if name == "cyc":      # Spalten zyklisch i -> i+1
            gens.append(lambda p: p[-1:] + p[:-1])
        elif name.startswith("cyc"):  # cycK: Spalten K..n-1 zyklisch, 0..K-1 fest
            K = int(name[3:])
            gens.append(lambda p, K=K: p[:K] + p[-1:] + p[K:-1])
        elif name == "scal":   # alle Werte mal 2 (mod q, q prim)
            gens.append(lambda p: tuple(2 * v % q for v in p))
        elif name == "neg":    # alle Werte mal -1
            gens.append(lambda p: tuple(-v % q for v in p))
        elif name == "negO":   # Werte mal -1 nur in Spalten 3..n-1
            gens.append(lambda p: p[:3] + tuple(-v % q for v in p[3:]))
        elif name == "scalO":  # Werte mal 2 nur in Spalten 3..n-1
            gens.append(lambda p: p[:3] + tuple(2 * v % q for v in p[3:]))
        elif name.startswith("sw"):  # swIJ: Spalten I und J tauschen
            I, J = int(name[2]), int(name[3])
            def g(p, I=I, J=J):
                p = list(p)
                p[I], p[J] = p[J], p[I]
                return tuple(p)
            gens.append(g)
        elif name.startswith("gen="):  # gen=c0.c1...:w0.w1...: neue Spalte j = alte Spalte c_j, Werte w_j
            cm, wm = name[4:].split(":")
            cp = [int(t) for t in cm.split(".")]
            pm = [[int(ch) for ch in t] for t in wm.split(".")]
            assert sorted(cp) == list(range(n)) and all(sorted(t) == list(range(q)) and t[0] == 0 for t in pm)
            gens.append(lambda p, cp=cp, pm=pm: tuple(pm[j][p[cp[j]]] for j in range(n)))
        elif name == "swap01":
            gens.append(lambda p: (p[1], p[0]) + p[2:])
        else:
            raise SystemExit("unbekannte Symmetrie " + name)
    inU = None
    if a.sub:
        cols = {int(ch) for ch in a.sub}
        inU = lambda p: all(p[c] == 0 for c in range(n) if c not in cols)
    if a.slab:
        extra = {int(ch) for ch in a.slab}
        inU = lambda p: all(p[c] == 0 for c in range(3, n) if c not in extra) and sum(1 for c in range(3, n) if p[c]) <= 1
    if a.outer is not None:
        core = {int(ch) for ch in a.core}
        inU = lambda p: sum(1 for c in range(n) if c not in core and p[c]) <= a.outer
    f, x = build(q, cubes, a.T, a.mbound, heavy, a.nabe, a.radius, a.closure, fix, a.sb or a.sb3, gens, inU, 3 if a.sb3 else 1, a.sbcol, a.sbcol_from, a.tmin is not None, a.tmin or 0)
    out = sys.stdout
    out.write(f"c lemma_z_radius4 r4_cnf q={q} stack={a.stack} cubes={a.cubes} ball={a.ball} T={a.T} mbound={a.mbound} heavy={heavy} "
              f"nabe={a.nabe} radius={a.radius} closure={a.closure} fix={a.fix} sb={a.sb} sb3={a.sb3} sbcol={a.sbcol} sym={a.sym} sub={a.sub} slab={a.slab} outer={a.outer} core={a.core} sbcol_from={a.sbcol_from} tmin={a.tmin}\n")
    for p, v in x.items():
        out.write(f"c var {v} {''.join(map(str, p))}\n")
    out.write(f"p cnf {f.nv} {len(f.cl)}\n")
    out.write("".join(" ".join(map(str, c)) + " 0\n" for c in f.cl))


if __name__ == "__main__":
    main()
