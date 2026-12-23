# Gegenlese zu Satz H / Zeuge tw27 (STAERKE5_SCHICHT_FABLE.md §3, §4, §6).
# Eigenes Programm; benutzt keine Datei des Autors.
import random, sys, time
from gl_gf import GF, Ebene, zentralkollineationen

fehler = 0
def pruefe(name, ok, info=""):
    global fehler
    if not ok:
        fehler += 1
    print(("ok   " if ok else "FEHLER ") + name + ((" | " + str(info)) if info != "" else ""))

t0 = time.time()
F = GF(3, 3, [2, 2, 0, 1])          # F_27 = F_3[t]/(t^3 - t - 1)
q, A, M, NEG = F.q, F.add, F.mul, F.neg
pruefe("F_27 = F_3[t]/(t^3-t-1): Koerperaxiome vollstaendig", F.field_check())
cube = [F.pw(x, 3) for x in range(q)]
p9 = [F.pw(x, 9) for x in range(q)]
p4 = [F.pw(x, 4) for x in range(q)]

def stern(x, m):                      # x * m = x m + x^3 m^9
    return A[M[x][m]][M[cube[x]][p9[m]]]

# Praehalbkoerper: Additivitaet, Nullteilerfreiheit, nicht kommutativ, aber x*u^3 symmetrisch
biadd = all(stern(A[x][y], m) == A[stern(x, m)][stern(y, m)] and stern(m, A[x][y]) == A[stern(m, x)][stern(m, y)]
            for x in range(q) for y in range(q) for m in range(q))
pruefe("x*m = xm + x^3 m^9 ist in beiden Argumenten additiv", biadd)
pruefe("* nullteilerfrei", all(stern(x, m) != 0 for x in range(1, q) for m in range(1, q)))
pruefe("* nicht kommutativ", any(stern(x, m) != stern(m, x) for x in range(q) for m in range(q)))
circ = [[stern(x, cube[u]) for u in range(q)] for x in range(q)]     # x o u = x*u^3 = x u^3 + x^3 u
pruefe("x o u := x*u^3 = x u^3 + x^3 u und symmetrisch",
       all(circ[x][u] == A[M[x][cube[u]]][M[cube[x]][u]] and circ[x][u] == circ[u][x] for x in range(q) for u in range(q)))
pruefe("x o x = -x^4", all(circ[x][x] == NEG[p4[x]] for x in range(q)))

# Ebene: Geraden y = x*m + b, x = c, Ferngerade
E = Ebene(q, A, lambda m, x: stern(x, m))
pruefe("(i) Ebenenaxiome tw27 vollstaendig (757 Punkte, 757 Geraden, je 28; je zwei Geraden 1 Punkt; je zwei Punkte 1 Gerade)",
       E.axiome(), "n=%d" % E.n)

# (ii) nicht desarguessch
rng = random.Random(20261223)
bad, first, valid = E.desargues_verletzung(rng, 2000)
pruefe("(ii) Desargues in tw27 verletzt (konkrete Konfiguration)", bad > 0, "verletzt %d von %d Konfigurationen; erste O,A,A',B,B',C,C',X,Y,Z = %s" % (bad, valid, first))
EK = Ebene(q, A, lambda m, x: M[m][x])    # Kontrolle: AG(2,27) mit denselben Routinen
pruefe("Kontrolle PG(2,27): Axiome", EK.axiome())
badK, firstK, validK = EK.desargues_verletzung(random.Random(20261223), 2000)
pruefe("Kontrolle PG(2,27): Desargues nie verletzt", badK == 0, "%d von %d" % (badK, validK))

# Isotop mit Eins von o : (x o e) # (e o y) = x o y, e = 1 ; Assoziativitaet, Kerne
e = 1
Lm = [circ[x][e] for x in range(q)]
Linv = [0] * q
for x in range(q):
    Linv[Lm[x]] = x
pruefe("x -> x o e bijektiv", sorted(Lm) == list(range(q)))
hash_ = [[circ[Linv[X]][Linv[Y]] for Y in range(q)] for X in range(q)]
eins = circ[e][e]
pruefe("Isotop # hat Eins e o e und ist kommutativ", all(hash_[eins][x] == x == hash_[x][eins] for x in range(q)) and
       all(hash_[x][y] == hash_[y][x] for x in range(q) for y in range(q)))
