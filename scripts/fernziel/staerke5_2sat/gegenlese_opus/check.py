#!/usr/bin/env python3
"""Gegenlese Opus zu docs/fernziel/STAERKE5_2SAT_ASTRA.md -- eigener Pruefer.

Unabhaengig von scripts/fernziel/staerke5_2sat/check.py geschrieben (nicht gelesen),
nur Standardbibliothek, deterministisch, kein Seed.

Prinzip: Alle Strukturen werden kombinatorisch aus Wortlisten gewonnen.
 - Bruck-Klassen an einem Punkt P: Cliquen der Groesse q im Graphen "unverbunden an P"
   (nur P gemeinsam); geprueft wird die Gitterstruktur (Turmgraph q x q).
 - Ebene Pi_P: explizit als Inzidenzstruktur gebaut (Punkte V, sichtbare Punkte,
   Zusatzlinien; Geraden Kreise durch P, sichtbare Erzeuger, zwei Zusatzgeraden) und
   auf die Axiome einer projektiven Ebene geprueft.
 - Ovalpunkte: fuer jeden Punkt R ausserhalb des Bogens wird geprueft, ob B+R ein
   (q+1)-Bogen ist (alle Geraden).
 - FL-Tabellen: direkt aus Kreisvergleichen, unabhaengig vom Bogentest.
Polynomkoordinaten werden nur zum Erzeugen der Modelle und als Positivkontrolle
(Vergleich mit der bekannten Ergaenzung "Leitkoeffizient") benutzt.
"""
import sys
from itertools import combinations, product
from collections import Counter

FAILS = []


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        print("FAIL:", msg)
    return cond


def agree(u, v, cols=None):
    if cols is None:
        return sum(1 for a, b in zip(u, v) if a == b)
    return sum(1 for j in cols if u[j] == v[j])


# ---------------------------------------------------------------- Gitter (Bruck)

def grid(words, idx, cols, q):
    """Bruck-Gitter auf den Woertern idx (Projektion auf cols).
    Rueckgabe: lines (Liste von frozensets), cls[line_id] in {0,1},
    on[(i,k)] = line_id der k-Linie durch i."""
    S = set(idx)
    adj = {i: set() for i in idx}
    for i, j in combinations(idx, 2):
        if agree(words[i], words[j], cols) == 0:
            adj[i].add(j)
            adj[j].add(i)
    ok = all(len(adj[i]) == 2 * (q - 1) for i in idx)
    lines = {}
    for i in idx:
        n = min(adj[i])
        L1 = frozenset({i, n} | (adj[i] & adj[n]))
        L2 = frozenset({i} | (adj[i] - L1))
        for L in (L1, L2):
            ok &= len(L) == q and all(b in adj[a] for a, b in combinations(L, 2))
            lines[L] = True
    lines = list(lines)
    ok &= len(lines) == 2 * q
    i0 = min(idx)
    through = [L for L in lines if i0 in L]
    ok &= len(through) == 2
    cls = []
    for L in lines:
        k = [kk for kk in (0, 1) if L == through[kk] or not (L & through[kk])]
        ok &= len(k) == 1
        cls.append(k[0] if k else -1)
    for k in (0, 1):
        part = [L for L, c in zip(lines, cls) if c == k]
        ok &= len(part) == q and set().union(*part) == S
    for a, b in combinations(range(len(lines)), 2):
        inter = len(lines[a] & lines[b])
        ok &= inter == (0 if cls[a] == cls[b] else 1)
    on = {}
    for lid, L in enumerate(lines):
        for i in L:
            on[(i, cls[lid])] = lid
    return lines, cls, on, ok


# ---------------------------------------------------------------- Ebene Pi

