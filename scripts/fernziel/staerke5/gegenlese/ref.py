#!/usr/bin/env python3
"""Gegenlese STAERKE5: unabhaengiges Pruefprogramm (nur Standardbibliothek).

Geschrieben ohne Kenntnis von ../check.py.  Deterministisch, kein Zufall.
Teile:
  1  Zertifikat (3), geschlossene Formen, Arithmetik von Satz K', Schwelle K''
  2  miquelsche Laguerre-Ebenen: Lemma T, Paritaet, Momente, (1), (2)
  3  RS-Modell (kubische Polynome): Jet-Ergaenzung, zwei Zerlegungen (Suche),
     Verletzung von (i) fuer alle (E, A)
  4  q = 3: [3]^5, Ergaenzungen von [3]^3, Schubfach
  5  Lemma Lambda im RS-Modell (dazu theta aus Paragraph 6.3/6.4)
  6  (Zusatz) q = 3: Konstruktion aus Lemma NC unter Koinzidenz
"""
import sys
import time
from itertools import combinations, product
from math import comb
from operator import eq

T0 = time.time()
FAIL = []


def check(cond, label):
    if not cond:
        FAIL.append(label)
        print("    !! FEHLSCHLAG:", label)
    return cond


def agree(u, v):
    return sum(map(eq, u, v))


def g(t):
    return t - 2 * comb(t, 2) + 4 * comb(t, 3) - (t & 1)


def h(t):
    return comb(t, 2) - 2 * comb(t, 3)


A_CERT = (0, 0, 4, 4, 16)


def b(t):
    return 4 * h(t) + 3 * g(t)