nass = sum(1 for x in range(q) for y in range(q) for z in range(q) if hash_[hash_[x][y]][z] != hash_[x][hash_[y][z]])
pruefe("Isotop # nicht assoziativ", nass > 0, "%d von %d Tripeln nicht assoziativ" % (nass, q ** 3))
Nl = [a for a in range(q) if all(hash_[hash_[a][x]][y] == hash_[a][hash_[x][y]] for x in range(q) for y in range(q))]
Nm = [a for a in range(q) if all(hash_[hash_[x][a]][y] == hash_[x][hash_[a][y]] for x in range(q) for y in range(q))]
Nr = [a for a in range(q) if all(hash_[hash_[x][y]][a] == hash_[x][hash_[y][a]] for x in range(q) for y in range(q))]
pruefe("Kerne links/mitte/rechts des Isotops = 3/3/3", (len(Nl), len(Nm), len(Nr)) == (3, 3, 3), (len(Nl), len(Nm), len(Nr)))

# Polaritaet (a,b) <-> [y = a o x - b]: tw27 ist selbstdual
def gerade_circ(a, t):                 # y = a o x + t  ist die Gerade y = x*(a^3) + t
    return cube[a] * q + t
# Punkt (x,y) <-> Gerade y' = x o x' - y ; Fernpunkt der Geraden y = a o x + t (Nummer q^2 + a^3) <-> [x = a]
cinv = [0] * q
for a in range(q):
    cinv[cube[a]] = a
def pol(pt):
    if pt == E.OO:
        return E.LOO
    if pt >= q * q:
        return E.vert(cinv[pt - q * q])
    a, b = divmod(pt, q)
    return gerade_circ(a, NEG[b])
img = [pol(pt) for pt in range(E.n)]
okpol = sorted(img) == list(range(E.n))
for pt in range(E.n):
    for qt in E.lines[img[pt]]:
        if not (E.mask[img[qt]] >> pt) & 1:
            okpol = False
pruefe("tw27 hat eine Polaritaet (x,y) <-> [y' = x o x' - y], ist also selbstdual (tw27 und tw27d isomorph)", okpol)

# Lage V = (oo), a = Ferngerade, b = [x = 0]
V = E.OO
sicht_ger = [E.vert(c) for c in range(1, q)]
Zl = [m * q + t for m in range(q) for t in range(q)]       # Geraden ausserhalb von V
allmask = E.mask

def schicht(vz):
    """Woerter x -> vz*x^4 + x*m + b, x != 0"""
    S = []
    for m in range(q):
        for b in range(q):
            w = 0
            for x in range(1, q):
                y = A[A[M[vz][p4[x]]][stern(x, m)]][b]
                w |= 1 << (x * q + y)
            S.append(w)
    return S

def pruefe_schicht(S, name):
    ok_form, ok_bogen = True, True
    for w in S:
        for c in range(1, q):
            if (w & allmask[E.vert(c)]).bit_count() != 1:
                ok_form = False
        if w & allmask[E.vert(0)] or w & allmask[E.LOO]:
            ok_form = False
        for l in Zl:
            if (w & allmask[l]).bit_count() > 2:
                ok_bogen = False
    pruefe(name + ": 729 Woerter, je ein Punkt auf jeder sichtbaren Geraden, keiner auf a, b", ok_form and len(set(S)) == q * q, len(set(S)))
    pruefe(name + ": kein kollineares Tripel (gegen alle 757 Geraden)", ok_bogen)
    paare = set()
    doppelt = 0
    for w in S:
        pts = [i for i in range(q * q) if (w >> i) & 1]
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                k = pts[i] * 1000 + pts[j]
                if k in paare:
                    doppelt += 1
                paare.add(k)
    soll = q * q * (q - 1) * (q - 2) // 2
    pruefe(name + ": jedes Paar sichtbarer Punkte auf verschiedenen sichtbaren Geraden genau einmal", doppelt == 0 and len(paare) == soll,
           "%d Paare, soll %d, doppelt %d" % (len(paare), soll, doppelt))
    mx = 0
    for i in range(len(S)):
        wi = S[i]
        for j in range(i + 1, len(S)):
            c = (wi & S[j]).bit_count()
            if c > mx:
                mx = c
    pruefe(name + ": je zwei Boegen hoechstens ein gemeinsamer Punkt (direkt)", mx <= 1, "max %d" % mx)

