#!/usr/bin/env python3
"""Gegenlese STAERKE5-SS, Aufgabe 2 (c), (d), (e). Eigenbau, nur Standardbibliothek.

Ebenen in Koordinaten: Punkte (x,y), Fernpunkte (m), V=(oo); Geraden y = L_m(x) + t
(L_m(x) = m*x im Koerper, bzw. x*m = x m + x^3 m^9 fuer tw27), Senkrechte x=c, l_oo.
Lage: V=(oo), a=[x=0], b=l_oo. Bogen der Form = Funktion auf F*; Parabel der Fahne
(V,l_oo) = Funktion auf ganz F.
"""
import sys


class GF:
    def __init__(self, q):
        p = 2
        while q % p:
            p += 1
        n, t = 0, q
        while t > 1:
            assert t % p == 0
            t //= p
            n += 1
        self.q, self.p, self.n = q, p, n
        irr = None
        if n > 1:
            assert n <= 3
            for code in range(q):
                c = [(code // p**i) % p for i in range(n)]
                if all((r**n + sum(c[i] * r**i for i in range(n))) % p for r in range(p)):
                    irr = c
                    break
            assert irr is not None
        self.irr = irr

        def dig(a):
            return [(a // p**i) % p for i in range(n)]

        def und(d):
            return sum(d[i] * p**i for i in range(n))

        self.add = [[und([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
        self.sub = [[und([(x - y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]

        def mul(a, b):
            da, db = dig(a), dig(b)
            pr = [0] * (2 * n)
            for i in range(n):
                for j in range(n):
                    pr[i + j] = (pr[i + j] + da[i] * db[j]) % p
            for w in range(2 * n - 2, n - 1, -1):
                cf, pr[w] = pr[w], 0
                for i in range(n):
                    pr[w - n + i] = (pr[w - n + i] - cf * irr[i]) % p
            return und(pr[:n])

        self.mul = [[mul(a, b) for b in range(q)] for a in range(q)]
        self.inv = [0] * q
        for a in range(1, q):
            c = [b for b in range(1, q) if self.mul[a][b] == 1]
            assert len(c) == 1
            self.inv[a] = c[0]
        # Stichprobe der Axiome (vollstaendig fuer q<=27)
        M, A = self.mul, self.add
        for a in range(q):
            for b in range(q):
                assert M[a][b] == M[b][a]
                for c in range(q):
                    assert M[M[a][b]][c] == M[a][M[b][c]] and M[a][A[b][c]] == A[M[a][b]][M[a][c]]

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][a]
        return r


def pruefe_ebene(F, LIN):
    """Affine Ebenenaxiome fuer die Geraden y=LIN[m][x]+t: durch zwei Punkte mit x1!=x2 genau eine,
    zwei Geraden mit m!=m' genau ein Schnittpunkt, LIN[m][0]=0."""
    q = F.q
    ok = all(LIN[m][0] == 0 for m in range(q))
    for x1 in range(q):
        for x2 in range(x1 + 1, q):
            ok &= len({F.sub[LIN[m][x1]][LIN[m][x2]] for m in range(q)}) == q
    for m1 in range(q):
        for m2 in range(m1 + 1, q):
            ok &= len({F.sub[LIN[m1][x]][LIN[m2][x]] for x in range(q)}) == q
    return ok


def analyse(F, LIN, f, X):
    """f: dict x->y auf X (x!=0). Liefert (ist Bogen, Ergaenzungspunkte auf a als v-Liste, auf l_oo als m-Liste).
    (0,v) ergaenzt: jede Gerade y=L_m(x)+v trifft den Bogen hoechstens einmal.
    (m) ergaenzt: jede Gerade der Steigung m trifft den Bogen hoechstens einmal."""
    q = F.q
    isbow = True
    Eb = []
    bad_a = set()
    for m in range(q):
        cnt = {}
        Lm = LIN[m]
        for x in X:
            d = F.sub[f[x]][Lm[x]]
            cnt[d] = cnt.get(d, 0) + 1
        mx = max(cnt.values())
        if mx > 2:
            isbow = False
        if mx == 1:
            Eb.append(m)
        for d, c in cnt.items():
            if c >= 2:
                bad_a.add(d)
    Ea = [v for v in range(q) if v not in bad_a]
    return isbow, Ea, Eb


def ist_netz(words, q):
    """q^2 Woerter, je zwei Stellen: alle Wertepaare genau einmal (gleichwertig: paarweise hoechstens eine Uebereinstimmung)."""
    if len(words) != q * q:
        return False
    L = len(words[0])
    for i in range(L):
        for j in range(i + 1, L):
            if len({(w[i], w[j]) for w in words}) != q * q:
                return False
    return True


def max_ueb(S1, S2):
    mx = 0
    for f in S1:
        for g in S2:
            c = 0
            for u, v in zip(f, g):
                if u == v:
                    c += 1
            if c > mx:
                mx = c
    return mx


def schicht_bericht(F, LIN, S, X):
    """S: Liste von Tupeln ueber X. Liefert dict mit allen Pruefungen."""
    q = F.q
    r = {"schicht": ist_netz(S, q), "boegen": True, "nEa": {}, "nEb": {}}
    Ea_of, Eb_of = [], []
    for w in S:
        f = dict(zip(X, w))
        ib, Ea, Eb = analyse(F, LIN, f, X)
        r["boegen"] &= ib
        r["nEa"][len(Ea)] = r["nEa"].get(len(Ea), 0) + 1
        r["nEb"][len(Eb)] = r["nEb"].get(len(Eb), 0) + 1
        Ea_of.append(Ea)
        Eb_of.append(Eb)

    def regulaer(E_of):
        if any(len(e) != 1 for e in E_of):
            return False
        grp = {}
        for w, e in zip(S, E_of):
            grp.setdefault(e[0], []).append(w)
        if len(grp) != q or any(len(g) != q for g in grp.values()):
            return False
        for g in grp.values():  # punktfremd: an jeder Stelle alle Werte verschieden
            for i in range(len(X)):
                if len({w[i] for w in g}) != len(g):
                    return False
        return True

    r["a_reg"] = regulaer(Ea_of)
    r["b_reg"] = regulaer(Eb_of)
    r["Ea"], r["Eb"] = Ea_of, Eb_of
    return r


def tangententafel(F, LIN, net):
    """net: q^2 Funktionen auf ganz F (Tupel, Index = x). Schluessel (x0,y0,m): Parabel, die die Gerade der
    Steigung m durch (x0,y0) nur dort trifft. Prueft Lemma M: jeder Schluessel genau einmal, je Parabel und Punkt
    genau eine Tangente."""
    q = F.q
    tab = {}
    okM = True
    for idx, P in enumerate(net):
        per_x = [0] * q
        for m in range(q):
            cnt, wo = {}, {}
            Lm = LIN[m]
            for x in range(q):
                d = F.sub[P[x]][Lm[x]]
                cnt[d] = cnt.get(d, 0) + 1
                wo[d] = x
            for d, c in cnt.items():
                if c == 1:
                    key = (wo[d], P[wo[d]], m)
                    if key in tab:
                        okM = False
                    tab[key] = idx
                    per_x[wo[d]] += 1
        if any(c != 1 for c in per_x):
            okM = False
    if len(tab) != q**3:
        okM = False
    return tab, okM


def tt_verletzt(net1, tab1, net2, tab2):
    """Zahl der Fahnen (u,z), an denen die beruehrenden Parabeln der beiden Netze einen weiteren Punkt teilen."""
    v = 0
    for key, i1 in tab1.items():
        P1, P2 = net1[i1], net2[tab2[key]]
        c = 0
        for s, t in zip(P1, P2):
            if s == t:
                c += 1
        if c > 1:
            v += 1
    return v


def t_parallel(F, LIN, net):
    """Beobachtung (T||): B*(P) = Steigung der Tangente von P im Punkt ueber x=0 (Gerade durch (0,P(0)), die P sonst
    nicht trifft). Prueft: genau eine solche Steigung je Parabel, je Steigung q Parabeln, diese auf x!=0 punktfremd."""
    q = F.q
    grp = {}
    for P in net:
        ms = [m for m in range(q) if all(F.sub[P[x]][LIN[m][x]] != P[0] for x in range(1, q))]
        if len(ms) != 1:
            return False
        grp.setdefault(ms[0], []).append(P)
    if len(grp) != q or any(len(g) != q for g in grp.values()):
        return False
    return all(len({P[x] for P in g}) == q for g in grp.values() for x in range(1, q))


def teil_c(q):
    F = GF(q)
    LIN = F.mul
    X = list(range(1, q))
    assert pruefe_ebene(F, LIN)
    par, hyp = {}, {}
    for c in range(1, q):
        par[c] = [tuple(F.add[F.add[F.mul[c][F.mul[x][x]]][F.mul[m][x]]][t] for x in X) for m in range(q) for t in range(q)]
        hyp[c] = [tuple(F.add[F.add[F.mul[c][F.inv[x]]][F.mul[m][x]]][t] for x in X) for m in range(q) for t in range(q)]
    ok_s = ok_b = True
    par_E_ok = hyp_E_ok = True
    par_reg = hyp_reg = True
    fullpar, fullhyp = {}, {}
    for c in range(1, q):
        rp = schicht_bericht(F, LIN, par[c], X)
        rh = schicht_bericht(F, LIN, hyp[c], X)
        ok_s &= rp["schicht"] and rh["schicht"]
        ok_b &= rp["boegen"] and rh["boegen"]
        k = 0
        for m in range(q):
            for t in range(q):
                par_E_ok &= rp["Ea"][k] == [t] and rp["Eb"][k] == []
                hyp_E_ok &= rh["Eb"][k] == [m] and rh["Ea"][k] == []
                k += 1
        par_reg &= rp["a_reg"] and not rp["b_reg"]
        hyp_reg &= rh["b_reg"] and not rh["a_reg"]
        # Netze: Parabeltyp + Punkt (0,E) -> Funktion auf F; Hyperbeltyp unter (x,y)->(1/x,y/x), Punkt (m_E) -> Wert in 0
        fullpar[c] = [(rp["Ea"][i][0],) + w for i, w in enumerate(par[c])]
        fh = []
        for i, w in enumerate(hyp[c]):
            f = dict(zip(X, w))
            fh.append((rh["Eb"][i][0],) + tuple(F.mul[xx][f[F.inv[xx]]] for xx in X))
        fullhyp[c] = fh
    allw = set()
    for c in range(1, q):
        allw.update(par[c])
        allw.update(hyp[c])
    disj = len(allw) == 2 * (q - 1) * q * q
    cs = list(range(1, q))
    same = []
    for S in (par, hyp):
        for i in cs:
            for j in cs:
                if i < j:
                    same.append(max_ueb(S[i], S[j]))
    cross = [max_ueb(par[i], hyp[j]) for i in cs for j in cs]
    # Netze und (TT), Lemma M
    netz_ok = all(ist_netz(fullpar[c], q) and ist_netz(fullhyp[c], q) for c in cs)
    tt = 0
    lemM = True
    ttpairs = 0
    for fam in (fullpar, fullhyp):
        tabs = {}
        for c in cs:
            tabs[c], okM = tangententafel(F, LIN, fam[c])
            lemM &= okM
        for i in cs:
            for j in cs:
                if i < j:
                    ttpairs += 1
                    tt += 1 if tt_verletzt(fam[i], tabs[i], fam[j], tabs[j]) else 0
    print(f"PG(2,{q}), Lage ((oo),{{x=0, l_oo}}): {2*(q-1)} Mengen {{cx^2+mx+t}}, {{c/x+mx+t}}")
    print(f"  jede eine Schicht: {ok_s}; alle Woerter Boegen: {ok_b}; alle {2*(q-1)*q*q} Boegen verschieden: {disj}")
    print(f"  cx^2+mx+t: genau ein Ergaenzungspunkt auf a, naemlich (0,t), keiner auf l_oo: {par_E_ok}; a-regulaer (R2), nicht b-regulaer: {par_reg}")
    print(f"  c/x+mx+t: genau ein Ergaenzungspunkt auf l_oo, naemlich (m), keiner auf a: {hyp_E_ok}; b-regulaer (R2), nicht a-regulaer: {hyp_reg}")
    print(f"  gleicher Typ, {len(same)} Paare: groesste Uebereinstimmung min {min(same)} max {max(same)} (vertraeglich: {sum(1 for s in same if s <= 2)})")
    print(f"  verschiedener Typ, {len(cross)} Paare: groesste Uebereinstimmung min {min(cross)} max {max(cross)} (vertraeglich: {sum(1 for s in cross if s <= 2)})")
    print(f"  ergaenzte Netze (beide Fahnen) sind Parabelnetze auf q Senkrechten: {netz_ok}; Lemma M (Tangentenpaarung) in allen: {lemM}")
    print(f"  (TT) verletzt in {tt} von {ttpairs} Paaren gleichen Typs (beide Fahnen)")
    tp = all(t_parallel(F, LIN, fam[c]) for fam in (fullpar, fullhyp) for c in cs)
    print(f"  Beobachtung (T||) in allen {2*(q-1)} Netzen: {tp}")


def teil_d():
    q = 8
    F = GF(q)
    LIN = F.mul
    X = list(range(1, q))
    assert pruefe_ebene(F, LIN)
    gs = []
    gs.append(("x^2", [F.mul[x][x] for x in range(q)]))
    gs.append(("x^4", [F.pw(x, 4) for x in range(q)]))
    for x0 in range(q):
        gs.append((f"1/(x+{x0})", [0 if x == x0 else F.inv[F.add[x][x0]] for x in range(q)]))
    nets, names, fam = [], [], []
    for gi, (name, g) in enumerate(gs):
        for c in range(1, q):
            nets.append([tuple(F.add[F.add[a0][F.mul[b0][x]]][F.mul[c][g[x]]] for x in X) for a0 in range(q) for b0 in range(q)])
            names.append((name, c))
            fam.append(gi)
    n = len(nets)
    allw = set()
    for S in nets:
        allw.update(S)
    ok_s = ok_b = True
    ea1 = eb1 = True
    areg = breg = 0
    fa, fb = [], []
    for S in nets:
        r = schicht_bericht(F, LIN, S, X)
        ok_s &= r["schicht"]
        ok_b &= r["boegen"]
        ea1 &= list(r["nEa"].keys()) == [1]
        eb1 &= list(r["nEb"].keys()) == [1]
        areg += r["a_reg"]
        breg += r["b_reg"]
        fa.append([(r["Ea"][i][0],) + w for i, w in enumerate(S)])
        fh = []
        for i, w in enumerate(S):
            f = dict(zip(X, w))
            fh.append((r["Eb"][i][0],) + tuple(F.mul[xx][f[F.inv[xx]]] for xx in X))
        fb.append(fh)
    print(f"PG(2,8): {n} reine Netze {{a0+b0 x+c g(x)}}, g in x^2, x^4, 1/(x+x0) (x0 in F_8), als Funktionen auf F_8*")
    print(f"  jedes eine Schicht: {ok_s}; alle Woerter Boegen: {ok_b}; verschiedene Boegen insgesamt: {len(allw)} (70*64 = {70*64})")
    print(f"  jeder Bogen genau ein Ergaenzungspunkt auf a: {ea1}; genau einer auf l_oo: {eb1}")
    print(f"  a-regulaer: {areg} von {n}; b-regulaer: {breg} von {n}")
    komp = 0
    komp_fam = 0
    hist = {}
    comp = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            mx = max_ueb(nets[i], nets[j])
            hist[mx] = hist.get(mx, 0) + 1
            if mx <= 2:
                komp += 1
                comp[i][j] = comp[j][i] = True
                if fam[i] == fam[j]:
                    komp_fam += 1
    print(f"  Paare {n*(n-1)//2}, vertraeglich: {komp}, davon in derselben Familie (gleiches g): {komp_fam}; groesste Uebereinstimmung: " + " ".join(f"{k}:{v}" for k, v in sorted(hist.items())))
    for label, full in (("Fahne (V,l_oo), Netz = Bogen + Punkt auf a", fa), ("Fahne (V,a), Netz = Bogen + Punkt auf l_oo, nach (x,y)->(1/x,y/x)", fb)):
        netz_ok = all(ist_netz(Nn, q) for Nn in full)
        tabs, lemM = [], True
        for Nn in full:
            t, okM = tangententafel(F, LIN, Nn)
            tabs.append(t)
            lemM &= okM
        v_komp = v_rest = 0
        for i in range(n):
            for j in range(i + 1, n):
                if tt_verletzt(full[i], tabs[i], full[j], tabs[j]):
                    if comp[i][j]:
                        v_komp += 1
                    else:
                        v_rest += 1
        print(f"  {label}: alle Parabelnetze: {netz_ok}; Lemma M: {lemM}; (TT) verletzt in {v_rest} der {n*(n-1)//2-komp} unvertraeglichen und {v_komp} der {komp} vertraeglichen Paare")
    # Handbeispiel
    res = []
    for cc in range(2, q):
        P1 = [F.mul[x][x] for x in range(q)]
        P2 = [F.add[F.mul[cc][F.pw(x, 4)]][F.add[1][cc]] for x in range(q)]
        t1 = [x for x in range(q) if P1[x] == 1]
        t2 = [x for x in range(q) if P2[x] == 1]
        gem = [x for x in range(q) if P1[x] == P2[x]]
        # beide sind Parabeln (jede Gerade hoechstens zweimal) ?
        par_ok = all(max([sum(1 for x in range(q) if F.sub[P[x]][F.mul[m][x]] == t) for t in range(q)]) <= 2 for P in (P1, P2) for m in range(q))
        res.append((t1 == [1], t2 == [1], len(gem), par_ok))
    print(f"  Handbeispiel y=x^2, y=c'x^4+1+c' (c' nicht 0,1; {len(res)} Werte): beide Parabeln: {all(r[3] for r in res)}; y=1 trifft beide nur in x=1: {all(r[0] and r[1] for r in res)}; gemeinsame Punkte je c': {sorted(set(r[2] for r in res))}")


def teil_e():
    q = 27
    F = GF(q)
    star = [[F.add[F.mul[x][m]][F.mul[F.pw(x, 3)][F.pw(m, 9)]] for x in range(q)] for m in range(q)]  # star[m][x] = x*m
    LIN = star
    X = list(range(1, q))
    eb = pruefe_ebene(F, LIN)
    komm = all(star[m][x] == star[x][m] for m in range(q) for x in range(q))
    neg1 = F.sub[0][1]
    S = {}
    for name, sg in (("+", 1), ("-", neg1)):
        S[name] = [tuple(F.add[F.add[F.mul[sg][F.pw(x, 4)]][star[m][x]]][b] for x in X) for m in range(q) for b in range(q)]
    print(f"tw27: GF(27) mit x^3+{F.irr[2]}x^2+{F.irr[1]}x+{F.irr[0]}, x*m = x m + x^3 m^9; Geraden y = x*m + b bilden affine Ebene: {eb}; x*m kommutativ: {komm}")
    full = {}
    for name in ("+", "-"):
        r = schicht_bericht(F, LIN, S[name], X)
        k = 0
        e_ok = True
        for m in range(q):
            for b in range(q):
                e_ok &= r["Ea"][k] == [b] and r["Eb"][k] == []
                k += 1
        print(f"  {{{name}x^4 + x*m + b}}: Schicht: {r['schicht']}; alle Boegen: {r['boegen']}; Ergaenzungspunkt genau (0,b) auf a, keiner auf l_oo: {e_ok}; (R2)/a-regulaer: {r['a_reg']}; b-regulaer: {r['b_reg']}")
        full[name] = [(r["Ea"][i][0],) + w for i, w in enumerate(S[name])]
    mx = max_ueb(S["+"], S["-"])
    gem = len(set(S["+"]) & set(S["-"]))
    print(f"  die beiden Schichten: gemeinsame Boegen {gem}, groesste Uebereinstimmung {mx} (vertraeglich: {mx <= 2})")
    netz_ok = all(ist_netz(full[nm], q) for nm in full)
    t1, m1 = tangententafel(F, LIN, full["+"])
    t2, m2 = tangententafel(F, LIN, full["-"])
    mxn = max_ueb(full["+"], full["-"])
    print(f"  ergaenzte Netze auf 27 Senkrechten: Parabelnetze: {netz_ok}; Lemma M: {m1 and m2}; groesste Uebereinstimmung der Netze {mxn}; (TT) verletzt an {tt_verletzt(full['+'], t1, full['-'], t2)} Fahnen")
    print(f"  Beobachtung (T||) in beiden Netzen: {all(t_parallel(F, LIN, full[nm]) for nm in full)}")


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "c":
        for q in (5, 7, 9, 11, 13):
            teil_c(q)
    elif what == "d":
        teil_d()
    elif what == "e":
        teil_e()