# ---------------------------------------------------------------- Teil 1
def teil1():
    print("== Teil 1: Zertifikat, Arithmetik, Schwelle ==")
    check([g(t) for t in range(5)] == [0, 0, 0, 0, 8], "g(0..4) = 0,0,0,0,8")
    check([b(t) for t in range(5)] == [0, 0, 4, 4, 16], "b(0..4) = 0,0,4,4,16")
    ok_g = all(3 * (g(t) + (t & 1)) == t * (t - 2) * (2 * t - 5) for t in range(0, 501))
    ok_gpos = all(g(t) > 0 for t in range(4, 501))
    ok_b = all(3 * (b(t) + 3 * (t & 1)) == t * (2 * t * t - 9 * t + 16) for t in range(0, 501))
    check(ok_g, "geschlossene Form g")
    check(ok_gpos, "g(t) > 0 fuer t >= 4")
    check(ok_b, "geschlossene Form b")
    viol = []
    tight = []
    n = 0
    for k in range(5):
        for t in range(k % 2, 501, 2):
            n += 1
            s = A_CERT[k] + b(t) - (t - k) ** 2
            if s < 0:
                viol.append((k, t, s))
            if s == 0:
                tight.append((k, t))
    check(not viol, "Zertifikat (3) fuer k<=4, t<=500, gleiche Paritaet")
    print("  Zertifikat (3): %d Paare (k,t) geprueft, Verletzungen: %d" % (n, len(viol)))
    print("  Gleichheit in (3) bei (k,t):", tight)
    # ungleiche Paritaet: gilt (3) dort auch?  (nur Information)
    viol_odd = [(k, t) for k in range(5) for t in range(501)
                if (t - k) % 2 == 1 and A_CERT[k] + b(t) < (t - k) ** 2]
    print("  (Information) Verletzungen bei ungleicher Paritaet, t<=500:", len(viol_odd),
          "z. B.", viol_odd[:6])

    # Arithmetik des Schlusses, exakt in ganzen Zahlen, x als freie Zahl
    bad = 0
    for q in range(3, 400, 2):
        for x in (0, 1, 2, 5, 17, q, q * q):
            n4 = x
            n3 = comb(q, 3) - 4 * x
            n2 = comb(q, 2) + 6 * x
            n1 = q * q * (q - 1) // 2 - 4 * x
            nn = (0, n1, n2, n3, n4)
            m1 = sum(j * nn[j] for j in range(5))
            m2 = sum(comb(j, 2) * nn[j] for j in range(5))
            m3 = sum(comb(j, 3) * nn[j] for j in range(5))
            m4 = sum(comb(j, 4) * nn[j] for j in range(5))
            sa = sum(A_CERT[j] * nn[j] for j in range(5))
            sg = sum(g(j) * nn[j] for j in range(5))
            sh = comb(q, 2) * (q - 1) - 2 * comb(q, 3)
            sb = 4 * sh + 3 * 8 * x
            ssq = 2 * (comb(q, 2) * (q - 1) * 2 + q * q * (q - 1)) - 2 * q * q * (q - 1)
            if not (m1 == q * q * (q - 1) and m2 == comb(q, 2) * (q - 1) and m3 == comb(q, 3)
                    and m4 == x and sg == 8 * x and sh == comb(q + 1, 3)
                    and sa == 4 * comb(q + 1, 3) + 24 * x and sb == sa
                    and ssq == 2 * q * (q - 1) ** 2
                    and 3 * (sa + sb - ssq) == 3 * 48 * x - 2 * q * (q - 1) * (q - 5)):
                bad += 1
    check(bad == 0, "n_j, Summe a(k), Summe b(t), Summe (t-k)^2, Schlussumformung")
    print("  n_4=x, n_3=C(q,3)-4x, n_2=C(q,2)+6x, n_1=q^2(q-1)/2-4x erfuellen die Momente;")
    print("  Sum a(k) = Sum b(t) = 4C(q+1,3)+24x; Sum a + Sum b - 2q(q-1)^2 = 48x - (2/3)q(q-1)(q-5):",
          "ok" if bad == 0 else "FEHLER", "(q ungerade < 400)")

    # Schwelle
    def req(q):
        num = q * (q - 1) * (q - 5)
        return max(0, -((-num) // 72))

    def poss(q):
        return (q - 1) * (q - 3) // 6

    print("  q        :", " ".join("%4d" % q for q in range(7, 21, 2)))
    print("  verlangt :", " ".join("%4d" % req(q) for q in range(7, 21, 2)))
    print("  moeglich :", " ".join("%4d" % poss(q) for q in range(7, 21, 2)))
    wid = [q for q in range(3, 5000, 2) if req(q) > poss(q)]
    kein = [q for q in range(3, 5000, 2) if req(q) <= poss(q)]
    check(wid == list(range(15, 5000, 2)), "Widerspruch genau fuer ungerade q >= 15 (q < 5000)")
    print("  ceil(q(q-1)(q-5)/72) > floor((q-1)(q-3)/6): kleinste q", wid[:4],
          "; kein Widerspruch fuer q in", kein)
    check(kein == [3, 5, 7, 9, 11, 13], "kein Widerspruch genau fuer q <= 13")
    # reell: q(q-5) <= 12(q-3)  <=>  q^2 - 17q + 36 <= 0
    print("  reell: q^2-17q+36 <= 0 fuer q in", [q for q in range(1, 40) if q * q - 17 * q + 36 <= 0])


# ---------------------------------------------------------------- Teil 2
def miquel(q):
    return [tuple((a * t * t + bb * t + c) % q for t in range(q)) + (a,)
            for a in range(q) for bb in range(q) for c in range(q)]


def is_oa(rows, ncols, strength, q):
    cols = [[r[j] for r in rows] for j in range(ncols)]
    for S in combinations(range(ncols), strength):
        if len(set(zip(*[cols[j] for j in S]))) != q ** strength:
            return False
    return len(rows) == q ** strength


def teil2():
    print("== Teil 2: miquelsche Laguerre-Ebenen, Oval ohne Bogen ==")
    for q in (5, 7, 11):
        circ = miquel(q)
        check(is_oa(circ, q + 1, 3, q), "miquel q=%d ist OA(q^3;3,q+1,q)" % q)
        if q == 5:
            Ps = [(c, s) for c in range(q + 1) for s in range(q)]
            step = 1
        elif q == 7:
            Ps = [(q, 0), (0, 0), (2, 3), (5, 6)]
            step = 1
        else:
            Ps = [(q, 0), (0, 0), (3, 7)]
            step = 41
        ncase = 0
        okall = True
        dist_union = {}
        maxt = 0
        for (pc, ps) in Ps:
            Zc = [C for C in circ if C[pc] == ps]
            Ec = [C for C in circ if C[pc] != ps]
            for E0 in Ec[::step]:
                ncase += 1
                K = E0[:pc] + (ps,) + E0[pc + 1:]
                # (i)
                ag = [agree(C, K) for C in Zc]
                ok = max(ag) <= 3
                T = [C for C, a in zip(Zc, ag) if a == 2]
                ok &= (len(T) == q)
                # jeder Punkt von K_O hat genau eine Tangente
                touch_pts = sorted(j for C in T for j in range(q + 1) if j != pc and C[j] == K[j])
                ok &= (touch_pts == [j for j in range(q + 1) if j != pc])
                # Lemma T (b): je zwei haben einen zweiten gemeinsamen Punkt, keine drei
                second = []
                for C1, C2 in combinations(T, 2):
                    com = [(j, C1[j]) for j in range(q + 1) if C1[j] == C2[j] and j != pc]
                    if len(com) != 1:
                        ok = False
                    else:
                        second.append(com[0])
                ok &= (len(set(second)) == len(second) == comb(q, 2))
                st = st2 = st3 = sk = sk2 = sk3 = stk = ssq = sgt = sgk = 0
                par = True
                for E in Ec:
                    k = agree(E, K)
                    t = 0
                    for C in T:
                        if agree(C, E) == 1:
                            t += 1
                    if (t - k) & 1:
                        par = False
                    if t > maxt:
                        maxt = t
                    st += t
                    st2 += comb(t, 2)
                    st3 += comb(t, 3)
                    sk += k
                    sk2 += comb(k, 2)
                    sk3 += comb(k, 3)
                    stk += t * k
                    ssq += (t - k) ** 2
                    sgt += g(t)
                    sgk += g(k)
                    dist_union[(k, t)] = dist_union.get((k, t), 0) + 1
                ok &= par
                ok &= (st == sk == q * q * (q - 1))
                ok &= (st2 == sk2 == comb(q, 2) * (q - 1))
                ok &= (st3 == sk3 == comb(q, 3))
                ok &= (stk == q * q * (q - 1))
                ok &= (ssq == 2 * q * (q - 1) ** 2)
                ok &= (sgt == sgk)
                if not ok:
                    okall = False
                    print("    Abweichung q=%d P=%s E0=%s: par=%s |T|=%d st=%d sk=%d st2=%d sk2=%d "
                          "st3=%d sk3=%d stk=%d ssq=%d sgt=%d sgk=%d"
                          % (q, (pc, ps), E0, par, len(T), st, sk, st2, sk2, st3, sk3, stk, ssq, sgt, sgk))
        check(okall, "Teil 2, q=%d" % q)
        print("  q=%2d: %4d Faelle (P, E0) [%d Punkte P], alle Gleichungen: %s" %
              (q, ncase, len(Ps), "ok" if okall else "FEHLER"))
        print("        Soll: |T|=%d, Sum t=Sum k=%d, Sum C(.,2)=%d, Sum C(.,3)=%d, Sum tk=%d, "
              "Sum (t-k)^2=%d, Sum g(t)=Sum g(k)=g(%d)=%d; max t=%d" %
              (q, q * q * (q - 1), comb(q, 2) * (q - 1), comb(q, 3), q * q * (q - 1),
               2 * q * (q - 1) ** 2, q, g(q), maxt))
        print("        gemeinsame Verteilung (k,t):anzahl ueber alle Faelle:",
              " ".join("(%d,%d):%d" % (k, t, c) for (k, t), c in sorted(dist_union.items())))


# ---------------------------------------------------------------- Teil 3 / 5
def rs_words(q):
    W = []
    for a3 in range(q):
        for a2 in range(q):
            for a1 in range(q):
                for a0 in range(q):
                    row = tuple((((a3 * t + a2) * t + a1) * t + a0) % q for t in range(q)) + (a3,)
                    W.append(((a3, a2, a1, a0), row))
    return W


def jet(q, coef, col):
    a3, a2, a1, a0 = coef
    if col == q:
        return a2
    return (3 * a3 * col * col + 2 * a2 * col + a1) % q


def cliques_of_size(adj, n, size):
    res = []

    def rec(cl, cand):
        if len(cl) == size:
            res.append(frozenset(cl))
            return
        if len(cl) + len(cand) < size:
            return
        for i, v in enumerate(cand):
            rec(cl + [v], [w for w in cand[i + 1:] if w in adj[v]])

    for v in range(n):
        rec([v], sorted(w for w in adj[v] if w > v))
    return res


def all_partitions(cl, n):
    """alle Zerlegungen von range(n) in Mengen aus cl (exakte Ueberdeckung)"""
    by_v = {}
    for c in cl:
        for v in c:
            by_v.setdefault(v, []).append(c)
    out = []

    def rec(covered, chosen):
        if len(covered) == n:
            out.append(frozenset(chosen))
            return
        v = min(set(range(n)) - covered)
        for c in by_v.get(v, []):
            if not (c & covered):
                rec(covered | c, chosen + [c])

    rec(frozenset(), [])
    return out


def classes(vals):
    d = {}
    for i, v in enumerate(vals):
        d.setdefault(v, set()).add(i)
    return frozenset(frozenset(s) for s in d.values())


def rs_alpha(q, W, P):
    pc, ps = P
    cols = [j for j in range(q + 1) if j != pc]
    rows = [tuple(row[j] for j in cols) + (jet(q, coef, pc),) for coef, row in W if row[pc] == ps]
    near = [r[:-1] for r in rows]
    return is_oa(near, q, 3, q) and is_oa(rows, q + 1, 3, q)


def rs_pair(q, W, P, Pp, do_lambda):
    (pc, ps), (qc, qs) = P, Pp
    J = [j for j in range(q + 1) if j not in (pc, qc)]
    Z = [(coef, row) for coef, row in W if row[pc] == ps and row[qc] == qs]
    n = q * q
    res = {"ok": len(Z) == n}
    ZJ = [tuple(row[j] for j in J) for _, row in Z]
    wP = [jet(q, coef, pc) for coef, _ in Z]
    wPp = [jet(q, coef, qc) for coef, _ in Z]
    adj = [set() for _ in range(n)]
    maxag = 0
    for i in range(n):
        zi = ZJ[i]
        for j in range(i + 1, n):
            a = agree(zi, ZJ[j])
            if a > maxag:
                maxag = a
            if a == 0:
                adj[i].add(j)
                adj[j].add(i)
    res["ok"] &= (maxag == 1)
    res["deg"] = sorted(set(len(s) for s in adj))
    # (beta) Suche
    cl = cliques_of_size(adj, n, q)
    parts = all_partitions(cl, n)
    cP, cPp = classes(wP), classes(wPp)
    res["ncl"] = len(cl)
    res["nparts"] = len(parts)
    res["beta"] = (len(parts) == 2 and set(parts) == {cP, cPp} and cP != cPp)
    # Bueschelklasse von L_P in P': kein gemeinsamer Punkt ausser P' in L_P
    pen = {}
    okpen = True
    for i in range(n):
        s = frozenset([i] + [j for j in adj[i] if wP[j] != wP[i]])
        pen[i] = s
    okpen = all(len(s) == q for s in pen.values()) and frozenset(pen.values()) == cPp
    res["pencil_is_jetPp"] = okpen
    # (gamma)
    Es = [(coef, row) for coef, row in W if row[qc] == qs and row[pc] != ps]
    tot = 0
    i_holds = 0
    arc_ok = True
    for coef, row in Es:
        eJ = tuple(row[j] for j in J)
        badA = set()
        for zi in range(n):
            a = agree(eJ, ZJ[zi])
            if a == 2:
                badA.add(wP[zi])
            elif a > 2:
                arc_ok = False
        tot += q
        i_holds += q - len(badA)
    res["gamma_total"] = tot
    res["gamma_i_holds"] = i_holds
    res["arc_ok"] = arc_ok
    # Teil 5: Lemma Lambda
    if do_lambda:
        cs = [(coef, row) for coef, row in W if row[pc] == ps and row[qc] != qs]
        lam_set = set()
        ntan_set = set()
        tq_set = set()
        ok5 = True
        nomega = set()
        theta = {}
        for coef, row in cs:
            cJ = tuple(row[j] for j in J)
            wc = jet(q, coef, pc)
            tang = []
            for zi in range(n):
                a = agree(cJ, ZJ[zi])
                if a == 1:
                    tang.append(zi)
                elif a > 2:
                    ok5 = False
            ntan_set.add(len(tang))
            # zwei Tangenten je Bogenpunkt
            per_pt = {}
            for zi in tang:
                for idx in range(q - 1):
                    if ZJ[zi][idx] == cJ[idx]:
                        per_pt[idx] = per_pt.get(idx, 0) + 1
            ok5 &= (sorted(per_pt.values()) == [2] * (q - 1))
            lam = 0
            for x, y in combinations(tang, 2):
                if y in adj[x]:
                    lam += 1
                    theta[(x, y)] = theta.get((x, y), 0) + 1
            lam_set.add(lam)
            # t(Q) fuer Q = (Spalte, Symbol) ausserhalb des Bogens
            tQ = {}
            for zi in tang:
                for idx in range(q - 1):
                    if ZJ[zi][idx] != cJ[idx]:
                        key = (idx, ZJ[zi][idx])
                        tQ[key] = tQ.get(key, 0) + 1
            vals = list(tQ.values())
            ok5 &= (len(vals) == (q - 1) ** 2)        # jeder Punkt liegt auf >= 1 Tangente
            ok5 &= (sum(vals) == 2 * (q - 1) * (q - 2))
            ok5 &= all(v & 1 for v in vals)
            ok5 &= (lam == 2 * (q - 1) * (q - 2) - sum(comb(v, 2) for v in vals))
            tq_set |= set(vals)
            nomega.add(sum(1 for zi in tang if wP[zi] == wc))
        # theta(d,d') = Zahl der Kreise ausserhalb P', die d und d' je genau einmal treffen (Paragraph 6.3/6.4)
        th_same = set()
        th_diff = set()
        npairs = 0
        for x in range(n):
            for y in adj[x]:
                if y > x:
                    npairs += 1
                    (th_same if wP[x] == wP[y] else th_diff).add(theta.get((x, y), 0))
        res["theta"] = (sorted(th_same), sorted(th_diff), npairs)
        res["lam"] = sorted(lam_set)
        res["ntan"] = sorted(ntan_set)
        res["tq"] = sorted(tq_set)
        res["nomega"] = sorted(nomega)
        res["ok5"] = ok5
        res["narcs"] = len(cs)
    return res


def teil3und5():
    print("== Teil 3: RS-Modell (kubische Polynome auf F_q und Spalte oo) ==")
    lam_report = []
    for q in (5, 7, 11):
        W = rs_words(q)
        oa4 = is_oa([row for _, row in W], q + 1, 4, q)
        check(oa4, "RS q=%d ist OA(q^4;4,q+1,q)" % q)
        allpts = [(c, s) for c in range(q + 1) for s in range(q)]
        if q == 5:
            Ps = allpts
            pairs = [(P, Pp) for P in Ps for Pp in allpts if Pp[0] != P[0]]
        elif q == 7:
            Ps = allpts
            pairs = [(P, Pp) for P in [(0, 0), (q, 0), (3, 2)] for Pp in allpts if Pp[0] != P[0]]
        else:
            Ps = [(0, 0), (q, 0), (4, 9), (q, 5), (1, 0)]
            pairs = [((0, 0), (1, 0)), ((0, 0), (1, 4)), ((0, 0), (q, 0)), ((0, 0), (q, 3)),
                     ((q, 0), (0, 0)), ((q, 0), (2, 7)), ((4, 9), (7, 1)), ((4, 9), (q, 6)),
                     ((q, 5), (3, 3)), ((1, 0), (10, 10))]
        a_ok = all(rs_alpha(q, W, P) for P in Ps)
        check(a_ok, "(alpha) q=%d" % q)
        print("  q=%2d: D ist OA(q^4;4,q+1,q): %s; (alpha) Fastebene N_P ist OA(q^3;3,q,q) und "
              "N_P + Jet ist OA(q^3;3,q+1,q) fuer %d Punkte P: %s" %
              (q, "ja" if oa4 else "NEIN", len(Ps), "ja" if a_ok else "NEIN"))
        b_ok = True
        pen_ok = True
        ncl = set()
        nparts = set()
        degs = set()
        gt = gi = 0
        arc_ok = True
        lam = set()
        ntan = set()
        tq = set()
        nom = set()
        ok5 = True
        narcs = 0
        npairs5 = 0
        ths = set()
        thd = set()
        thn = set()
        for idx, (P, Pp) in enumerate(pairs):
            do_l = (q == 5) or (q == 7 and idx % 7 == 0) or (q == 11 and idx in (0, 3, 5, 7))
            r = rs_pair(q, W, P, Pp, do_l)
            b_ok &= r["ok"] and r["beta"]
            pen_ok &= r["pencil_is_jetPp"]
            ncl.add(r["ncl"])
            nparts.add(r["nparts"])
            degs |= set(r["deg"])
            gt += r["gamma_total"]
            gi += r["gamma_i_holds"]
            arc_ok &= r["arc_ok"]
            if do_l:
                npairs5 += 1
                lam |= set(r["lam"])
                ntan |= set(r["ntan"])
                tq |= set(r["tq"])
                nom |= set(r["nomega"])
                ok5 &= r["ok5"]
                narcs += r["narcs"]
                ths |= set(r["theta"][0])
                thd |= set(r["theta"][1])
                thn.add(r["theta"][2])
        check(b_ok, "(beta) q=%d" % q)
        check(pen_ok, "Bueschelklasse von L_P in P' = Jetklasse von P', q=%d" % q)
        check(gi == 0, "(gamma) q=%d" % q)
        check(arc_ok, "K ohne A ist q-Bogen von N_P, q=%d" % q)
        print("        %d Paare (P,P'): Grad im Graphen 'unverbunden' %s (Soll %d); q-Cliquen %s (Soll %d); "
              "Zerlegungen %s (Soll 2)" % (len(pairs), sorted(degs), 2 * (q - 1), sorted(ncl), 2 * q, sorted(nparts)))
        print("        (beta) die beiden gefundenen Zerlegungen = Jetklassen von P und P', verschieden: %s; "
              "Bueschelklasse von L_P in P' = Jetklasse von P': %s" %
              ("ja" if b_ok else "NEIN", "ja" if pen_ok else "NEIN"))
        print("        (gamma) Paare (E,A): %d, davon mit (i) in P': %d; K ohne A stets q-Bogen von N_P: %s" %
              (gt, gi, "ja" if arc_ok else "NEIN"))
        if npairs5:
            check(ok5 and lam == {(q * q - 1) // 2} and ntan == {2 * (q - 1)} and tq <= {1, 3}
                  and nom == {q - 1}, "Lemma Lambda im RS-Modell, q=%d" % q)
            check(ths == {(q - 1) ** 2} and thd == {2 * (q - 1)} and thn == {q * q * (q - 1)},
                  "theta im RS-Modell, q=%d" % q)
            lam_report.append(
                "  q=%2d: %d Paare (P,P'), %d Boegen: Tangentenzahl %s (Soll %d), Lambda %s (Soll %d), "
                "t(Q) in %s, Tangenten durch den omega-Punkt des Bogens %s (Soll %d), "
                "Zaehlidentitaeten des Beweises: %s" %
                (q, npairs5, narcs, sorted(ntan), 2 * (q - 1), sorted(lam), (q * q - 1) // 2, sorted(tq),
                 sorted(nom), q - 1, "ok" if ok5 else "FEHLER"))
            lam_report.append(
                "        unverbundene Paare durch P': %s (Soll %d); theta auf der omega-Klasse %s (Soll %d), "
                "auf der Bueschelklasse %s (Soll %d); Mittel = (q^2-1)/2 = %d" %
                (sorted(thn), q * q * (q - 1), sorted(ths), (q - 1) ** 2, sorted(thd), 2 * (q - 1),
                 (q * q - 1) // 2))
    print("== Teil 5: Lemma Lambda im RS-Modell ==")
    for line in lam_report:
        print(line)


# ---------------------------------------------------------------- Teil 4 / 6
def latin_cubes(q):
    """alle omega: [q]^3 -> [q], so dass [q]^3 + omega ein OA(q^3;3,4,q) ist"""
    cells = list(product(range(q), repeat=3))
    idx = {c: i for i, c in enumerate(cells)}
    nb = []
    for i, c in enumerate(cells):
        l = []
        for d in range(3):
            for s in range(q):
                if s != c[d]:
                    c2 = c[:d] + (s,) + c[d + 1:]
                    if idx[c2] < i:
                        l.append(idx[c2])
        nb.append(l)
    out = []
    val = [None] * len(cells)

    def rec(i):
        if i == len(cells):
            out.append(dict(zip(cells, val)))
            return
        used = {val[j] for j in nb[i]}
        for s in range(q):
            if s not in used:
                val[i] = s
                rec(i + 1)
        val[i] = None

    rec(0)
    return out


def teil4und6():
    q = 3
    print("== Teil 4: q = 3, C = [3]^5 ==")
    cubes = latin_cubes(q)
    cells = list(product(range(q), repeat=3))
    # Gegenprobe ueber die OA-Definition
    okoa = all(is_oa([c + (f[c],) for c in cells], 4, 3, q) for f in cubes)
    check(okoa and len(cubes) == 24, "24 Ergaenzungsspalten von [3]^3")
    part_of = {}
    for f in cubes:
        p = frozenset(frozenset(c for c in cells if f[c] == s) for s in range(q))
        part_of.setdefault(p, []).append(f)
    check(len(part_of) == 4, "4 Ergaenzungen als Zerlegungen")
    print("  Ergaenzungsspalten von [3]^3 (Suche): %d, als Zerlegungen: %d (je %s Benennungen)" %
          (len(cubes), len(part_of), sorted(set(len(v) for v in part_of.values()))))
    reps = [v[0] for v in part_of.values()]

    C = list(product(range(q), repeat=5))
    ntrip = 0
    nearplane_ok = True
    z2_ok = True
    schub_ok = True
    hist = {}
    for cols in combinations(range(5), 3):
        J = [j for j in range(5) if j not in cols]
        for syms in product(range(q), repeat=3):
            ntrip += 1
            X, Y, Wp = [(cols[i], syms[i]) for i in range(3)]
            # Fastebenen
            for (U, V), third in (((X, Y), Wp), ((X, Wp), Y), ((Y, Wp), X)):
                rest = sorted(J + [third[0]])
                rows = set(tuple(w[j] for j in rest) for w in C if w[U[0]] == U[1] and w[V[0]] == V[1])
                nearplane_ok &= (rows == set(cells))
            # Z und seine Zerlegungen (Suche)
            Zw = [w for w in C if all(w[c] == s for c, s in (X, Y, Wp))]
            ZJ = [tuple(w[j] for j in J) for w in Zw]
            n = len(ZJ)
            adj = [set(j for j in range(n) if j != i and agree(ZJ[i], ZJ[j]) == 0) for i in range(n)]
            parts = all_partitions(cliques_of_size(adj, n, q), n)
            z2_ok &= (n == 9 and len(parts) == 2)
            # induzierte Zerlegungen: Fastebene N(U,V) hat Spalten sorted(J + [Spalte von third])
            induced = []
            for third in (Wp, Y, X):
                rest = sorted(J + [third[0]])
                pos = rest.index(third[0])
                jpos = [rest.index(j) for j in J]
                opts = []
                for f in reps:
                    vals = []
                    for zj in ZJ:
                        cell = [None] * 3
                        cell[pos] = third[1]
                        cell[jpos[0]] = zj[0]
                        cell[jpos[1]] = zj[1]
                        vals.append(f[tuple(cell)])
                    opts.append(classes(vals))
                induced.append(opts)
            z2_ok &= all(o in parts for opts in induced for o in opts)
            for a, bq, c in product(range(4), repeat=3):
                p1, p2, p3 = induced[0][a], induced[1][bq], induced[2][c]
                ncoin = (p1 == p2) + (p1 == p3) + (p2 == p3)
                hist[ncoin] = hist.get(ncoin, 0) + 1
                if ncoin == 0:
                    schub_ok = False
    check(nearplane_ok, "jede Fastebene N(X,Y) von [3]^5 ist [3]^3")
    check(z2_ok, "Z hat genau zwei Zerlegungen, jede Ergaenzung induziert eine davon")
    check(schub_ok, "Schubfach q=3")
    print("  %d Dreierschnitte (X,Y,W): jede Fastebene ist [3]^3: %s; Z hat genau 2 Zerlegungen (Suche) und jede "
          "Ergaenzung induziert eine davon: %s" % (ntrip, "ja" if nearplane_ok else "NEIN", "ja" if z2_ok else "NEIN"))
    print("  je Dreierschnitt 4^3 = 64 Wahlen der Ergaenzungen; Zahl uebereinstimmender Paare -> Anzahl Wahlen "
          "(Summe ueber alle Dreierschnitte):", dict(sorted(hist.items())))
    print("  je Dreierschnitt:", {k: v // ntrip for k, v in sorted(hist.items())},
          "; mindestens zwei der drei stimmen stets ueberein:", "ja" if schub_ok else "NEIN")

    print("== Teil 6 (Zusatz): q = 3, Konstruktion aus Lemma NC unter Koinzidenz, D = [3]^4 ==")
    # D = [3]^4, Spalten 0..3, P = (0,0), P' = (1,0).  L_P: Spalten 1,2,3 und omega_P (Wuerfel f auf (x1,x2,x3)).
    # L_P': Spalten 0,2,3 und omega_P' (Wuerfel f2 auf (x0,x2,x3)).  Z = Woerter (0,0,u,v).
    ncoin = nnon = ncase = 0
    ok_i = ok_ii = ok_eq = True
    xs = {}
    for f in cubes:
        circP = [c + (f[c],) for c in cells]                 # Kreise von L_P: (x1,x2,x3,omega)
        clsP = classes([f[(0, u, v)] for u in range(q) for v in range(q)])
        for f2 in cubes:
            clsPp = classes([f2[(0, u, v)] for u in range(q) for v in range(q)])
            if clsP != clsPp:
                nnon += 1
                continue
            ncoin += 1
            beta_inv = {}
            for u in range(q):
                for v in range(q):
                    beta_inv[f2[(0, u, v)]] = f[(0, u, v)]
            for e0 in range(1, q):
                for e2 in range(q):
                    for e3 in range(q):
                        ncase += 1
                        A = beta_inv[f2[(e0, e2, e3)]]
                        K = (0, e2, e3, A)                  # in L_P: P' = (Spalte 1, 0) ist K[0]
                        Zc = [c for c in circP if c[0] == 0]
                        Ec = [c for c in circP if c[0] != 0]
                        ok_i &= all(agree(c, K) <= 3 for c in Zc)
                        ks = [agree(c, K) for c in Ec]
                        ok_ii &= (max(ks) <= 4)
                        x = sum(1 for k in ks if k == 4)
                        xs[x] = xs.get(x, 0) + 1
                        T = [c for c in Zc if agree(c, K) == 2]
                        ts = [sum(1 for c in T if agree(c, E) == 1) for E in Ec]
                        ok_eq &= (len(T) == q
                                  and all((t - k) % 2 == 0 for t, k in zip(ts, ks))
                                  and sum(ts) == sum(ks) == q * q * (q - 1)
                                  and sum(comb(t, 2) for t in ts) == comb(q, 2) * (q - 1)
                                  and sum(comb(t, 3) for t in ts) == comb(q, 3)
                                  and sum(comb(k, 2) for k in ks) == comb(q, 2) * (q - 1)
                                  and sum(comb(k, 3) for k in ks) == comb(q, 3)
                                  and sum(t * k for t, k in zip(ts, ks)) == q * q * (q - 1)
                                  and sum((t - k) ** 2 for t, k in zip(ts, ks)) == 2 * q * (q - 1) ** 2
                                  and sum(g(t) for t in ts) == sum(g(k) for k in ks) == 8 * x)
    check(ok_i, "Teil 6: (i) in P'")
    check(ok_ii, "Teil 6: (ii)")
    check(ok_eq, "Teil 6: Gleichungen von Satz K'")
    print("  Paare benannter Ergaenzungsspalten (omega_P, omega_P'): %d mit Koinzidenz auf Z, %d ohne" % (ncoin, nnon))
    print("  Faelle (Koinzidenz, Wort E): %d; (i) in P' gilt stets: %s; (ii) gilt stets: %s; "
          "Zahl x der Vierpunktkreise -> Faelle: %s; Lemma T, Paritaet, Momente, Sum tk, (1), (2): %s" %
          (ncase, "ja" if ok_i else "NEIN", "ja" if ok_ii else "NEIN", dict(sorted(xs.items())),
           "ok" if ok_eq else "FEHLER"))


def main():
    for f in (teil1, teil2, teil3und5, teil4und6):
        t = time.time()
        f()
        print("  [Zeit %.1f s]" % (time.time() - t), file=sys.stderr)
    print("== Ergebnis ==")
    if FAIL:
        print("FEHLSCHLAEGE (%d):" % len(FAIL))
        for x in FAIL:
            print("  -", x)
        return 1
    print("alle Pruefungen bestanden")
    return 0


if __name__ == "__main__":
    rc = main()
    print("[Gesamtzeit %.1f s]" % (time.time() - T0), file=sys.stderr)
    sys.exit(rc)