class Plane:
    """Duale projektive Vervollstaendigung des Netzes (idx auf cols) samt Gitter."""

    def __init__(self, words, idx, cols, q, G):
        lines, cls, on, _ = G
        self.q, self.cols, self.lines, self.cls = q, cols, lines, cls
        pts = ["V"] + [("u", j, s) for j in cols for s in range(q)] + [("r", l) for l in range(len(lines))]
        self.pid = {p: n for n, p in enumerate(pts)}
        L = []
        self.zline = {}
        for i in idx:
            mem = {self.pid[("u", j, words[i][j])] for j in cols}
            mem |= {self.pid[("r", on[(i, 0)])], self.pid[("r", on[(i, 1)])]}
            self.zline[i] = len(L)
            L.append(frozenset(mem))
        self.gline = {}
        for j in cols:
            self.gline[j] = len(L)
            L.append(frozenset({0} | {self.pid[("u", j, s)] for s in range(q)}))
        self.eline = {}
        for k in (0, 1):
            self.eline[k] = len(L)
            L.append(frozenset({0} | {self.pid[("r", l)] for l in range(len(lines)) if cls[l] == k}))
        self.L = L
        self.pts = pts
        self.through = [[] for _ in pts]
        for n, mem in enumerate(L):
            for p in mem:
                self.through[p].append(n)

    def is_projective(self):
        q, npts = self.q, len(self.pts)
        ok = npts == q * q + q + 1 and len(self.L) == npts
        ok &= all(len(m) == q + 1 for m in self.L)
        ok &= all(len(t) == q + 1 for t in self.through)
        tsets = [set(t) for t in self.through]
        for a, b in combinations(range(npts), 2):
            if len(tsets[a] & tsets[b]) != 1:
                return False
        return ok

    def arc_of(self, word):
        return {0} | {self.pid[("u", j, word[j])] for j in self.cols}

    def completions(self, B):
        """(ist Bogen, Liste der Punkte R ausserhalb B mit B+R Bogen)."""
        cnt = [len(m & B) for m in self.L]
        if max(cnt) > 2:
            return False, []
        out = []
        for p in range(len(self.pts)):
            if p in B:
                continue
            if all(cnt[n] <= 1 for n in self.through[p]):
                out.append(p)
        return True, out


# ---------------------------------------------------------------- Modelle

def miquel(q):
    W = [tuple((a * x * x + b * x + c) % q for x in range(q)) for a in range(q) for b in range(q) for c in range(q)]
    om = [a for a in range(q) for b in range(q) for c in range(q)]
    return W, om


def rs4(q):
    """RS der Laenge q+1, Dimension 4: Spalten x=0..q-1, Spalte q = a3 (unendlich)."""
    W, co = [], []
    for a0, a1, a2, a3 in product(range(q), repeat=4):
        W.append(tuple((a0 + a1 * x + a2 * x * x + a3 * x ** 3) % q for x in range(q)) + (a3,))
        co.append((a0, a1, a2, a3))
    return W, co


# ---------------------------------------------------------------- Fastebene: Teil A

