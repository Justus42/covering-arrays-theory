#!/usr/bin/env python3
"""Staerke 5, Hall-Ebene der Ordnung 25: q-Boegen der Form B_P(d) je Tripel tau.

Aufruf: run.py ARBEITSVERZEICHNIS (enthaelt die uebersetzten Programme arcs, taustat).
Nur Standardbibliothek; deterministisch (feste Startwerte fuer die Untergruppenwahl).

Eine Lage ist (Ebene Pi, Punkt V, zwei Geraden a, b durch V).  Die uebrigen q-1
Geraden durch V sind die Erzeuger.  Ein Bogen der Form ist ein q-Bogen aus V und
genau einem Punkt je Erzeuger (Tangenten in V: a und b).  tau ist ein nicht
kollineares Tripel sichtbarer Punkte auf drei verschiedenen Erzeugern.
"""
import os
import random
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from math import comb

import orbits as O
import planes as P

WORK = sys.argv[1]
JOBS = int(os.environ.get("JOBS", "4"))
FAILS = []


def out(*a):
    print(*a, flush=True)


def check(cond, msg):
    if not cond:
        FAILS.append(msg)
        out("FEHLER:", msg)
    return cond


# ------------------------------------------------------------------ Ebenen

class Plane:
    def __init__(self, name, q, lines, dual=False):
        self.name, self.q = name, q
        n = len(lines)
        if dual:
            thr = [[] for _ in range(n)]
            for li, L in enumerate(lines):
                for p in L:
                    thr[p].append(li)
            lines = thr
        self.n, self.lines = n, [sorted(L) for L in lines]
        self.pair = P.check_plane(n, self.lines, q)        # Axiome
        self.geo = P.Geo(n, self.lines, self.pair)
        self.sets = self.geo.sets
        self.thr = self.geo.thr
        self.file = os.path.join(WORK, name + ".txt")
        with open(self.file, "w") as f:
            f.write("%d %d\n" % (n, q + 1))
            for L in self.lines:
                f.write(" ".join(map(str, L)) + "\n")

    def collinear(self, a, b, c):
        return c in self.sets[self.geo.join(a, b)]


class Lage:
    """Lage (V, a, b) in einer Ebene; Erzeuger in aufsteigender Geradennummer."""

    def __init__(self, pl, V, a, b):
        self.pl, self.V, self.a, self.b = pl, V, a, b
        thr = pl.thr[V]
        assert a in thr and b in thr and a != b
        self.gens = [g for g in sorted(thr) if g not in (a, b)]
        self.genof, self.posof = {}, {}
        for gi, g in enumerate(self.gens):
            vis = [p for p in pl.lines[g] if p != V]
            for i, p in enumerate(vis):
                self.genof[p], self.posof[p] = gi, i

    def check_arc(self, arc):
        """arc: Punkte (ohne V), je einer pro Erzeuger, mit V ein Bogen."""
        pl = self.pl
        if sorted(self.genof.get(p, -1) for p in arc) != list(range(len(self.gens))):
            return False
        pts = list(arc) + [self.V]
        used = set()
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                L = pl.geo.join(pts[i], pts[j])
                if L in used:
                    return False
                used.add(L)
        return True

    def completions(self, arc):
        """Alle Punkte R ungleich V, die arc + V zu einem Oval ergaenzen (alle Punkte
        der Ebene geprueft).  Rueckgabe: Liste von R."""
        pl = self.pl
        pts = list(arc) + [self.V]
        sec = set()
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                sec.add(pl.geo.join(pts[i], pts[j]))
        S = set(pts)
        return [R for R in range(pl.n) if R not in S and not any(L in sec for L in pl.thr[R])]

    def side(self, R):
        if R is None:
            return 0
        return 1 if R in self.pl.sets[self.a] else 2


# ------------------------------------------------------------------ Programme

