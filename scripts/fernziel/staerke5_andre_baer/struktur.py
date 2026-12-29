"""Strukturpruefungen zur Bogenform in Andre- und subregulaeren Ebenen (Abschnitt 1, 2 des
Berichts).  Alles exakt, endliche Aufzaehlung; nur Standardbibliothek.

S1  Spreizung gueltig (Partition, GF(p)-Teilraeume).
S2  Jede ersetzte Komponente ist eine affine Baer-Teilebene (zwei GF(q)-unabhaengige Vektoren),
    und die Komponenten eines ersetzten Regulus sind genau die lambda*B, lambda in GF(q)*.
S3  Richtungsmenge jeder Baer-Komponente = Steigungsmenge ihres Regulus.
S4  Jede gewoehnliche GF(q)-Gerade mit Steigung in R_c trifft jede Kosette der Familie c in 0 oder
    s Punkten, jede Kosette einer anderen Familie in genau 1 Punkt, jede geerbte Gerade in 1 Punkt.
S5  Kappe in PG(3,s) (Dot §3) fuer jede Familie: drei Kosetten verschiedener Komponenten
    kopunktal <=> Kappenpunkte kollinear (vollstaendig bei s = 5, Stichprobe bei s = 7).
S6  Ebenen <-> Geraden: fuer jede Gerade g mit Steigung in R_c liegen die s(s+1) Kosetten der
    Familie c, die g in s Punkten treffen, zusammen mit einem Punkt der Achse J in einer Ebene
    von PG(3,s); verschiedene g ergeben verschiedene Ebenen.
S7  Andre-Dualkriterium: drei Geraden gleichen Typs y = m x^e + c_m sind genau dann kopunktal,
    wenn die Punkte (m, c_m) in AG(2,q) kollinear sind.
S8  Andre-Symmetrie: (x,y) -> (x^s, y) bildet Andre(C) auf Andre(GF(s)* \\ C) ab.
"""
import random
from gf import GF
from ebene import andre_komp, subreg_komp, pruefe_spreizung, linien, moebius, baer_regulus

random.seed(20261229)