Sm = schicht(NEG[1])
Sp = schicht(1)
pruefe_schicht(Sm, "(iii) Schicht -x^4 + x*m + b")
pruefe_schicht(Sp, "(iv)  Schicht +x^4 + x*m + b")
hist = [0] * 5
for wi in Sm:
    for wj in Sp:
        c = (wi & wj).bit_count()
        hist[min(c, 4)] += 1
pruefe("(v) -Schicht gegen +-Schicht: alle 729*729 Paare hoechstens 2 gemeinsame Punkte", hist[3] == 0 and hist[4] == 0, "Verteilung 0/1/2/3/>=4: %s" % hist)
pruefe("-Schicht und +-Schicht disjunkt", not (set(Sm) & set(Sp)))

# Gegenprobe: eine falsche Formel muss durchfallen (x -> x^2 + x*m + b)
def schicht_falsch():
    S = []
    for m in range(q):
        for b in range(q):
            w = 0
            for x in range(1, q):
                w |= 1 << (x * q + A[A[M[x][x]][stern(x, m)]][b])
            S.append(w)
    return S
Sf = schicht_falsch()
pruefe("Gegenprobe: x^2 + x*m + b ist KEINE Menge von Boegen (Pruefung schlaegt an)",
       any((w & allmask[l]).bit_count() > 2 for w in Sf[:27] for l in Zl))

# Satz H (a): die Abbildungen (x,y) -> (x, y + x*n + s) sind Kollineationen, die jede Gerade durch V festlassen,
# mit Achse durch V (Erzeuger n, s aus einer F_3-Basis; dazu Stichprobe)
def elation(n, s):
    perm = [0] * E.n
    for x in range(q):
        d = A[stern(x, n)][s]
        for y in range(q):
            perm[x * q + y] = x * q + A[y][d]
    for m in range(q):
        perm[q * q + m] = q * q + A[m][n]
    perm[E.OO] = E.OO
    return perm
lineset = {mk: i for i, mk in enumerate(allmask)}
def ist_kollineation(perm):
    for l in E.lines:
        mk = 0
        for pt in l:
            mk |= 1 << perm[pt]
        if mk not in lineset:
            return False
    return True
okE = True
proben = [(n, 0) for n in (1, 3, 9)] + [(0, s) for s in (1, 3, 9)] + [(rng.randrange(q), rng.randrange(q)) for _ in range(10)]
for (n, s) in proben:
    perm = elation(n, s)
    if not ist_kollineation(perm):
        okE = False
    # jede Gerade durch V fest
    for l in E.thru[V]:
        if any(not (allmask[l] >> perm[pt]) & 1 for pt in E.lines[l]):
            okE = False
    if (n, s) != (0, 0):
        fix = [pt for pt in range(E.n) if perm[pt] == pt]
        achsen = [l for l in E.thru[V] if all(perm[pt] == pt for pt in E.lines[l])]
        if len(achsen) != 1 or set(fix) != set(E.lines[achsen[0]]):
            okE = False
pruefe("Satz H (a): (x,y)->(x,y+x*n+s) Kollineation, jede Gerade durch V fest, Fixpunkte = eine Gerade durch V (6 Erzeuger + 10 Stichproben)", okE)
# Bahn von {(x,-x^4)} unter den 729 Elationen = -Schicht (folgt aus der Formel; hier direkt an 16 Abbildungen)
w0 = sum(1 << (x * q + NEG[p4[x]]) for x in range(1, q))
okB = True
Smset, Spset = set(Sm), set(Sp)
for (n, s) in proben:
    perm = elation(n, s)
    w = 0
    for pt in range(q * q):
        if (w0 >> pt) & 1:
            w |= 1 << perm[pt]
    if w not in Smset:
        okB = False