def run_arcs(lage, tasks):
    """tasks: Listen fester Punkte.  Rueckgabe: (Boegen je Aufgabe, Knoten je Aufgabe)."""
    inp = "".join("%d %s\n" % (len(t), " ".join(map(str, t))) for t in tasks)
    res = subprocess.run([os.path.join(WORK, "arcs"), lage.pl.file, str(lage.V), str(lage.a), str(lage.b)],
                         input=inp, capture_output=True, text=True, check=True).stdout
    arcs = [[] for _ in tasks]
    nodes = [0] * len(tasks)
    for line in res.split("\n"):
        w = line.split()
        if not w:
            continue
        if w[0] == "A":
            arcs[int(w[1])].append(tuple(int(x) for x in w[2:]))
        elif w[0] == "N":
            check(len(w) == 4, "ungueltige Aufgabe " + line)
            check(int(w[2]) == len(arcs[int(w[1])]), "Zahl der Boegen")
            nodes[int(w[1])] = int(w[3])
    return arcs, nodes


def run_parallel(jobs):
    """jobs: Liste (lage, tasks); parallel in JOBS Prozessen."""
    with ThreadPoolExecutor(JOBS) as ex:
        return list(ex.map(lambda j: run_arcs(*j), jobs))


def tau_stats(lage, arc_sides):
    """arc_sides: Liste (arc, side).  Rueckgabe: dict mit Histogrammen von taustat."""
    ng, q = len(lage.gens), lage.pl.q
    lines = ["%d %d %d" % (ng, q, len(arc_sides))]
    for arc, s in arc_sides:
        x = [0] * ng
        for p in arc:
            x[lage.genof[p]] = lage.posof[p]
        lines.append("%d %s" % (s, " ".join(map(str, x))))
    res = subprocess.run([os.path.join(WORK, "taustat")], input="\n".join(lines) + "\n",
                         capture_output=True, text=True, check=True).stdout
    st = {"H": {}, "E": {}, "K": {}, "G": {}, "P": 0}
    for line in res.split("\n"):
        w = line.split()
        if not w:
            continue
        if w[0] == "H":
            st["H"][int(w[1])] = int(w[2])
        elif w[0] == "E":
            st["E"][(int(w[1]), int(w[2]))] = int(w[3])
        elif w[0] == "K":
            st["K"][(int(w[1]), int(w[2]))] = int(w[3])
        elif w[0] == "G":
            st["G"][int(w[1])] = int(w[2])
        elif w[0] == "P":
            st["P"] = int(w[1])
    ntau = comb(ng, 3) * (q ** 3 - q ** 2)
    st["ntau"] = ntau
    st["H"][0] = ntau - sum(st["H"].values())
    st["ge3"] = sum(m for (c, k), m in st["K"].items() if k >= 3)
    return st


def fmt_stats(st):
    h = " ".join("%d:%d" % (c, st["H"][c]) for c in sorted(st["H"]))
    e = " ".join("%d/%d:%d" % (c, e, m) for (c, e), m in sorted(st["E"].items()))
    k = " ".join("%d/%d:%d" % (c, b, m) for (c, b), m in sorted(st["K"].items()))
    g = " ".join("%d:%d" % (c, m) for c, m in sorted(st["G"].items()))
    return ("tau=%d | Boegen je tau %s | (Boegen/ergaenzbar) %s | (Boegen/Clique) %s | Paare mit Schnitt>3: %d"
            " | tau mit zwei Ergaenzungen auf derselben Zusatzgeraden %s") % (
        st["ntau"], h, e or "-", k or "-", st["P"], g or "0")


# ------------------------------------------------------------------ volle Aufzaehlung ohne Gruppe (q klein)

def full_nogroup(lage):
    g1, g2 = lage.gens[0], lage.gens[1]
    V = lage.V
    tasks = [[p1, p2] for p1 in lage.pl.lines[g1] if p1 != V for p2 in lage.pl.lines[g2] if p2 != V]
    arcs, nodes = run_arcs(lage, tasks)
    allarcs = [a for t in arcs for a in t]
    check(len(set(tuple(sorted(a)) for a in allarcs)) == len(allarcs), "Bogen doppelt")
    return allarcs, sum(nodes)