def fastebene(q, star_points, full_fl):
    W, om = miquel(q)
    n = len(W)
    cols = list(range(q))
    thru = {(x, y): [i for i in range(n) if W[i][x] == y] for x in cols for y in range(q)}
    okoa = all(agree(W[i], W[j]) <= 2 for i, j in combinations(range(n), 2)) if q <= 7 else True
    check(okoa, f"q={q}: Fastebene, zwei Kreise hoechstens zwei Punkte")
    grids = {}
    gok = True
    for P, idx in thru.items():
        J = [j for j in cols if j != P[0]]
        grids[P] = grid(W, idx, J, q)
        gok &= grids[P][3]
    check(gok, f"q={q}: Bruck-Gitter (Turmgraph, genau zwei Klassen) an allen {len(thru)} Punkten")
    # Positivkontrolle: omega-Fasern sind an jedem Punkt eine der zwei Klassen
    omc = {}
    for P, G in grids.items():
        lines, cls, on, _ = G
        k = [kk for kk in (0, 1) if all(len({om[i] for i in L}) == 1 for L, c in zip(lines, cls) if c == kk)]
        check(len(k) == 1, f"q={q}: omega-Klasse an {P} eindeutig unter den zwei Klassen")
        omc[P] = k[0]

    stats = Counter()
    for P in star_points:
        J = [j for j in cols if j != P[0]]
        ZP = thru[P]
        sZP = set(ZP)
        GP = grids[P]
        Pi = Plane(W, ZP, J, q, GP)
        if q <= 7 or P == star_points[0]:
            check(Pi.is_projective(), f"q={q}: Pi_{P} ist projektive Ebene der Ordnung q")
            stats["Ebenen"] += 1
        # §1: jeder Kreis d ausserhalb Z_P: q-Bogen, genau ein Ergaenzungspunkt, auf Zusatzgerade
        Rstar = {}
        for d in range(n):
            if d in sZP:
                continue
            isarc, comp = Pi.completions(Pi.arc_of(W[d]))
            check(isarc, f"q={q}: B_P(d) Bogen, P={P}, d={d}")
            check(len(comp) == 1, f"q={q}: genau ein Ovalpunkt, P={P}, d={d}, {len(comp)}")
            if comp:
                p = Pi.pts[comp[0]]
                check(p[0] == "r", f"q={q}: Ovalpunkt auf Zusatzgerade, P={P}, d={d}")
                Rstar[d] = p[1]
            stats["Boegen"] += 1
        # §2: s(d) je d, Feinpruefung je Klassenpaar, Tabelle F(P,U)
        lines_P, cls_P, on_P, _ = GP
        Ftab = {}
        for U in thru:
            if U[0] == P[0]:
                continue
            ZU = thru[U]
            lines_U, cls_U, on_U, _ = grids[U]
            sd_all = set()
            for d in ZU:
                if d in sZP:
                    continue
                if d in Rstar:
                    lid = Rstar[d]
                    kP = cls_P[lid]
                    zs = [z for z in lines_P[lid] if W[z][U[0]] == U[1]]
                    check(len(zs) == 1, f"q={q}: Gerade RU eindeutig, P={P},U={U},d={d}")
                    z = zs[0]
                    check(agree(W[z], W[d]) == 1, f"q={q}: z trifft d nur in U")
                    kU = [k for k in (0, 1) if on_U[(z, k)] == on_U[(d, k)]]
                    check(len(kU) == 1, f"q={q}: genau eine gemeinsame Gitterlinie von d,z an U")
                    s = (kP, kU[0])
                else:
                    s = None
                sd_all.add(s)
                # Feinpruefung: fuer jedes Klassenpaar direkte d-Bedingung <=> Paar == s(d)
                for kP2, kU2 in product((0, 1), repeat=2):
                    zz = [z for z in lines_U[on_U[(d, kU2)]] if W[z][P[0]] == P[1]]
                    check(len(zz) == 1, "eindeutiger Kreis durch P in der kU-Linie von d")
                    lineR = lines_P[on_P[(zz[0], kP2)]]
                    direct = all(agree(W[c1], W[d]) <= 1 for c1 in lineR)
                    check(direct == ((kP2, kU2) == s), f"q={q}: d-Teil von FL <=> Ovalpunkt, P={P},U={U},d={d},{(kP2,kU2)}")
                    stats["Feinpruefungen"] += 1
            F_arc = set(sd_all) if (len(sd_all) == 1 and None not in sd_all) else set()
            Ftab[U] = F_arc
            if full_fl:
                # direkte FL-Tabelle aus Kreisvergleichen (1,1,2)-Tripel
                F_dir = set()
                common = [c for c in ZP if W[c][U[0]] == U[1]]
                for kP2, kU2 in product((0, 1), repeat=2):
                    flat = True
                    for c in common:
                        A = [c1 for c1 in lines_P[on_P[(c, kP2)]] if c1 != c]
                        Bq = [c2 for c2 in lines_U[on_U[(c, kU2)]] if c2 != c]
                        if any(agree(W[c1], W[c2]) >= 2 for c1 in A for c2 in Bq):
                            flat = False
                            break
                    if flat:
                        F_dir.add((kP2, kU2))
                check(F_dir == F_arc, f"q={q}: F direkt == F Bogen, P={P}, U={U}")
                check(F_dir == {(omc[P], omc[U])}, f"q={q}: F(P,U) = (omega,omega)")
                stats["FL-Tabellen direkt"] += 1
        # §3: Sternkriterium und Rekonstruktion
        check(all(len(F) == 1 for F in Ftab.values()), f"q={q}: alle Sterntabellen einelementig, P={P}")
        kPs = {next(iter(F))[0] for F in Ftab.values() if F}
        check(len(kPs) == 1, f"q={q}: eine Klasse an P im ganzen Stern, P={P}")
        kP = kPs.pop()
        new = [None] * n
        for c in ZP:
            new[c] = on_P[(c, kP)]
        for d, lid in Rstar.items():
            check(cls_P[lid] == kP, f"q={q}: Ovalpunkt auf der gewaehlten Zusatzgeraden")
            new[d] = lid
        sym = {l: t for t, l in enumerate(sorted(set(new)))}
        newcol = [sym[x] for x in new]
        check(len(sym) == q, f"q={q}: q neue Symbole")

        def is_oa3(col):
            for x1, x2 in combinations(cols, 2):
                if len({(W[i][x1], W[i][x2], col[i]) for i in range(n)}) != n:
                    return False
            return True

        check(is_oa3(newcol), f"q={q}: rekonstruierte Spalte gibt OA(q^3;3,q+1,q), P={P}")
        # gleich der bekannten Ergaenzung bis auf Umbenennung
        check(len({(newcol[i], om[i]) for i in range(n)}) == q, f"q={q}: Rekonstruktion = omega bis auf Umbenennung")
        # Negativkontrolle: ein Symbol veraendert -> kein OA
        bad = list(newcol)
        bad[0] = (bad[0] + 1) % q
        check(not is_oa3(bad), f"q={q}: Mutation wird erkannt")
        stats["Sterne"] += 1
    return stats