pruefe("Bilder des Bogens -x^4 unter den Elationen liegen in der -Schicht", okB)
# Homologie (x,y)->(x,-y): Kollineation mit Zentrum V, Achse y=0, vertauscht die beiden Schichten
perm = [0] * E.n
for x in range(q):
    for y in range(q):
        perm[x * q + y] = x * q + NEG[y]
for m in range(q):
    perm[q * q + m] = q * q + NEG[m]
perm[E.OO] = E.OO
okh = ist_kollineation(perm)
imgS = set()
for w in Sm:
    v = 0
    for pt in range(q * q):
        if (w >> pt) & 1:
            v |= 1 << perm[pt]
    imgS.add(v)
pruefe("(x,y)->(x,-y) ist Kollineation (Homologie mit Zentrum V) und bildet -Schicht auf +-Schicht ab", okh and imgS == Spset)

# Zentralkollineationen mit Zentrum V = (oo) direkt aus der Geradenliste (alle 757 Achsen, alle Kandidaten)
tz = time.time()
G = zentralkollineationen(E, V)
El = [(perm, ax) for perm, ax in G if (allmask[ax] >> V) & 1]
Ho = [(perm, ax) for perm, ax in G if not (allmask[ax] >> V) & 1]
pruefe("tw27, V=(oo): |E_V| = 729, |G_V| = 1458 (aus der Geradenliste)", len(El) + 1 == 729 and len(G) + 1 == 1458,
       "|E_V|=%d |G_V|=%d (%.1f s)" % (len(El) + 1, len(G) + 1, time.time() - tz))
pruefe("tw27: (Z-a) Fixpunkte = V und Achse fuer alle 1457", all(sum(1 for pt in range(E.n) if perm[pt] == pt) == q + 1 + (0 if (allmask[ax] >> V) & 1 else 1)
       and all(perm[pt] == pt for pt in E.lines[ax]) for perm, ax in G))
def bildw(perm, w):
    v = 0
    for pt in range(q, q * q):
        if (w >> pt) & 1:
            v |= 1 << perm[pt]
    return v
wm = sum(1 << (x * q + NEG[p4[x]]) for x in range(1, q))
wp = sum(1 << (x * q + p4[x]) for x in range(1, q))
okZ = True
bahnE, bahnG = {wm}, {wm}
for perm, ax in G:
    for w in (wm, wp):
        v = bildw(perm, w)
        if v == w or (v & w) != (w & allmask[ax]) or (v not in Smset and v not in Spset):
            okZ = False
    v = bildw(perm, wm)
    bahnG.add(v)
    if (allmask[ax] >> V) & 1:
        bahnE.add(v)
pruefe("tw27: Lemma Z (b),(c) fuer alle 1457 gamma und K = Graph von -x^4, +x^4", okZ)
pruefe("tw27: E_V-Bahn von -x^4 = -Schicht; G_V-Bahn = beide Schichten (1458 Boegen)", bahnE == Smset and bahnG == (Smset | Spset), "%d / %d" % (len(bahnE), len(bahnG)))
# andere Zentren: nur Elationen (Achsen durch V)
for name, V2 in (("Fernpunkt (0)", q * q + 0), ("Fernpunkt (1)", q * q + 1), ("affiner Punkt (0,0)", 0), ("affiner Punkt (1,2)", 1 * q + 2)):
    e2 = zentralkollineationen(E, V2, achsen=E.thru[V2])
    soll = 27 if V2 >= q * q else 1
    pruefe("tw27: |E_V| fuer V = %s ist %d" % (name, soll), len(e2) + 1 == soll, len(e2) + 1)