def with_sides(lage, arcs):
    res = []
    for arc in arcs:
        check(lage.check_arc(arc), "kein Bogen der Form")
        Rs = lage.completions(arc)
        check(len(Rs) <= 1, "mehr als ein Ergaenzungspunkt")
        R = Rs[0] if Rs else None
        if R is not None:
            check(R in lage.pl.sets[lage.a] or R in lage.pl.sets[lage.b], "Ergaenzung nicht auf a, b")
        res.append((arc, lage.side(R)))
    return res


def control_pg_small(q):
    pl = Plane("pg%d" % q, q, P.pg2(q)[1])
    out("Ebene PG(2,%d): n=%d, Axiome OK" % (q, pl.n))
    nl, ok_all, narcs, ntau_tot, nodes_tot = 0, True, 0, 0, 0
    for V in range(pl.n):
        thr = pl.thr[V]
        for i in range(len(thr)):
            for j in range(i + 1, len(thr)):
                lage = Lage(pl, V, thr[i], thr[j])
                arcs, nodes = full_nogroup(lage)
                ws = with_sides(lage, arcs)
                st = tau_stats(lage, ws)
                good = (len(arcs) == 2 * (q - 1) * q * q and {c for c, m in st["H"].items() if m} == {2} and st["H"][2] == st["ntau"]
                        and set(st["E"]) == {(2, 2)} and set(st["K"]) == {(2, 2)} and st["P"] == 0
                        and not st["G"])
                sides = sorted(s for _, s in ws)
                good &= sides.count(1) == sides.count(2) == (q - 1) * q * q
                ok_all &= check(good, "PG(2,%d) Lage %s" % (q, (V, thr[i], thr[j])))
                nl += 1
                narcs += len(arcs)
                ntau_tot += st["ntau"]
                nodes_tot += nodes
    out("PG(2,%d): %d Lagen (alle V, alle Paare a,b), je Lage %d Boegen (je %d mit Ergaenzung auf a und auf b),"
        " jedes der %d nicht kollinearen tau in genau 2 Boegen, beide ergaenzbar, Schnitt genau {V} u tau;"
        " zusammen %d tau, Knoten %d: %s" % (q, nl, 2 * (q - 1) * q * q, (q - 1) * q * q,
                                               comb(q - 1, 3) * (q ** 3 - q ** 2), ntau_tot, nodes_tot,
                                               "OK" if ok_all else "FEHLER"))


# ------------------------------------------------------------------ Gruppen, Lagen, Aufgaben

def group_for(pl, comps, dual):
    raw = P.spread_generators(comps)
    base = P.Geo(651, pl.base_lines, pl.base_pair)
    E = []
    for name, g in raw.items():
        check(P.is_collineation(g, base), "keine Kollineation: " + name)
        e = O.Elt(g, P.line_perm(g, base))
        E.append(O.dual_elt(e) if dual else e)
    return E, list(raw)


def lage_orbits(pl, E):
    """Bahnvertreter (V, a, b) mit Bahnlaengen; Stabilisator von V exakt (Schreier)."""
    porb = O.union_find_orbits(list(range(pl.n)), E, O.act_point)
    res = []
    total = 0
    for orb in porb:
        V = min(orb)
        SV, osz = O.schreier_gens(V, E, O.act_point)
        check(osz == len(orb), "Bahnlaenge")
        thr = sorted(pl.thr[V])
        pairs = [(x, y) for i, x in enumerate(thr) for y in thr[i + 1:]]

        def actp(e, pr):
            x, y = e.ln[pr[0]], e.ln[pr[1]]
            return (x, y) if x < y else (y, x)
        for po in O.union_find_orbits(pairs, SV, actp):
            a, b = po[0]
            res.append((V, a, b, len(orb), len(po), SV))
            total += len(orb) * len(po)
    check(total == pl.n * comb(pl.q + 1, 2), "Lagen nicht vollstaendig")
    return porb, res