def rang_mod(M, p):
    M = [r[:] for r in M]
    rk, spalten = 0, len(M[0]) if M else 0
    for c in range(spalten):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [(x * inv) % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def familien(F, kom):
    """Liste der Familien: je Familie die Indizes ihrer Komponenten und die Steigungsmenge."""
    q = F.q
    fam = {}
    for j, (name, K) in enumerate(kom):
        if name[0] == 'b':        # Andre: Familie = Norm
            fam.setdefault(('N', F.norm(name[1])), []).append(j)
        elif name[0] == 'B':
            fam.setdefault(('G', name[1]), []).append(j)
    return fam


def steigung(F, P, Q):
    q = F.q
    dx = F.sub[P // q][Q // q]; dy = F.sub[P % q][Q % q]
    return None if dx == 0 else F.mul[dy][F.inv[dx]]


def pruefe(F, kom, name, kappe_voll):
    q, s = F.q, F.p
    out = []
    pruefe_spreizung(F, kom)
    out.append(f"{name}: S1 Spreizung ok ({len(kom)} Komponenten)")
    fam = familien(F, kom)
    lineof = linien(F, kom)
    geerbt = [j for j, (nm, _) in enumerate(kom) if nm[0] in ('m',) or nm == 'inf']
    # S2, S3
    richt = {}
    for key, js in fam.items():
        K0 = kom[js[0]][1]
        P1 = K0[1]
        P2 = next(P for P in K0 if F.sub[F.mul[P1 // q][P % q]][F.mul[P1 % q][P // q]] != 0)
        assert P2
        bilder = set()
        for lam in range(1, q):
            bilder.add(frozenset(F.mul[lam][P // q] * q + F.mul[lam][P % q] for P in K0))
        assert bilder == {frozenset(kom[j][1]) for j in js}, "Familie != lambda*B"
        R = set()
        for j in js:
            K = kom[j][1]
            rj = {steigung(F, K[0], P) for P in K[1:]}
            assert len(rj) == s + 1
            R |= rj
            assert rj == R
        richt[key] = R
    out.append(f"{name}: S2 {len(fam)} Familien, je s+1 = {s+1} Baer-Teilebenen lambda*B; S3 Richtungsmengen = Reguli")
    # S4
    zaehl = {'eigen': {}, 'fremd': {}, 'geerbt': {}}
    for key, R in richt.items():
        for m in R:
            for c in range(q):          # Gerade y = m x + c bzw. x = c
                if m is None:
                    g = [c * q + y for y in range(q)]
                else:
                    g = [x * q + F.add[F.mul[m][x]][c] for x in range(q)]
                for j in range(len(kom)):
                    h = [0] * q
                    for P in g:
                        h[lineof[j][P]] += 1
                    werte = set(h)
                    if j in fam[key]:
                        art = 'eigen'
                    elif j in geerbt:
                        art = 'geerbt'
                    else:
                        art = 'fremd'
                    zaehl[art][tuple(sorted(werte))] = zaehl[art].get(tuple(sorted(werte)), 0) + 1
    assert set(zaehl['eigen']) == {(0, s)}
    assert set(zaehl['fremd']) <= {(1,)} and set(zaehl['geerbt']) == {(1,)}
    out.append(f"{name}: S4 Schnittmuster je Kosette: Familie {{0,{s}}}, fremde Familie {{1}}, geerbt {{1}} "
               f"({sum(zaehl['eigen'].values())}/{sum(zaehl['fremd'].values())}/{sum(zaehl['geerbt'].values())} Klassen-Geraden-Paare)")
    # S5, S6: Dots Kappe in Koordinaten der Familie.  Fuer eine Familie mit Komponenten lambda*B
    # waehlen wir G in GL(2,q) mit G(GF(s)^2) = B; z' = G^{-1} z.  ell_lambda(w) = Im(w/lambda).
    theta = next(a for a in range(q) if a >= s)       # Basis {1, theta}
    assert theta == s
    def im(w):
        return F.dig[w][1]
    def re(w):
        return F.dig[w][0]
    for key, js in sorted(fam.items(), key=lambda kv: str(kv[0]))[:2]:
        K0 = kom[js[0]][1]
        # Basis von B = K0 ueber GF(s): zwei GF(q)-unabhaengige Punkte
        P1 = K0[1]
        P2 = next(P for P in K0 if F.sub[F.mul[P1 // q][P % q]][F.mul[P1 % q][P // q]] != 0)
        a, c = P1 // q, P1 % q
        b, d = P2 // q, P2 % q
        det = F.sub[F.mul[a][d]][F.mul[b][c]]
        di = F.inv[det]
        Gi = (F.mul[d][di], F.mul[F.neg[b]][di], F.mul[F.neg[c]][di], F.mul[a][di])
        def strich(P):
            x, y = P // q, P % q
            return (F.add[F.mul[Gi[0]][x]][F.mul[Gi[1]][y]], F.add[F.mul[Gi[2]][x]][F.mul[Gi[3]][y]])
        # Komponente j = lambda_j * B: lambda_j aus einem Punkt
        lamb = {}
        for j in js:
            P = kom[j][1][1]
            x1, y1 = strich(P)
            # P' = lambda*(u,v), (u,v) in GF(s)^2; lambda bis auf GF(s)* bestimmt
            lam = x1 if x1 else y1
            lamb[j] = lam
            assert all(F.mul[F.inv[lam]][w] < s for P2_ in kom[j][1] for w in strich(P2_))
        def kappenpunkt(j, P):
            lam = lamb[j]
            li = F.inv[lam]
            # ell(w) = Im(w / lam); als Linearform auf GF(q) = GF(s)+GF(s)theta: Werte auf 1, theta
            l1, l2 = im(F.mul[1][li]), im(F.mul[theta][li])
            x1, y1 = strich(P)
            return [l1, l2, im(F.mul[x1][li]), im(F.mul[y1][li])]
        kos = [(j, l) for j in js for l in range(q)]
        vert = {}
        for j in js:
            for P in range(q * q):
                vert.setdefault((j, lineof[j][P]), P)
        punkte = {k: kappenpunkt(k[0], vert[k]) for k in kos}
        # Bijektion Kosetten <-> Punkte ausserhalb J
        norm = set()
        for v in punkte.values():
            i = next(i for i in range(4) if v[i])
            iv = pow(v[i], s - 2, s)
            norm.add(tuple((x * iv) % s for x in v))
        assert len(norm) == len(kos) and all(v[0] or v[1] for v in norm)
        # S5
        inter = {}
        def schnitt(j1, j2):
            if (j1, j2) not in inter:
                tab = {}
                for P in range(q * q):
                    tab[(lineof[j1][P], lineof[j2][P])] = P
                inter[(j1, j2)] = tab
            return inter[(j1, j2)]
        tests = 0
        tripel = [(j1, j2, j3) for j1 in js for j2 in js for j3 in js if j1 < j2 < j3]
        for (j1, j2, j3) in tripel:
            tab = schnitt(j1, j2)
            proben = ([(l1, l2, l3) for l1 in range(q) for l2 in range(q) for l3 in range(q)]
                      if kappe_voll else
                      [(random.randrange(q), random.randrange(q), random.randrange(q)) for _ in range(3000)])
            for (l1, l2, l3) in proben:
                P = tab[(l1, l2)]
                kop = lineof[j3][P] == l3
                kol = rang_mod([punkte[(j1, l1)], punkte[(j2, l2)], punkte[(j3, l3)]], s) <= 2
                assert kop == kol
                tests += 1
        out.append(f"{name}: S5 Familie {key[0]}{key[1]}: kopunktal <=> kollinear in PG(3,{s}), {tests} Tripel")
        # S6
        R = richt[key]
        ebenen = set()
        for m in R:
            for c0 in range(q):
                if m is None:
                    g = [c0 * q + y for y in range(q)]
                else:
                    g = [x * q + F.add[F.mul[m][x]][c0] for x in range(q)]
                T = []
                for j in js:
                    h = {}
                    for P in g:
                        h[lineof[j][P]] = h.get(lineof[j][P], 0) + 1
                    T += [punkte[(j, l)] for l, n in h.items() if n == s]
                assert len(T) == s * (s + 1)
                assert rang_mod(T, s) == 3
                # Ebenengleichung (Kern) normieren
                M = [r[:] for r in T]
                # Nullraum der 4 Spalten
                nr = None
                for v0 in range(s ** 4):
                    v = [(v0 // s ** i) % s for i in range(4)]
                    if any(v) and all(sum(a * b for a, b in zip(r, v)) % s == 0 for r in M[:6]) and \
                       all(sum(a * b for a, b in zip(r, v)) % s == 0 for r in M):
                        nr = v
                        break
                i = next(i for i in range(4) if nr[i]); iv = pow(nr[i], s - 2, s)
                nr = tuple((x * iv) % s for x in nr)
                assert nr[2] or nr[3], "Ebene enthaelt J"
                ebenen.add(nr)
        assert len(ebenen) == len(R) * q
        out.append(f"{name}: S6 Familie {key[0]}{key[1]}: {len(ebenen)} = s^2(s+1) Geraden <-> verschiedene Ebenen nicht durch J")
    return out


def andre_dual(F, kom, name, proben=20000):
    """S7"""
    q = F.q
    lineof = linien(F, kom)
    typ = {}
    for j, (nm, K) in enumerate(kom):
        if nm == 'inf':
            continue
        typ.setdefault(nm[0], []).append((j, nm[1]))
    n = 0
    for t, lst in typ.items():
        for _ in range(proben):
            (j1, m1), (j2, m2), (j3, m3) = random.sample(lst, 3)
            c = [random.randrange(q) for _ in range(3)]
            # Gerade j mit Achsenabschnitt c: Punkt (0, c) liegt darauf
            l = [lineof[j][0 * q + ci] for j, ci in zip((j1, j2, j3), c)]
            kop = any(lineof[j1][P] == l[0] and lineof[j2][P] == l[1] and lineof[j3][P] == l[2]
                      for P in range(q * q))
            # kollinear in AG(2,q): (m2-m1)(c3-c1) = (m3-m1)(c2-c1)
            lhs = F.mul[F.sub[m2][m1]][F.sub[c[2]][c[0]]]
            rhs = F.mul[F.sub[m3][m1]][F.sub[c[1]][c[0]]]
            assert kop == (lhs == rhs)
            n += 1
    return f"{name}: S7 Andre-Dualkriterium (gleicher Typ: kopunktal <=> (m,c_m) kollinear), {n} Proben"


def andre_sym(F, C):
    q, s = F.q, F.p
    A = andre_komp(F, C)
    Cc = set(range(1, s)) - set(C)
    B = andre_komp(F, Cc)
    bild = {frozenset(F.pw(P // q, s) * q + P % q for P in K) for _, K in A}
    assert bild == {frozenset(K) for _, K in B}
    return f"q={q}: S8 (x,y)->(x^s,y) bildet Andre{sorted(C)} auf Andre{sorted(Cc)} ab"


def gemeinsames_netz(F, Rs):
    """Gibt es Traeger P != Q (Punkte von PG(1,q)), bzgl. derer alle Reguli Normkreise sind?"""
    q = F.q
    pts = [None] + list(range(q))
    alle = set().union(*Rs)

    def h(z, P, Q):
        if z == P:
            return 0
        if z == Q:
            return None
        if z is None:
            return 1
        num = F.sub[z][P] if P is not None else 1
        den = F.sub[z][Q] if Q is not None else 1
        if P is None:
            return F.inv[den]
        return F.mul[num][F.inv[den]]
    for P in pts:
        for Q in pts:
            if P == Q or P in alle or Q in alle:
                continue
            if all(len({F.norm(h(z, P, Q)) for z in R}) == 1 for R in Rs):
                return (P, Q)
    return None


def alle_kreise(F):
    """Alle Baer-Teilgeraden (Reguli der regulaeren Spreizung) mit erzeugender Matrix."""
    q = F.q
    kreise = {}
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    if F.sub[F.mul[a][d]][F.mul[b][c]] == 0:
                        continue
                    kreise.setdefault(frozenset(baer_regulus(F, (a, b, c, d))), (a, b, c, d))
    return kreise


def nicht_andre_drei(F):
    """Vollstaendige Aufzaehlung: Tripel paarweise disjunkter Reguli; Anzahl ohne gemeinsames
    Andre-Netz; erstes Beispiel (lexikographisch in der Aufzaehlungsreihenfolge)."""
    kreise = alle_kreise(F)
    K = list(kreise)
    n = nc = 0
    bsp = None
    for i in range(len(K)):
        for j in range(i + 1, len(K)):
            if K[i] & K[j]:
                continue
            for k in range(j + 1, len(K)):
                if K[k] & K[i] or K[k] & K[j]:
                    continue
                n += 1
                if gemeinsames_netz(F, [set(K[i]), set(K[j]), set(K[k])]) is None:
                    nc += 1
                    if bsp is None:
                        bsp = [kreise[K[i]], kreise[K[j]], kreise[K[k]]]
    return len(K), n, nc, bsp


def zwei_kreise_test(F, anzahl=300):
    """Gegenprobe zur Aussage 'zwei disjunkte Reguli liegen in einem Andre-Netz'."""
    q, s = F.q, F.p
    rnd = random.Random(11)
    R1 = set(baer_regulus(F, (1, 0, 0, 1)))
    n = 0
    while n < anzahl:
        G = tuple(rnd.randrange(q) for _ in range(4))
        if F.sub[F.mul[G[0]][G[3]]][F.mul[G[1]][G[2]]] == 0:
            continue
        R = set(baer_regulus(F, G))
        if len(R) != s + 1 or R & R1:
            continue
        assert gemeinsames_netz(F, [R1, R]) is not None
        n += 1
    return f"q={q}: {n} zufaellige disjunkte Regulus-Paare, jedes in einem gemeinsamen Andre-Netz"


if __name__ == '__main__':
    zeilen = []
    F5 = GF(5, 2)
    zeilen += pruefe(F5, andre_komp(F5, {1, 2}), "q=25 Andre{1,2}", True)
    zeilen.append(zwei_kreise_test(F5))
    nk_, n3, nc3, drei = nicht_andre_drei(F5)
    zeilen.append(f"q=25: {nk_} Reguli, {n3} Tripel paarweise disjunkt, davon {nc3} ohne gemeinsames Andre-Netz; Beispiel G = {drei}")
    zeilen += pruefe(F5, subreg_komp(F5, drei), "q=25 subregulaer (3 Reguli, nicht Andre)", True)
    zeilen.append(andre_dual(F5, andre_komp(F5, {1, 2}), "q=25 Andre{1,2}"))
    zeilen.append(andre_sym(F5, {1, 2}))
    F7 = GF(7, 2)
    zeilen += pruefe(F7, andre_komp(F7, {1, 3}), "q=49 Andre{1,3}", False)
    zeilen.append(andre_dual(F7, andre_komp(F7, {1, 3}), "q=49 Andre{1,3}", 3000))
    zeilen.append(andre_sym(F7, {1, 3}))
    zeilen.append(andre_sym(F7, {1, 2, 4}))
    zeilen.append(zwei_kreise_test(F7, 100))
    for z in zeilen:
        print(z)