# §6 Formeln: M M^T (Stichprobe von Zeilen), T T^T = I+J+D, T T^T T = T, Rang (q-1)^2 = 676 ueber F_2
S = Sm
Mrow = {}
stich = [0, 1, 5, 27, 28, 100, 400, 728]
okM = True
for zi in stich:
    z = Zl[zi]
    rz = [(allmask[z] & w).bit_count() for w in S]
    for zj in range(len(Zl)):
        z2 = Zl[zj]
        v = sum(a * (allmask[z2] & w).bit_count() for a, w in zip(rz, S) if a)
        m1, t1 = divmod(z, q)
        m2, t2 = divmod(z2, q)
        if zi == zj:
            soll = (q * q - 2 * q) + (q * q - 2 * q + 2)
        else:
            # Turmgraph: gleicher Punkt auf a = Ferngerade (m gleich) oder gleicher Punkt auf b = [x=0] (t gleich)
            d = 1 if (m1 == m2 or t1 == t2) else 0
            soll = (q * q - 2 * q + 2) - q * d
        if v != soll:
            okM = False
pruefe("§6.1 M M^T = (q^2-2q) I + (q^2-2q+2) J - q D in tw27 (8 Zeilen vollstaendig)", okM)
Trow = []
for z in Zl:
    r = 0
    for j, w in enumerate(S):
        if (allmask[z] & w).bit_count() & 1:
            r |= 1 << j
    Trow.append(r)
okT = True
Prow = []
for i in range(len(Zl)):
    r = 0
    m1, t1 = divmod(Zl[i], q)
    for j in range(len(Zl)):
        par = (Trow[i] & Trow[j]).bit_count() & 1
        m2, t2 = divmod(Zl[j], q)
        soll = (1 if i == j else 0) ^ 1 ^ (1 if (i != j and (m1 == m2 or t1 == t2)) else 0)
        if par != soll:
            okT = False
        if par:
            r |= 1 << j
    Prow.append(r)
pruefe("§6.2 T T^T = I + J + D ueber F_2 in tw27", okT)
okTTT = True
for i in range(len(Zl)):
    r = 0
    pr = Prow[i]
    j = 0
    while pr:
        if pr & 1:
            r ^= Trow[j]
        pr >>= 1
        j += 1
    if r != Trow[i]:
        okTTT = False
pruefe("§6.2 T T^T T = T ueber F_2 in tw27", okTTT)
def rang2(rows):
    rows = list(rows)
    rk = 0
    piv = {}
    for r in rows:
        while r:
            hb = r.bit_length() - 1
            if hb in piv:
                r ^= piv[hb]
            else:
                piv[hb] = r
                rk += 1
                break
    return rk
rk = rang2(Trow)
pruefe("§6.2 Rang von T ueber F_2 = (q-1)^2 = 676 in tw27", rk == (q - 1) ** 2, rk)

# §6.3 Tangentengraph an jedem sichtbaren Punkt: 2-regulaer, Kreise der Laenge 2p = 6
okG, laengen = True, {}
for u in range(q, q * q):               # sichtbare Punkte: x != 0
    ls = [l for l in E.thru[u] if l < q * q]
    bs = [w for w in S if (w >> u) & 1]
    if len(ls) != q or len(bs) != q:
        okG = False
    adjL = {l: [j for j, w in enumerate(bs) if (allmask[l] & w).bit_count() == 1] for l in ls}
    adjB = {j: [l for l in ls if (allmask[l] & w).bit_count() == 1] for j, w in enumerate(bs)}
    if any(len(v) != 2 for v in adjL.values()) or any(len(v) != 2 for v in adjB.values()):
        okG = False
        continue
    seen = set()
    for l0 in ls:
        if l0 in seen:
            continue
        ln, cur, prev = 0, l0, None
        while True:
            seen.add(cur)
            nb = [j for j in adjL[cur] if j != prev]
            j = nb[0]
            ln += 1
            nl = [l for l in adjB[j] if l != cur]
            nxt = nl[0]
            ln += 1
            prev = j
            cur = nxt
            if cur == l0:
                break
        laengen[ln] = laengen.get(ln, 0) + 1
pruefe("§6.3 Tangentengraph in tw27 (-Schicht): 2-regulaer, alle Kreise Laenge 6", okG and set(laengen) == {6}, laengen)

print("tw27: Fehler %d  (%.1f s)" % (fehler, time.time() - t0))
sys.exit(1 if fehler else 0)