def random_stab(gens, x, act, rnd, k):
    """k zufaellige Schreier-Erzeuger des Stabilisators von x (Untergruppe; jede
    Untergruppe genuegt, sie macht nur die Aufgabenbahnen feiner)."""
    T = O.orbit_transversal(x, gens, act)
    items = list(T.items())
    outl = []
    for _ in range(k):
        y, t = items[rnd.randrange(len(items))]
        g = gens[rnd.randrange(len(gens))]
        s = T[act(g, y)].inv() * g * t
        assert act(s, x) == x
        outl.append(s)
    return outl


def plan_tasks(lage, SV, seed):
    rnd = random.Random(seed)

    def actp(e, pr):
        x, y = e.ln[pr[0]], e.ln[pr[1]]
        return (x, y) if x < y else (y, x)
    K = random_stab(SV, (lage.a, lage.b), actp, rnd, 60)
    V = lage.V
    best = None
    for g1 in lage.gens[:6]:
        K1 = random_stab(K, g1, O.act_line, rnd, 40)
        for g2 in lage.gens:
            if g2 == g1:
                continue
            K2 = random_stab(K1, g2, O.act_line, rnd, 30)
            items = [(p1, p2) for p1 in lage.pl.lines[g1] if p1 != V for p2 in lage.pl.lines[g2] if p2 != V]
            orb = O.union_find_orbits(items, K2, lambda e, pr: (e.pt[pr[0]], e.pt[pr[1]]))
            if best is None or len(orb) < len(best[3]):
                best = (g1, g2, K2, orb)
    g1, g2, K2, orb = best
    for e in K2:
        assert e.pt[V] == V and {e.ln[lage.a], e.ln[lage.b]} == {lage.a, lage.b}
        assert e.ln[g1] == g1 and e.ln[g2] == g2
    return g1, g2, K2, [(o[0], len(o)) for o in orb]


def full_group(lage, SV, seed, label):
    """Vollstaendige Aufzaehlung ueber Bahnvertreter der Startpaare und Ausrollen."""
    g1, g2, K2, tasks = plan_tasks(lage, SV, seed)
    chunks, idx = [], []
    for i in range(0, len(tasks), 4):
        part = tasks[i:i + 4]
        chunks.append((lage, [list(rep) for rep, _ in part]))
        idx.append(list(range(i, i + len(part))))
    return g1, g2, K2, tasks, chunks, idx


def expand(lage, K2, tasks, results):
    """results[i] = Boegen durch Aufgabe i.  Ausrollen jedes Bogens zu seiner Bahn unter
    der von K2 erzeugten Gruppe (Bahnalgorithmus auf Boegen).  Rueckgabe: Liste
    (Bogen, Ergaenzungspunkt oder -1)."""
    full = {}
    expect = 0
    for (rep, size), arcs in zip(tasks, results):
        expect += size * len(arcs)
        for arc in arcs:
            check(lage.check_arc(arc), "kein Bogen der Form")
            Rs = lage.completions(arc)
            check(len(Rs) <= 1, "mehr als ein Ergaenzungspunkt")
            start = (tuple(sorted(arc)), Rs[0] if Rs else -1)
            if start[0] in full:
                continue
            full[start[0]] = start[1]
            queue = [start]
            for A, R in queue:
                for k in K2:
                    B = tuple(sorted(k.pt[p] for p in A))
                    if B not in full:
                        R2 = k.pt[R] if R >= 0 else -1
                        full[B] = R2
                        queue.append((B, R2))
    check(len(full) == expect, "Ausrollen: %d statt %d" % (len(full), expect))
    return sorted(full.items())


# ------------------------------------------------------------------ Hauptteil

def translation_planes():
    res = {}
    for kind in ("desarg", "hall"):
        comps = P.spread(kind)
        n, lines = P.translation_plane(comps)
        res[kind] = (comps, lines)
    return res