# ---------------------------------------------------------------- RS-Modell: Teil B (§4, §5)

def rs_teil(q, enumerate_arcs):
    W, co = rs4(q)
    n = len(W)
    J = list(range(1, q))           # x in F_q^*
    Zi = [i for i in range(n) if co[i][0] == 0 and co[i][3] == 0]
    F1 = [i for i in range(n) if co[i][0] == 0 and co[i][3] != 0]   # durch P=(0,0), nicht P'
    F2 = [i for i in range(n) if co[i][3] == 0 and co[i][0] != 0]   # durch P'=(inf,0), nicht P
    check(len(Zi) == q * q and len(F1) == len(F2) == q * q * (q - 1), f"q={q}: RS Familiengroessen")
    G = grid(W, Zi, J, q)
    check(G[3], f"q={q}: RS Kern Z hat Bruck-Gitter")
    Pi = Plane(W, Zi, J, q, G)
    check(Pi.is_projective(), f"q={q}: RS Ebene ueber Z projektiv")
    side = {}
    for name, fam in (("F1", F1), ("F2", F2)):
        ks = Counter()
        for i in fam:
            isarc, comp = Pi.completions(Pi.arc_of(W[i]))
            check(isarc and len(comp) == 1, f"q={q}: RS {name} Bogen mit genau einem Ovalpunkt")
            p = Pi.pts[comp[0]]
            check(p[0] == "r", f"q={q}: RS Ovalpunkt auf Zusatzgerade")
            ks[G[1][p[1]]] += 1
        check(len(ks) == 1, f"q={q}: RS {name} alle Ovalpunkte auf einer Zusatzgeraden {dict(ks)}")
        side[name] = next(iter(ks))
    check(side["F1"] != side["F2"], f"q={q}: RS F1, F2 auf verschiedenen Zusatzgeraden")
    diff1 = len(F1) if side["F1"] == 0 else -len(F1)
    diff2 = len(F2) if side["F2"] == 0 else -len(F2)
    check({diff1, diff2} == {q * q * (q - 1), -q * q * (q - 1)}, f"q={q}: Differenz +-q^2(q-1)")
    # Kern-Klassen in Koordinaten: Klasse 'gleiches a1' und 'gleiches a2'
    # (nur Kontrolle der Benennung in §5: x=0 <-> a1, Ferngerade <-> a2)
    names = {}
    for k in (0, 1):
        Ls = [L for L, c in zip(G[0], G[1]) if c == k]
        if all(len({co[i][1] for i in L}) == 1 for L in Ls):
            names[k] = "x=0"
        elif all(len({co[i][2] for i in L}) == 1 for L in Ls):
            names[k] = "Ferngerade"
    check(names.get(side["F1"]) == "x=0" and names.get(side["F2"]) == "Ferngerade",
          f"q={q}: Quadratiken auf x=0, c/x-Familie auf Ferngerade")
    # §4: jede Familie bijektiv auf das Komplement der Z-Projektion, je drei Spalten
    trip = 0
    for T in combinations(J, 3):
        pz = [tuple(W[i][j] for j in T) for i in Zi]
        p1 = Counter(tuple(W[i][j] for j in T) for i in F1)
        p2 = Counter(tuple(W[i][j] for j in T) for i in F2)
        comp = set(product(range(q), repeat=3)) - set(pz)
        ok = len(set(pz)) == q * q and set(p1) == comp and set(p2) == comp
        ok &= max(p1.values()) == 1 and max(p2.values()) == 1
        check(ok, f"q={q}: RS Dreispalten-Bijektion auf Komplement, T={T}")
        # gepaarte Woerter stimmen auf allen q+1 Spalten genau an T ueberein
        m2 = {tuple(W[i][j] for j in T): i for i in F2}
        for i in F1:
            k = m2[tuple(W[i][j] for j in T)]
            if agree(W[i], W[k]) != 3:
                check(False, f"q={q}: gepaartes Paar mit !=3 Uebereinstimmungen")
                break
        trip += 1
    out = {"Spaltentripel": trip}
    if enumerate_arcs:
        # alle q-Boegen durch V mit je einem Punkt auf jedem sichtbaren Erzeuger
        Zw = [W[i] for i in Zi]
        mask = {(j, s): sum(1 << t for t, z in enumerate(Zw) if z[j] == s) for j in J for s in range(q)}
        arcs = []

        def rec(pos, chosen, one, two):
            # one/two: Kern-Geraden (Kreise aus Z) mit genau 1 bzw. 2 gewaehlten Punkten
            if pos == len(J):
                arcs.append(tuple(chosen))
                return
            j = J[pos]
            for s in range(q):
                m = mask[(j, s)]
                if m & two:
                    continue
                ntwo = two | (one & m)
                rec(pos + 1, chosen + [s], (one ^ m) & ~ntwo, ntwo)

        rec(0, [], 0, 0)
        fam = {tuple(W[i][j] for j in J) for i in F1 + F2}
        check(len(arcs) == 2 * (q - 1) * q * q, f"q={q}: Zahl der q-Boegen {len(arcs)} == 2(q-1)q^2")
        check(set(arcs) == fam, f"q={q}: q-Boegen = Projektionen von F1 und F2")
        ncomp = Counter()
        for a in arcs:
            B = {0} | {Pi.pid[("u", j, s)] for j, s in zip(J, a)}
            _, comp = Pi.completions(B)
            ncomp[len(comp)] += 1
        check(set(ncomp) == {1}, f"q={q}: jeder q-Bogen hat genau einen Ovalpunkt (kein vollstaendiger q-Bogen)")
        per = Counter()
        T = J[:3]
        for a in arcs:
            per[tuple(a[J.index(j)] for j in T)] += 1
        pz = {tuple(W[i][j] for j in T) for i in Zi}
        check(all(per.get(t, 0) == (0 if t in pz else 2) for t in product(range(q), repeat=3)),
              f"q={q}: je nicht kollinearem Tripel genau zwei Boegen")
        out["q-Boegen"] = len(arcs)
    return out


