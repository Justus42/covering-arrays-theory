#!/usr/bin/env python3
"""Gegenlese-Referenzprogramm zu docs/fernziel/STAERKE5_DREIECK_FABLE.md (Abschnitte 2-4, 6.1, 6.2).

Unabhaengig von check.py, fastebene.py, momente.py geschrieben (nicht gelesen).
Nur Standardbibliothek, deterministisch.  Aufruf: python3 ref.py > output.txt
Eine fehlgeschlagene Pruefung wird als FAIL gemeldet und nicht umgangen.
"""
import sys
from itertools import product, combinations

FAILS = []


def report(ok, text):
    print(("PASS  " if ok else "FAIL  ") + text)
    if not ok:
        FAILS.append(text)
    sys.stdout.flush()


def binom(n, k):
    if k < 0 or n < k:
        return 0
    r = 1
    for i in range(k):
        r = r * (n - i) // (i + 1)
    return r


# ---------------------------------------------------------------- Fastebene
class Net:
    """OA(q^3;3,q,q): Zeilen = Kreise, Punkt = Spalte*q + Symbol."""

    def __init__(self, rows, q):
        self.q = q
        self.rows = rows
        self.n = n = len(rows)
        self.ncol = ncol = len(rows[0])
        assert n == q ** 3 and ncol == q
        self.pts = [[col * q + r[col] for col in range(ncol)] for r in rows]
        self.npts = ncol * q
        self.Z = [[] for _ in range(self.npts)]
        for i in range(n):
            for p in self.pts[i]:
                self.Z[p].append(i)
        inter = [[0] * n for _ in range(n)]
        for p in range(self.npts):
            zs = self.Z[p]
            for c in zs:
                row = inter[c]
                for d in zs:
                    row[d] += 1
        self.inter = inter
        self.lines = None

    def check_strength3(self):
        q = self.q
        for cols in combinations(range(self.ncol), 3):
            seen = set()
            for r in self.rows:
                seen.add((r[cols[0]], r[cols[1]], r[cols[2]]))
            if len(seen) != q ** 3:
                return False
        return True

    def common_point(self, c, d):
        for col in range(self.ncol):
            if self.rows[c][col] == self.rows[d][col]:
                return col * self.q + self.rows[c][col]
        return None

    def find_lines_at(self, P):
        """alle q-Mengen paarweise an P unverbundener Kreise durch P (Cliquensuche)."""
        q = self.q
        zs = self.Z[P]
        inter = self.inter
        adj = {c: set(d for d in zs if d != c and inter[c][d] == 1) for c in zs}
        res = []

        def ext(clique, cand):
            if len(clique) == q:
                res.append(tuple(clique))
                return
            if len(clique) + len(cand) < q:
                return
            for idx, v in enumerate(cand):
                av = adj[v]
                ext(clique + [v], [w for w in cand[idx + 1:] if w in av])

        ext([], list(zs))
        return res

    def find_classes_at(self, P, lines):
        """alle Zerlegungen von Z_P in q Linien (exakte Ueberdeckung)."""
        by_circle = {}
        for li, L in enumerate(lines):
            for c in L:
                by_circle.setdefault(c, []).append(li)
        res = []

        def cover(remaining, chosen):
            if not remaining:
                res.append(tuple(chosen))
                return
            c = min(remaining)
            for li in by_circle.get(c, []):
                L = lines[li]
                if all(x in remaining for x in L):
                    cover(remaining - set(L), chosen + [li])

        cover(frozenset(self.Z[P]), [])
        return res

    def find_all(self):
        self.lines = []      # lines[P] = Liste aller Linien an P
        self.classes = []    # classes[P] = Liste von Klassen; Klasse = Liste von Linien (Tupel)
        self.lineid = []     # lineid[P][i] = dict Kreis -> Liniennummer in Klasse i
        for P in range(self.npts):
            L = self.find_lines_at(P)
            cl = self.find_classes_at(P, L)
            self.lines.append(L)
            self.classes.append([[L[li] for li in k] for k in cl])
            self.lineid.append([{c: j for j, ln in enumerate(k) for c in ln}
                                for k in self.classes[P]])

    def line_of(self, P, i, c):
        return self.classes[P][i][self.lineid[P][i][c]]

    # ---- direkte Pruefungen einer Klassenwahl sigma (Liste: Punkt -> Klassenindex)
    def sy_holds(self, sigma, only_fl=False):
        inter = self.inter
        for c in range(self.n):
            pc = self.pts[c]
            for P in pc:
                LP = self.line_of(P, sigma[P], c)
                for P2 in pc:
                    if P2 == P:
                        continue
                    LQ = self.line_of(P2, sigma[P2], c)
                    for c1 in LP:
                        if c1 == c:
                            continue
                        for c2 in LQ:
                            if c2 == c:
                                continue
                            m = inter[c1][c2]
                            if m >= 2:
                                return False
                            if m == 1 and not only_fl:
                                Q = self.common_point(c1, c2)
                                lid = self.lineid[Q][sigma[Q]]
                                if lid[c1] != lid[c2]:
                                    return False
        return True

    def tb_holds(self, sigma):
        q = self.q
        for K in range(self.n):
            onK = set(self.pts[K])
            for W in range(self.npts):
                if W in onK:
                    continue
                wcol = W // q
                lidW = self.lineid[W][sigma[W]]
                seen = None
                cnt = 0
                for U in self.pts[K]:
                    if U // q == wcol:
                        continue
                    cands = [d for d in self.line_of(U, sigma[U], K) if W in self.pts[d]]
                    assert len(cands) == 1 and cands[0] != K
                    cnt += 1
                    l = lidW[cands[0]]
                    if seen is None:
                        seen = l
                    elif seen != l:
                        return False
                assert cnt == q - 1
        return True

    # ---- alle Klassenwahlen zugleich (Bitmasken ueber dem gemischten Stellenwertsystem)
    def all_choice_masks(self):
        ncl = [len(k) for k in self.classes]
        if min(ncl) == 0:
            return None
        total = 1
        stride = []
        for P in range(self.npts):
            stride.append(total)
            total *= ncl[P]
        full = (1 << total) - 1
        M = []
        for P in range(self.npts):
            period = stride[P] * ncl[P]
            comb = full // ((1 << period) - 1)
            M.append([(((1 << stride[P]) - 1) << (i * stride[P])) * comb for i in range(ncl[P])])
        inter = self.inter
        # (SY)
        badpairs = set()
        badtriples = set()
        for c in range(self.n):
            pc = self.pts[c]
            for P in pc:
                for P2 in pc:
                    if P2 == P:
                        continue
                    for i in range(ncl[P]):
                        LP = self.line_of(P, i, c)
                        for j in range(ncl[P2]):
                            LQ = self.line_of(P2, j, c)
                            for c1 in LP:
                                if c1 == c:
                                    continue
                                for c2 in LQ:
                                    if c2 == c:
                                        continue
                                    m = inter[c1][c2]
                                    if m >= 2:
                                        badpairs.add((P, i, P2, j))
                                    elif m == 1:
                                        Q = self.common_point(c1, c2)
                                        for k in range(ncl[Q]):
                                            lid = self.lineid[Q][k]
                                            if lid[c1] != lid[c2]:
                                                badtriples.add((P, i, P2, j, Q, k))
        viol_sy = 0
        viol_fl = 0
        for (P, i, P2, j) in badpairs:
            viol_fl |= M[P][i] & M[P2][j]
        viol_sy = viol_fl
        for (P, i, P2, j, Q, k) in badtriples:
            viol_sy |= M[P][i] & M[P2][j] & M[Q][k]
        # (TB)
        q = self.q
        badtb = set()
        for K in range(self.n):
            onK = set(self.pts[K])
            for W in range(self.npts):
                if W in onK:
                    continue
                Us = [U for U in self.pts[K] if U // q != W // q]
                for combo in product(*[range(ncl[U]) for U in Us]):
                    cs = []
                    for U, i in zip(Us, combo):
                        cands = [d for d in self.line_of(U, i, K) if W in self.pts[d]]
                        assert len(cands) == 1
                        cs.append(cands[0])
                    for k in range(ncl[W]):
                        lid = self.lineid[W][k]
                        if len(set(lid[d] for d in cs)) != 1:
                            badtb.add(tuple(zip(Us, combo)) + ((W, k),))
        viol_tb = 0
        for key in badtb:
            m = full
            for (P, i) in key:
                m &= M[P][i]
            viol_tb |= m
        return dict(total=total, stride=stride, ncl=ncl,
                    ok_sy=full & ~viol_sy, ok_fl=full & ~viol_fl, ok_tb=full & ~viol_tb)

    def decode(self, idx, masks):
        return [(idx // masks['stride'][P]) % masks['ncl'][P] for P in range(self.npts)]


def popcount(x):
    return bin(x).count("1")


# ------------------------------------------------ Ergaenzungen durch Faerbung
def count_completions(net, node_cap=None):
    """Zahl der Zerlegungen der Kreise in hoechstens q Klassen, in denen je zwei Kreise
    hoechstens einen Punkt gemeinsam haben (= Ergaenzungen bis auf Umbenennung).
    Unabhaengig von Linien und Klassen: reine Faerbungssuche."""
    n, q = net.n, net.q
    inter = net.inter
    nbrs = [[d for d in range(n) if d != c and inter[c][d] >= 2] for c in range(n)]
    colour = [-1] * n
    avail = [(1 << q) - 1] * n
    pc = [bin(i).count("1") for i in range(1 << q)]
    state = {'count': 0, 'nodes': 0, 'abort': False}

    def rec(done, used):
        if state['abort']:
            return
        if done == n:
            state['count'] += 1
            return
        state['nodes'] += 1
        if node_cap is not None and state['nodes'] > node_cap:
            state['abort'] = True
            return
        lim = (1 << min(used + 1, q)) - 1
        best = -1
        bm = 99
        for v in range(n):
            if colour[v] < 0:
                k = pc[avail[v] & lim]
                if k < bm:
                    bm = k
                    best = v
                    if k <= 1:
                        break
        if bm == 0:
            return
        a = avail[best] & lim
        for col in range(q):
            if a >> col & 1:
                colour[best] = col
                bit = 1 << col
                changed = []
                for w in nbrs[best]:
                    if colour[w] < 0 and avail[w] & bit:
                        avail[w] ^= bit
                        changed.append(w)
                rec(done + 1, max(used, col + 1))
                for w in changed:
                    avail[w] |= bit
                colour[best] = -1

    sys.setrecursionlimit(10000)
    rec(0, 0)
    return state['count'], state['nodes'], state['abort']


# ---------------------------------------------------------------- Modelle
def miquel_rows(q):
    coef = list(product(range(q), repeat=3))
    rows = [tuple((a * x * x + b * x + c) % q for x in range(q)) for (a, b, c) in coef]
    return rows, coef


def reduced_latin_cubes(q):
    """alle L:[q]^3->[q], lateinisch in jeder Richtung, L(x,0,0)=x, L(0,y,0)=y, L(0,0,z)=z."""
    cells = list(product(range(q), repeat=3))
    L = {}
    res = []

    def ok(x, y, z, s):
        for t in range(q):
            if L.get((t, y, z)) == s or L.get((x, t, z)) == s or L.get((x, y, t)) == s:
                return False
        return True

    def rec(i):
        if i == len(cells):
            res.append(dict(L))
            return
        x, y, z = cells[i]
        if (y, z) == (0, 0):
            cand = [x]
        elif (x, z) == (0, 0):
            cand = [y]
        elif (x, y) == (0, 0):
            cand = [z]
        else:
            cand = range(q)
        for s in cand:
            if ok(x, y, z, s):
                L[(x, y, z)] = s
                rec(i + 1)
                del L[(x, y, z)]

    rec(0)
    return [[(x, y, z, Lc[(x, y, z)]) for (x, y, z) in cells] for Lc in res]


# ================================================================= Teil A
def part_miquel(q):
    print("\n== A. miquelsche Fastebene q=%d (Kreise a x^2+b x+c, q Spalten, omega=a) ==" % q)
    rows, coef = miquel_rows(q)
    net = Net(rows, q)
    report(net.check_strength3(), "q=%d: OA(q^3;3,q,q) vom Index 1" % q)
    net.find_all()
    nl = sorted(set(len(L) for L in net.lines))
    nc = sorted(set(len(k) for k in net.classes))
    report(nl == [2 * q], "q=%d: an jedem Punkt genau 2q Linien (gefunden: %s)" % (q, nl))
    report(nc == [2], "q=%d: an jedem Punkt genau zwei Klassen, durch Suche (gefunden: %s)" % (q, nc))
    # Benennung der gefundenen Klassen: omega-Klasse = Linien mit konstantem a
    om = []
    ok_name = True
    for P in range(net.npts):
        x0 = P // q
        kinds = []
        for k in net.classes[P]:
            const_a = all(len(set(coef[c][0] for c in ln)) == 1 for ln in k)
            const_d = all(len(set((2 * coef[c][0] * x0 + coef[c][1]) % q for c in ln)) == 1 for ln in k)
            kinds.append((const_a, const_d))
        if sorted(kinds) != [(False, True), (True, False)]:
            ok_name = False
            om.append(0)
        else:
            om.append(kinds.index((True, False)))
    report(ok_name, "q=%d: die zwei gefundenen Klassen sind omega-Klasse (a konstant) und Bueschelklasse (Ableitung in P konstant)" % q)
    # Profile
    inter = net.inter
    exp_flat = (0, q - 2, 1)
    exp_other = ((q - 3) // 2, 1, (q - 1) // 2)
    bad = 0
    cases = 0
    prof_count = {}
    nonflat = set()
    seenpair = set()
    perc_ok = True
    for c in range(net.n):
        pc = net.pts[c]
        for P in pc:
            for P2 in pc:
                if P2 == P:
                    continue
                cases += 1
                flat_here = 0
                for i in range(2):
                    LP = net.line_of(P, i, c)
                    for j in range(2):
                        LQ = net.line_of(P2, j, c)
                        seenpair.add((P, i, P2, j))
                        thisflat = True
                        for c1 in LP:
                            if c1 == c:
                                continue
                            cnt = [0, 0, 0]
                            for c2 in LQ:
                                if c2 != c:
                                    cnt[inter[c1][c2]] += 1
                            prof = (cnt[2], cnt[1], cnt[0])
                            kind = ("om" if i == om[P] else "B", "om" if j == om[P2] else "B")
                            prof_count[(kind, prof)] = prof_count.get((kind, prof), 0) + 1
                            exp = exp_flat if kind == ("om", "om") else exp_other
                            if prof != exp:
                                bad += 1
                            if cnt[2] > 0:
                                thisflat = False
                        if thisflat:
                            flat_here += 1
                        else:
                            nonflat.add((P, i, P2, j))
                if flat_here != 1:
                    perc_ok = False
    print("      Profile (Sorte an P, Sorte an P') -> (n2,n1,n0): Anzahl c1-Faelle")
    for key in sorted(prof_count):
        print("        %s %s : %d" % (key[0], key[1], prof_count[key]))
    report(bad == 0, "q=%d: Lemma PR, Profile an allen %d geordneten (c,P,P') (= %d ungeordnete), alle 4 Linienpaare, jedes c1; Abweichungen: %d"
           % (q, cases, cases // 2, bad))
    report(perc_ok, "q=%d: je (c,P,P') genau ein flaches Linienpaar" % q)
    # flache Klassenpaare je Punktpaar
    okpair = True
    npairs = 0
    for P in range(net.npts):
        for P2 in range(P + 1, net.npts):
            if P // q == P2 // q:
                continue
            npairs += 1
            fl = [(i, j) for i in range(2) for j in range(2)
                  if (P, i, P2, j) in seenpair and (P, i, P2, j) not in nonflat]
            if fl != [(om[P], om[P2])]:
                okpair = False
    report(okpair, "q=%d: je nicht parallelem Punktpaar (%d Paare) genau ein flaches Klassenpaar, und zwar (omega,omega)" % (q, npairs))
    # Klassenwahlen mit (FL) durch Rueckverfolgung ueber die Paartabelle, dann (SY), (TB) direkt
    sols = []
    sigma = [None] * net.npts

    def bt(P):
        if P == net.npts:
            sols.append(list(sigma))
            return
        for i in range(2):
            good = True
            for P0 in range(P):
                if P0 // q != P // q and ((P0, sigma[P0], P, i) in nonflat or (P, i, P0, sigma[P0]) in nonflat):
                    good = False
                    break
            if good:
                sigma[P] = i
                bt(P + 1)
                sigma[P] = None

    bt(0)
    report(len(sols) == 1, "q=%d: Klassenwahlen mit (FL): %d (erwartet 1)" % (q, len(sols)))
    sy = [s for s in sols if net.sy_holds(s)]
    report(len(sy) == 1 and len(sy) == len(sols),
           "q=%d: Klassenwahlen mit (SY): %d (erwartet genau 1; jede (FL)-Wahl erfuellt (SY), Folgerung SY')" % (q, len(sy)))
    report(all(s == om for s in sy), "q=%d: die (SY)-Wahl ist die omega-Wahl" % q)
    report(all(net.tb_holds(s) for s in sy), "q=%d: die (SY)-Wahl erfuellt (TB)" % q)
    # Stichprobe anderer Wahlen: (SY) und (TB) beide falsch
    agree = True
    nsamp = 0
    seed = 12345
    for _ in range(40 if q == 5 else 6):
        s = []
        for P in range(net.npts):
            seed = (seed * 1103515245 + 12345) % (1 << 31)
            s.append((seed >> 16) & 1)
        if s == om:
            continue
        nsamp += 1
        a, b = net.sy_holds(s), net.tb_holds(s)
        if a != b or a:
            agree = False
    report(agree, "q=%d: %d weitere (pseudozufaellige, feste) Klassenwahlen: (SY) und (TB) beide verletzt" % (q, nsamp))
    # Vollpunkt: je (K, W nicht auf K) Tangenten je Linie an W
    okv = True
    dist = {}
    for K in range(net.n):
        onK = set(net.pts[K])
        for W in range(net.npts):
            if W in onK:
                continue
            tang = set(d for d in net.Z[W] if inter[d][K] == 1)
            if len(tang) != 2 * (q - 1):
                okv = False
            full = []
            for i in range(2):
                for ln in net.classes[W][i]:
                    t = sum(1 for d in ln if d in tang)
                    dist[t] = dist.get(t, 0) + 1
                    if t == q - 1:
                        full.append((i, ln))
            if len(full) != 1 or full[0][0] != om[W]:
                okv = False
            else:
                ln = full[0][1]
                for d in ln:
                    if d in tang:
                        U = net.common_point(d, K)
                        if net.lineid[U][om[U]][d] != net.lineid[U][om[U]][K]:
                            okv = False
    report(okv, "q=%d: je (K,W) hat genau eine Linie an W q-1 Tangenten von K, sie ist omega-Linie, die Tangenten sind die omega-Tangenten; Verteilung Tangenten je Linie: %s"
           % (q, sorted(dist.items())))
    return net, coef, om


# ================================================================= Teil B
def part_small():
    print("\n== B. [3]^3: Ergaenzungen, (SY), (TB) an allen Klassenwahlen ==")
    rows = list(product(range(3), repeat=3))
    net = Net(rows, 3)
    report(net.check_strength3(), "[3]^3 ist OA(27;3,3,3)")
    net.find_all()
    ncl = [len(k) for k in net.classes]
    print("      Klassen je Punkt: %s" % ncl)
    comp, nodes, ab = count_completions(net)
    report(comp == 4 and not ab, "[3]^3: Zahl der Ergaenzungen (Faerbungssuche, bis auf Umbenennung): %d (erwartet 4)" % comp)
    masks = net.all_choice_masks()
    total = masks['total']
    report(total == 512, "[3]^3: Zahl der Klassenwahlen: %d (erwartet 512)" % total)
    report(popcount(masks['ok_fl']) == total, "[3]^3: (FL) ist leer, alle %d Wahlen erfuellen (FL)" % popcount(masks['ok_fl']))
    nsy = popcount(masks['ok_sy'])
    report(nsy == comp, "[3]^3: Klassenwahlen mit (SY): %d = Zahl der Ergaenzungen %d" % (nsy, comp))
    report(masks['ok_sy'] == masks['ok_tb'], "[3]^3: (SY) <=> (TB) an allen %d Wahlen (Bitmasken); (TB)-Wahlen: %d" % (total, popcount(masks['ok_tb'])))
    # direkte Gegenprobe aller 512
    ok = True
    dsy = dtb = 0
    for idx in range(total):
        s = net.decode(idx, masks)
        a, b = net.sy_holds(s), net.tb_holds(s)
        dsy += a
        dtb += b
        if a != b or a != bool(masks['ok_sy'] >> idx & 1) or b != bool(masks['ok_tb'] >> idx & 1):
            ok = False
    report(ok, "[3]^3: direkte Pruefung aller %d Wahlen: (SY)=%d, (TB)=%d, punktweise gleich und gleich den Bitmasken" % (total, dsy, dtb))

    print("\n== B. reduzierte lateinische Wuerfel der Ordnung 4 als OA(64;3,4,4) ==")
    cubes = reduced_latin_cubes(4)
    report(len(cubes) == 64, "Zahl der reduzierten lateinischen Wuerfel der Ordnung 4: %d (erwartet 64)" % len(cubes))
    allok = True
    eq_ok = True
    tab = {}
    full_cubes = []
    for ci, rows in enumerate(cubes):
        net = Net(rows, 4)
        if not net.check_strength3():
            allok = False
        net.find_all()
        ncl = [len(k) for k in net.classes]
        nocl = sum(1 for x in ncl if x == 0)
        comp, nodes, ab = count_completions(net)
        masks = net.all_choice_masks()
        if masks is None:
            nsy = ntb = 0
            total = 0
        else:
            nsy = popcount(masks['ok_sy'])
            ntb = popcount(masks['ok_tb'])
            total = masks['total']
            if masks['ok_sy'] != masks['ok_tb']:
                eq_ok = False
            full_cubes.append((ci, net, masks))
        key = (comp, nsy, nocl, tuple(sorted(set(ncl))), total)
        tab[key] = tab.get(key, 0) + 1
        if comp != nsy or ab:
            allok = False
    print("      (Ergaenzungen, (SY)-Wahlen, Punkte ohne Klasse, vorkommende Klassenzahlen, Zahl der Wahlen) : Zahl der Wuerfel")
    for key in sorted(tab):
        print("        %s : %d" % (key, tab[key]))
    report(allok, "q=4: fuer alle 64 Wuerfel ist Zahl der Ergaenzungen (Faerbung) = Zahl der Klassenwahlen mit (SY)")
    report(sorted((k[0], v) for k, v in tab.items()) == sorted([(0, 63), (2, 1)]) or
           (sum(v for k, v in tab.items() if k[0] == 2) == 1 and sum(v for k, v in tab.items() if k[0] == 0) == 63),
           "q=4: genau ein Wuerfel mit 2 Ergaenzungen, 63 mit 0")
    minno = min([k[2] for k in tab if k[0] == 0] or [0])
    report(minno >= 8, "q=4: jeder nicht ergaenzbare Wuerfel hat mindestens 8 Punkte ohne Klasse (Minimum: %d)" % minno)
    report(len(full_cubes) == 1, "q=4: Wuerfel mit Klassen an allen Punkten: %d (erwartet 1)" % len(full_cubes))
    for ci, net, masks in full_cubes:
        total = masks['total']
        report(masks['ok_sy'] == masks['ok_tb'],
               "q=4, Wuerfel Nr. %d: (SY) <=> (TB) an allen %d Klassenwahlen (Bitmasken); (SY)=%d, (TB)=%d, (FL)=%d"
               % (ci, total, popcount(masks['ok_sy']), popcount(masks['ok_tb']), popcount(masks['ok_fl'])))
        # direkte Gegenprobe: alle (SY)- oder (TB)-Wahlen und jede 131. Wahl
        idxs = set(range(0, total, 131))
        both = masks['ok_sy'] | masks['ok_tb']
        idxs |= set(i for i in range(total) if both >> i & 1)
        ok = True
        for idx in sorted(idxs):
            s = net.decode(idx, masks)
            a, b = net.sy_holds(s), net.tb_holds(s)
            if a != bool(masks['ok_sy'] >> idx & 1) or b != bool(masks['ok_tb'] >> idx & 1):
                ok = False
        report(ok, "q=4, Wuerfel Nr. %d: direkte Pruefung von %d Wahlen (alle Treffer und jede 131.) stimmt mit den Bitmasken" % (ci, len(idxs)))
    report(eq_ok, "q=4: (SY)-Menge = (TB)-Menge fuer jeden Wuerfel mit Klassen an allen Punkten")


# ================================================================= Teil C
def part_lemma_m(q, Fs):
    print("\n== C. Lemma M im Modell, q=%d, W=(0,0), %d Aussenwoerter F=g x^3+al x^2+be x ==" % (q, len(Fs)))
    coef = list(product(range(q), repeat=3))
    rows = [tuple((a * x * x + b * x + c) % q for x in range(q)) + (a,) for (a, b, c) in coef]
    n = len(rows)

    def common(r, s):
        return sum(1 for u, v in zip(r, s) if u == v)

    ZW = [i for i in range(n) if rows[i][0] == 0]
    EE = [i for i in range(n) if rows[i][0] != 0]
    assert len(ZW) == q * q and len(EE) == q ** 3 - q * q
    # Schnittzahlen (in der Ebene, q+1 Spalten) zwischen Kreisen durch W und allen Kreisen
    cm = {C: [common(rows[C], rows[E]) for E in range(n)] for C in ZW}
    allok = dict(par=True, st=True, stk=True, st2=True, final=True, st3=True, kmax=True, tang=True, lam=True)
    lamvals = set()
    for (g, al, be) in Fs:
        F = [(g * x ** 3 + al * x * x + be * x) % q for x in range(q)]
        aC = {C: sum(1 for x in range(1, q) if rows[C][x] == F[x]) for C in ZW}
        if max(aC.values()) > 2:
            allok['tang'] = False
        T = [C for C in ZW if aC[C] == 1]
        if len(T) != 2 * (q - 1):
            allok['tang'] = False
        lam_b = sum(1 for C, D in combinations(T, 2) if cm[C][D] == 1)
        lam_a = sum(1 for C, D in combinations(T, 2) if rows[C][q] == rows[D][q])
        lamvals.add((lam_b, lam_a))
        if lam_b != binom(q - 1, 2) + (q - 1) // 2 or lam_a != q - 1:
            allok['lam'] = False
        # Bueschelgruppen in W (fuer T_b) und m(Q) (fuer S_3)
        groups = []
        for C in T:
            for gset in groups:
                if cm[C][gset[0]] == 1:
                    gset.append(C)
                    break
            else:
                groups.append([C])
        if sum(binom(len(gs), 2) for gs in groups) != lam_b:
            allok['lam'] = False
        T_b = sum(binom(len(gs), 3) for gs in groups)
        S3 = 0
        for col in range(1, q + 1):
            for sym in range(q):
                m = sum(1 for C in T if rows[C][col] == sym)
                S3 += binom(m, 3)
        st = stk = st2 = sq = st3 = 0
        for E in EE:
            k = sum(1 for x in range(1, q) if rows[E][x] == F[x])
            if k > 3:
                allok['kmax'] = False
            t = sum(1 for C in T if cm[C][E] == 1)
            if (t - k) % 2:
                allok['par'] = False
            st += t
            stk += t * k
            st2 += binom(t, 2)
            st3 += binom(t, 3)
            sq += (t - k) ** 2
        if st != 2 * q * (q - 1) ** 2:
            allok['st'] = False
        if stk != 2 * (q - 1) ** 3:
            allok['stk'] = False
        if st2 != (q - 1) * (binom(2 * q - 2, 2) - lam_b):
            allok['st2'] = False
        if sq != 4 * (q - 1) ** 3 - 2 * (q - 1) * lam_b:
            allok['final'] = False
        if st3 != binom(2 * q - 2, 3) - S3 - (2 * q - 4) * lam_b + 2 * T_b:
            allok['st3'] = False
    report(allok['tang'], "q=%d: jeder Kreis durch W trifft F_J hoechstens zweimal; |T| = 2(q-1) = %d" % (q, 2 * (q - 1)))
    report(allok['kmax'], "q=%d: k(E) <= 3" % q)
    report(allok['par'], "q=%d: t = k (mod 2) fuer alle E" % q)
    report(allok['st'], "q=%d: sum t = 2q(q-1)^2 = %d" % (q, 2 * q * (q - 1) ** 2))
    report(allok['stk'], "q=%d: sum t k = 2(q-1)^3 = %d" % (q, 2 * (q - 1) ** 3))
    report(allok['st2'], "q=%d: sum C(t,2) = (q-1)(C(2q-2,2) - Lambda_b)" % q)
    report(allok['final'], "q=%d: sum (t-k)^2 = 4(q-1)^3 - 2(q-1) Lambda_b" % q)
    report(allok['st3'], "q=%d: sum C(t,3) = C(2q-2,3) - S_3 - (2q-4) Lambda_b + 2 T_b (Zusatz)" % q)
    report(allok['lam'], "q=%d: (Lambda_b, Lambda_a) = (C(q-1,2)+(q-1)/2, q-1) = (%d, %d); gefunden: %s"
           % (q, binom(q - 1, 2) + (q - 1) // 2, q - 1, sorted(lamvals)))


# ================================================================= Teil D
def part_z(net, coef, q):
    print("\n== D. z_p(A,B) in der miquelschen Fastebene q=%d (Abschnitt 6.2) ==" % q)
    inter = net.inter
    par_ok = True
    sum_ok = True
    cnt_touch_ok = True
    nA = 0
    dist = {}
    for gcol in range(q):
        for sp in range(q):
            p = gcol * q + sp
            Zp = net.Z[p]
            for sp2 in range(q):
                if sp2 == sp:
                    continue
                p2 = gcol * q + sp2
                Zp2 = net.Z[p2]
                for A in Zp2:
                    S = [C for C in Zp if inter[C][A] == 1]
                    if len(S) != 2 * (q - 1):
                        cnt_touch_ok = False
                    tot = 0
                    nA += 1
                    for B in Zp2:
                        if B == A:
                            continue
                        z = 0
                        for C in S:
                            if inter[C][B] == 1:
                                z += 1
                        m = inter[A][B] - 1      # gemeinsame Punkte ausserhalb von g (p' liegt auf g)
                        if (z - m) % 2:
                            par_ok = False
                        tot += z
                        if m == 1:
                            kind = "verbunden"
                        elif coef[A][0] == coef[B][0]:
                            kind = "omega-gleich"
                        else:
                            kind = "beruehrend"
                        dist[(kind, z)] = dist.get((kind, z), 0) + 1
                    if tot != 2 * (q - 1) * (2 * q - 3):
                        sum_ok = False
    report(cnt_touch_ok, "q=%d: jeder Kreis A durch p' hat genau 2(q-1) Kreise durch p mit genau einem gemeinsamen Punkt" % q)
    report(par_ok, "q=%d: z_p(A,B) = |A n B ohne g| (mod 2) fuer alle (p,p',A,B), %d Paare (p,p',A)" % (q, nA))
    report(sum_ok, "q=%d: sum_{B != A} z_p(A,B) = 2(q-1)(2q-3) = %d fuer alle (p,p',A)" % (q, 2 * (q - 1) * (2 * q - 3)))
    print("      Verteilung (Sorte von B, z) : Anzahl")
    for key in sorted(dist):
        print("        %s : %d" % (key, dist[key]))
    exp_ok = all((k == "omega-gleich" and z == q - 1) or (k == "beruehrend" and z == 2) or
                 (k == "verbunden" and z in (1, 3)) for (k, z) in dist)
    report(exp_ok, "q=%d: z = q-1 fuer omega-gleiche B, z = 2 fuer beruehrende B, z in {1,3} fuer verbundene B (Zusatz)" % q)


def part_z_sample(q):
    """Zusatz nach dem ersten Lauf (die FAIL-Zeile fuer q=5 in Teil D bleibt unveraendert stehen):
    Stichprobe g = Spalte 0, p' = (0,0), alle p != p' auf g, alle A, B."""
    print("\n== D'. z_p(A,B), Stichprobe q=%d (ein Erzeuger, p'=(0,0), alle p, A, B) ==" % q)
    rows, coef = miquel_rows(q)
    net = Net(rows, q)
    inter = net.inter
    Zp2 = net.Z[0]
    par_ok = sum_ok = True
    dist = {}
    for sp in range(1, q):
        Zp = net.Z[sp]
        for A in Zp2:
            S = [C for C in Zp if inter[C][A] == 1]
            tot = 0
            for B in Zp2:
                if B == A:
                    continue
                z = sum(1 for C in S if inter[C][B] == 1)
                m = inter[A][B] - 1
                if (z - m) % 2:
                    par_ok = False
                tot += z
                kind = "verbunden" if m == 1 else ("omega-gleich" if coef[A][0] == coef[B][0] else "beruehrend")
                dist[(kind, z)] = dist.get((kind, z), 0) + 1
            if tot != 2 * (q - 1) * (2 * q - 3):
                sum_ok = False
    report(par_ok, "q=%d (Stichprobe): Paritaet von z_p(A,B)" % q)
    report(sum_ok, "q=%d (Stichprobe): sum_{B != A} z_p(A,B) = 2(q-1)(2q-3) = %d" % (q, 2 * (q - 1) * (2 * q - 3)))
    print("      Verteilung (Sorte von B, z) : Anzahl")
    for key in sorted(dist):
        print("        %s : %d" % (key, dist[key]))
    zt = sorted(z for (k, z) in dist if k == "beruehrend")
    exp = [2] if q % 4 == 3 else [0, 4]
    report(zt == exp, "q=%d (Stichprobe): z fuer beruehrende B: %s; Handrechnung des Gegenlesers: {2} fuer q = 3 mod 4, {0,4} fuer q = 1 mod 4"
           % (q, zt))
    report(all((k == "omega-gleich" and z == q - 1) or (k == "verbunden" and z in (1, 3)) or k == "beruehrend" for (k, z) in dist),
           "q=%d (Stichprobe): z = q-1 fuer omega-gleiche B, z in {1,3} fuer verbundene B" % q)


def main():
    print("Gegenlese STAERKE5_DREIECK: Referenzprogramm ref.py (nur Standardbibliothek, deterministisch)")
    nets = {}
    for q in (5, 7):
        nets[q] = part_miquel(q)
    print("\n== A'. Zahl der Ergaenzungen der miquelschen Fastebene q=5 durch Faerbungssuche (Zusatz) ==")
    comp, nodes, ab = count_completions(nets[5][0], node_cap=300000)
    if ab:
        print("NICHT ENTSCHIEDEN  q=5: Faerbungssuche nach %d Knoten abgebrochen (bis dahin %d Ergaenzungen gefunden)" % (nodes, comp))
    else:
        report(comp == 1, "q=5: Zahl der Ergaenzungen (Faerbungssuche): %d (erwartet 1), %d Suchknoten" % (comp, nodes))
    part_small()
    part_lemma_m(7, [(g, al, be) for g in range(1, 7) for al in range(7) for be in range(7)])
    part_lemma_m(11, [(1, 0, 0), (2, 3, 5), (3, 1, 4), (7, 10, 6), (10, 0, 9), (5, 5, 5), (6, 2, 0), (9, 8, 7)])
    for q in (5, 7):
        part_z(nets[q][0], nets[q][1], q)
    for q in (11, 13):
        part_z_sample(q)
    print("\n== Ergebnis ==")
    if FAILS:
        print("FEHLGESCHLAGEN: %d Pruefung(en)" % len(FAILS))
        for f in FAILS:
            print("  - " + f)
    else:
        print("ALLE PRUEFUNGEN BESTANDEN")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