def main():
    out("== 1. Kontrollen PG(2,5), PG(2,7): alle Lagen, alle tau")
    control_pg_small(5)
    control_pg_small(7)

    out("== 2. Ebenen der Ordnung 25")
    tp = translation_planes()
    pg25 = Plane("pg25", 25, P.pg2(25)[1])
    t, bad, _ = P.desargues_search(pg25.geo, 3000, 11, False)
    out("PG(2,25) homogen: n=%d, Axiome OK; Desargues-Stichprobe %d Konfigurationen, Verletzungen %d" % (pg25.n, t, bad))
    check(bad == 0, "Desargues in PG(2,25)")
    planes = {}
    for kind in ("desarg", "hall"):
        comps, lines = tp[kind]
        for dual in (False, True):
            name = {"desarg": "D25", "hall": "H25"}[kind] + ("dual" if dual else "")
            pl = Plane(name, 25, lines, dual)
            pl.base_lines = [sorted(L) for L in lines]
            pl.base_pair = P.check_plane(651, pl.base_lines, 25)
            planes[name] = (pl, comps, dual)
            t, bad, wit = P.desargues_search(pl.geo, 3000, 11, False)
            out("%s: n=%d, Axiome OK; Desargues-Stichprobe %d Konfigurationen, Verletzungen %d%s" % (
                name, pl.n, t, bad, "" if wit is None else ", erster Zeuge (O,A,B,C,A',B',C',X,Y,Z)=%s" % (wit,)))
            check((bad == 0) == (kind == "desarg"), "Desargues-Befund " + name)

    out("== 3. Kollineationen und Lagen")
    jobs, meta = [], []
    for name in ("H25", "H25dual", "D25dual"):
        pl, comps, dual = planes[name]
        E, gnames = group_for(pl, comps, dual)
        porb, lagen = lage_orbits(pl, E)
        out("%s: Erzeuger %s als Kollineationen geprueft; Punktbahnen %s; Lagenbahnen %d (Summe der Bahnlaengen = %d = n*C(q+1,2))" % (
            name, ",".join(gnames), [len(o) for o in porb], len(lagen), pl.n * comb(26, 2)))
        for (V, a, b, vo, po, SV) in lagen:
            if name == "D25dual" and (V, a, b) not in ((650, 625, 626), (650, 631, 632)):
                continue
            lage = Lage(pl, V, a, b)
            seed = 1000 * V + 7 * a + b
            g1, g2, K2, tasks, chunks, idx = full_group(lage, SV, seed, name)
            meta.append((name, lage, vo, po, g1, g2, K2, tasks, len(jobs), len(chunks)))
            jobs.extend(chunks)
            out("  Lage %s V=%d a=%d b=%d: |V-Bahn|=%d, |Paarbahn|=%d, Startgeraden %d,%d, Untergruppe K2 mit %d Erzeugern, Aufgaben %d" % (
                name, V, a, b, vo, po, g1, g2, len(K2), len(tasks)))

    out("== 4. Vollstaendige Aufzaehlung (%d Teilauftraege, %d Prozesse)" % (len(jobs), JOBS))
    results = run_parallel(jobs)
    summary = []
    store = {}
    expanded = []
    for (name, lage, vo, po, g1, g2, K2, tasks, j0, nj) in meta:
        per_task, nodes = [], 0
        for r in results[j0:j0 + nj]:
            per_task.extend(r[0])
            nodes += sum(r[1])
        arc_R = expand(lage, K2, tasks, per_task)
        arc_sides = [(a, lage.side(R if R >= 0 else None)) for a, R in arc_R]
        expanded.append((name, lage, vo, po, nodes, arc_sides))
        store[(name, lage.V, lage.a, lage.b)] = (lage, set(a for a, _ in arc_R), arc_R)
    with ThreadPoolExecutor(JOBS) as ex:
        stats = list(ex.map(lambda x: tau_stats(x[1], x[5]), expanded))
    for (name, lage, vo, po, nodes, arc_sides), st in zip(expanded, stats):
        sides = [s for _, s in arc_sides]
        out("Lage %s V=%d {a,b}={%d,%d} (|V-Bahn| %d, |Paarbahn| %d): Knoten %d, Boegen %d (Ergaenzung auf a %d, auf b %d, keine %d)" % (
            name, lage.V, lage.a, lage.b, vo, po, nodes, len(arc_sides), sides.count(1), sides.count(2), sides.count(0)))
        out("   " + fmt_stats(st))
        summary.append((name, lage, vo, po, len(arc_sides), st))

    out("== 5. Kontrolle PG(2,25)")
    for (name, lage, vo, po, nar, st) in summary:
        if name != "D25dual":
            continue
        good = nar == 2 * 24 * 625 and {c for c, m in st["H"].items() if m} == {2} and set(st["K"]) == {(2, 2)} and set(st["E"]) == {(2, 2)} and st["P"] == 0 and not st["G"]
        check(good, "PG(2,25) Translationslage")
        out("D25dual V=%d {%d,%d}: %d Boegen, jedes tau in genau 2, beide ergaenzbar, Schnitt genau {V} u tau: %s" % (
            lage.V, lage.a, lage.b, nar, "OK" if good else "FEHLER"))
    rnd = random.Random(25)
    V = 0
    thr = sorted(pg25.thr[V])
    for trial in range(3):
        a, b = rnd.sample(thr, 2)
        lage = Lage(pg25, V, a, b)
        taus = []
        while len(taus) < 4:
            gs = rnd.sample(lage.gens, 3)
            ps = [rnd.choice([p for p in pg25.lines[g] if p != V]) for g in gs]
            if not pg25.collinear(*ps):
                taus.append(ps)
        arcs, nodes = run_arcs(lage, taus)
        for tau, A in zip(taus, arcs):
            ws = with_sides(lage, A)
            good = len(A) == 2 and sorted(s for _, s in ws) == [1, 2] and len(set(A[0]) & set(A[1])) == 3
            check(good, "PG(2,25) homogen tau %s" % tau)
        out("PG(2,25) homogen V=%d a=%d b=%d: 4 Stichproben-tau, je genau 2 Boegen (eine Ergaenzung auf a, eine auf b), Schnitt genau tau; Knoten %d" % (
            V, a, b, sum(nodes)))

    out("== 6. Positivkontrolle in Hall(25): Ovale aus Kegelschnitten")
    hall_oval_control(planes, store)

    out("== 7. Sind die Ovale von H25 Kegelschnitte von PG(2,25)?")
    conic_check(planes, store)

    out("== 8. Zusammenfassung Hall(25) und dual")
    for (name, lage, vo, po, nar, st) in summary:
        if name == "D25dual":
            continue
        out("%s V=%d {%d,%d}: Boegen %d; tau mit >=1 Bogen %d, >=2 %d (davon zwei Ergaenzungen auf derselben"
            " Zusatzgeraden %d), >=3 %d, mit 3 paarweise genau in tau schneidenden Boegen %d von %d" % (
                name, lage.V, lage.a, lage.b, nar, st["ntau"] - st["H"][0],
                sum(m for c, m in st["H"].items() if c >= 2), sum(st["G"].values()),
                sum(m for c, m in st["H"].items() if c >= 3), st["ge3"], st["ntau"]))
    out("Fehler: %d" % len(FAILS))
    out("OK" if not FAILS else "NICHT OK")