def arithmetik():
    rows = []
    for q in (15, 17, 19, 21, 23, 25):
        m = q ** 3 * (q + 2) + 1
        check(m % 4 == 0, f"q={q}: (q^3(q+2)+1)/4 ganzzahlig")
        T = q * q * (q + 2) * (q + 1) // 2
        mant = (q * (q + 2)) ** 2 // 4
        check(T - mant == m // 4, f"q={q}: Mantel-Differenz")
        lb = -(-q * q // 2) * (m // 4)
        tabs = T * (q * q) * (q * (q - 1)) // 2
        rows.append((q, m // 4, lb, tabs))
    check(rows[0][2] == 1620872, "q=15: 1 620 872")
    return rows


def main():
    print("STAERKE5-2SAT-GEGENLESE-OPUS | eigener Pruefer, miquelsches Modell und RS-Modell")
    for q, full in ((5, True), (7, True)):
        W, _ = miquel(q)
        pts = [(x, y) for x in range(q) for y in range(q)]
        st = fastebene(q, pts, full)
        print(f"q={q} Fastebene: Sterne={st['Sterne']}, Ebenen={st['Ebenen']}, Boegen={st['Boegen']}, "
              f"Feinpruefungen={st['Feinpruefungen']}, FL-Tabellen direkt={st['FL-Tabellen direkt']}")
    st = fastebene(11, [(0, 0), (3, 5)], True)
    print(f"q=11 Fastebene: Sterne={st['Sterne']}, Ebenen={st['Ebenen']}, Boegen={st['Boegen']}, "
          f"Feinpruefungen={st['Feinpruefungen']}, FL-Tabellen direkt={st['FL-Tabellen direkt']}")
    for q, en in ((5, True), (7, True), (11, True), (13, False)):
        o = rs_teil(q, en)
        print(f"q={q} RS-Ableitung: Spaltentripel={o['Spaltentripel']}, "
              f"q-Boegen={o.get('q-Boegen', 'nicht aufgezaehlt')}")
    for q, nonext, lb, tabs in arithmetik():
        print(f"q={q}: nicht ergaenzbare Fastebenen >= {nonext}, leere Tabellen >= {lb}, Tabellen insgesamt {tabs}")
    print("FAIL" if FAILS else "OK", len(FAILS))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