def nullspace(rows, F):
    """Kern einer Matrix ueber GF(25) (Zeilen = Gleichungen); Rueckgabe Basisvektoren."""
    m = [list(x) for x in rows]
    ncol = len(m[0])
    piv = []
    r = 0
    for c in range(ncol):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        inv = F.inv[m[r][c]]
        m[r] = [F.mul[inv][x] for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                f = m[i][c]
                m[i] = [F.add[x][F.neg[F.mul[f][y]]] for x, y in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * ncol
        v[fc] = 1
        for i, pc in enumerate(piv):
            v[pc] = F.neg[m[i][fc]]
        basis.append(v)
    return basis


def conic_check(planes, store):
    """Jedes Oval O = Bogen u {V, R} aus der Aufzaehlung: in H25 als Punktmenge, in
    H25dual als Geradenmenge von H25.  Geprueft wird, ob O ein nicht ausgearteter
    Kegelschnitt (bzw. die Tangentenmenge eines solchen, in Geradenkoordinaten) von
    PG(2,25) ist.  Affine Punkte (x, y) -> (x : y : 1), Fernpunkt der Faser y = m x
    (m nicht in GF(5)) -> (1 : m : 0); affine Gerade y = m x + c -> [m : -1 : c].
    Punkte bzw. Geraden mit Richtung in D haben keine solche Entsprechung."""
    F = P.f25()
    comps = planes["H25"][1]
    slope = {}
    for i in range(6, 26):
        m = next(m for m in range(25) if (1 + 25 * m) in comps[i])
        slope[i] = m
    pl_base = planes["H25"][0]

    def coords_point(p):
        if p < 625:
            return (p % 25, p // 25, 1)
        i = p - 625
        return (1, slope[i], 0) if i >= 6 else None

    def coords_line(li):
        if li == 650:                               # Ferngerade
            return None
        L = pl_base.lines[li]
        i = max(L) - 625
        if i < 6:
            return None
        x0, y0 = L[0] % 25, L[0] // 25
        m = slope[i]
        return (m, F.neg[1], F.add[y0][F.neg[F.mul[m][x0]]])

    def mono(v):
        X, Y, Z = v
        return [F.mul[X][X], F.mul[X][Y], F.mul[Y][Y], F.mul[X][Z], F.mul[Y][Z], F.mul[Z][Z]]

    half = F.inv[2]

    def det3(M):
        def t(a, b, c):
            return F.mul[a][F.mul[b][c]]
        pos = F.add[F.add[t(M[0][0], M[1][1], M[2][2])][t(M[0][1], M[1][2], M[2][0])]][t(M[0][2], M[1][0], M[2][1])]
        neg = F.add[F.add[t(M[0][2], M[1][1], M[2][0])][t(M[0][0], M[1][2], M[2][1])]][t(M[0][1], M[1][0], M[2][2])]
        return F.add[pos][F.neg[neg]]

    for name, coords in (("H25", coords_point), ("H25dual", coords_line)):
        tot, conic, degen = 0, 0, 0
        for (nm, V, a, b), (lage, arcset, arc_R) in store.items():
            if nm != name:
                continue
            for arc, R in arc_R:
                if R < 0:
                    continue
                tot += 1
                O = list(arc) + [V, R]
                cs = [coords(p) for p in O]
                if any(c is None for c in cs):
                    continue
                ns = nullspace([mono(c) for c in cs[:5]], F)
                if len(ns) != 1:
                    continue
                f = ns[0]
                if any(sum_f(F, f, mono(c)) for c in cs):
                    continue
                A, B, C, D, E, Fz = f
                M = [[A, F.mul[half][B], F.mul[half][D]], [F.mul[half][B], C, F.mul[half][E]],
                     [F.mul[half][D], F.mul[half][E], Fz]]
                if det3(M) == 0:
                    degen += 1
                    continue
                conic += 1
        out("%s: Ovale aus der Aufzaehlung (alle Lagenvertreter, je Bogen) %d, davon nicht ausgeartete Kegelschnitte"
            " von PG(2,25)%s: %d (ausgeartet %d)" % (name, tot, " in Geradenkoordinaten" if name == "H25dual" else "",
                                                     conic, degen))


def sum_f(F, f, mv):
    s = 0
    for x, y in zip(f, mv):
        s = F.add[s][F.mul[x][y]]
    return s


def hall_oval_control(planes, store):
    """Kegelschnitte von AG(2,25), deren Fernpunkte nicht in der Ableitungsmenge liegen,
    auf Ovaleigenschaft in H25 pruefen; jedes gefundene Oval O liefert fuer jedes V in O
    und R in O \\ {V} einen Bogen O \\ {R} der Lage (V, Tangente in V, VR).  Dieser muss
    nach Abbildung auf den Lagenvertreter in der Aufzaehlung vorkommen."""
    F = P.f25()
    pl, comps, dual = planes["H25"]
    E, _ = group_for(pl, comps, False)
    rnd = random.Random(2512)
    ovals = []
    tested = 0
    while len(ovals) < 3 and tested < 20000:
        a, b, c, d, e, f = [rnd.randrange(25) for _ in range(6)]
        tested += 1
        pts = []
        for x in range(25):
            for y in range(25):
                val = 0
                for coef, term in ((a, F.mul[x][x]), (b, F.mul[x][y]), (c, F.mul[y][y]), (d, x), (e, y), (f, 1)):
                    val = F.add[val][F.mul[coef][term]]
                if val == 0:
                    pts.append(x + 25 * y)
        slopes = [m for m in range(25) if F.add[F.add[a][F.mul[b][m]]][F.mul[c][F.mul[m][m]]] == 0]
        if c == 0 or any(m < 5 for m in slopes) or len(pts) + len(slopes) != 26:
            continue
        inf = [625 + comps.index(frozenset(x + 25 * F.mul[m][x] for x in range(25))) for m in slopes]
        S = pts + inf
        lines_used = set()
        ok = True
        for i in range(len(S)):
            for j in range(i + 1, len(S)):
                L = pl.geo.join(S[i], S[j])
                if L in lines_used:
                    ok = False
                    break
                lines_used.add(L)
            if not ok:
                break
        if ok:
            ovals.append(sorted(S))
    out("Kegelschnitte geprueft %d, davon Ovale in H25: %d (Fernpunkte %s)" % (
        tested, len(ovals), [[p for p in o if p >= 625] for o in ovals]))
    check(len(ovals) == 3, "keine Ovale gefunden")
    reps = {}
    for (name, V, a, b), (lage, arcset, _) in store.items():
        if name == "H25":
            reps.setdefault(V, []).append((a, b, arcset))
    porb = O.union_find_orbits(list(range(pl.n)), E, O.act_point)
    cache = {}

    def pair_transversals(Vrep):
        if Vrep not in cache:
            SV, _ = O.schreier_gens(Vrep, E, O.act_point)
            T2s = [(a, b, arcset, O.orbit_transversal((a, b), SV,
                                                     lambda e, pr: tuple(sorted((e.ln[pr[0]], e.ln[pr[1]])))))
                   for (a, b, arcset) in reps[Vrep]]
            cache[Vrep] = (O.orbit_transversal(Vrep, E, O.act_point), T2s)
        return cache[Vrep]
    hit, total = 0, 0
    for oval in ovals:
        for V in oval:
            Vrep = next(min(o) for o in porb if V in o)
            T, T2s = pair_transversals(Vrep)
            h = T[V].inv()                              # h(V) = Vrep
            tang = [L for L in pl.thr[V] if len(pl.sets[L] & set(oval)) == 1]
            check(len(tang) == 1, "Tangente")
            for R in oval:
                if R == V:
                    continue
                arc = [p for p in oval if p not in (V, R)]
                ab = (h.ln[tang[0]], h.ln[pl.geo.join(V, R)])
                ab = tuple(sorted(ab))
                img = tuple(sorted(h.pt[p] for p in arc))
                found = False
                for (a, b, arcset, T2) in T2s:
                    if ab in T2:
                        h2 = T2[ab].inv()
                        img2 = tuple(sorted(h2.pt[p] for p in img))
                        found = img2 in arcset
                        break
                total += 1
                hit += found
    out("Boegen O \\ {R} aus den Ovalen (alle V, R): %d, davon in der Aufzaehlung der zugehoerigen Lage gefunden: %d" % (total, hit))
    check(hit == total, "Oval-Bogen fehlt in der Aufzaehlung")


if __name__ == "__main__":
    main()
