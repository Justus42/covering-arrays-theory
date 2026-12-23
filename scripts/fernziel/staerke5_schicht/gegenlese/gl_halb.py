# Gegenlese zu Satz H, Folgerung H und der Tabelle in §3: kommutative Praehalbkoerper (Albert, Dickson).
# Eigenes Programm; benutzt keine Datei des Autors.
import sys, time
from gl_gf import GF

fehler = 0
def pruefe(name, ok, info=""):
    global fehler
    if not ok:
        fehler += 1
    print(("ok   " if ok else "FEHLER ") + name + ((" | " + str(info)) if info != "" else ""))

def untersuche(name, q, p, plus, neg, circ, basis, soll_kerne, soll_assoz=False, voll=False):
    """circ: q x q Tabelle des Praehalbkoerpers; basis: F_p-Basis von (S,+)."""
    t0 = time.time()
    T = name + ": "
    R = range(q)
    komm = all(circ[x][y] == circ[y][x] for x in R for y in R)
    # Additivitaet: vollstaendig im linken Argument (rechts folgt aus Kommutativitaet)
    add_ok = all(circ[plus[x][b]][y] == plus[circ[x][y]][circ[b][y]] for x in R for b in basis for y in R)
    nt = all(circ[x][y] != 0 for x in range(1, q) for y in range(1, q))
    pruefe(T + "kommutativ, additiv, nullteilerfrei", komm and add_ok and nt)
    # Satz H (b): x o x = m o x + t hat hoechstens zwei Loesungen, fuer alle m, t
    sq = [circ[x][x] for x in R]
    def hoechstens2(g):
        mx = 0
        for m in R:
            cnt = {}
            row = circ[m]
            for x in R:
                v = plus[g[x]][neg[row[x]]]
                c = cnt.get(v, 0) + 1
                cnt[v] = c
                if c > mx:
                    mx = c
        return mx
    mx = hoechstens2(sq)
    pruefe(T + "x o x = m o x + t hat hoechstens 2 Loesungen fuer alle (m,t) (Oval, Satz H (b))", mx == 2, "max %d" % mx)
    # Schritte des Beweises: h + h = m eindeutig; (x-h)o(x-h) = x o x - m o x + h o h
    dbl = [plus[x][x] for x in R]
    okh = sorted(dbl) == list(R)
    if okh:
        halb = [0] * q
        for x in R:
            halb[dbl[x]] = x
        okh = all(circ[plus[x][neg[halb[m]]]][plus[x][neg[halb[m]]]] ==
                  plus[plus[sq[x]][neg[circ[m][x]]]][sq[halb[m]]] for x in R for m in R)
    pruefe(T + "quadratische Ergaenzung: h+h=m eindeutig loesbar, (x-h)o(x-h) = x o x - m o x + h o h", okh)
    # Isotop mit Eins
    e = 1
    L = [circ[x][e] for x in R]
    Li = [0] * q
    for x in R:
        Li[L[x]] = x
    H = [[circ[Li[X]][Li[Y]] for Y in R] for X in R]
    eins = circ[e][e]
    pruefe(T + "Isotop (x o e)#(e o y) = x o y hat Eins und ist kommutativ", all(H[eins][x] == x for x in R) and all(H[x][y] == H[y][x] for x in R for y in R))
    na = None
    for x in range(1, q):
        for y in range(1, q):
            for z in range(1, min(q, 40)):
                if H[H[x][y]][z] != H[x][H[y][z]]:
                    na = (x, y, z)
                    break
            if na:
                break
        if na:
            break
    if soll_assoz:
        pruefe(T + "Isotop assoziativ (Kontrolle Koerper)", all(H[H[x][y]][z] == H[x][H[y][z]] for x in basis for y in R for z in basis) and na is None)
    else:
        pruefe(T + "Isotop nicht assoziativ", na is not None, "Tripel %s" % (na,))
    # Kerne (Bedingungen sind additiv in x, y: Pruefung auf Basis genuegt)
    Nl = [a for a in R if all(H[H[a][x]][y] == H[a][H[x][y]] for x in basis for y in basis)]
    Nm = [a for a in R if all(H[H[x][a]][y] == H[x][H[a][y]] for x in basis for y in basis)]
    Nr = [a for a in R if all(H[H[x][y]][a] == H[x][H[y][a]] for x in basis for y in basis)]
    pruefe(T + "Kerne links/mitte/rechts = %s" % (soll_kerne,), (len(Nl), len(Nm), len(Nr)) == soll_kerne, (len(Nl), len(Nm), len(Nr)))
    # Folgerung H im Isotop: g_mu(X) = (X#mu)#X, mu im Mittelkern
    okF = True
    gs = {}
    liste = [mu for mu in Nm if mu != 0]
    if not voll:
        liste = liste[:6]
    HR = H
    def hoechstens2H(g):
        mx = 0
        for m in R:
            cnt = {}
            row = HR[m]
            for x in R:
                v = plus[g[x]][neg[row[x]]]
                c = cnt.get(v, 0) + 1
                cnt[v] = c
                if c > mx:
                    mx = c
        return mx
    for mu in liste:
        g = [H[H[X][mu]][X] for X in R]
        gs[mu] = g
        if hoechstens2H(g) != 2:
            okF = False
        # * kommutativ:
        if any(H[H[x][mu]][y] != H[H[y][mu]][x] for x in basis for y in basis):
            okF = False
    pruefe(T + "Folgerung H: g_mu(X) = (X#mu)#X = m#X + t hoechstens 2 Loesungen, x*y=(x#mu)#y kommutativ (%d von %d mu)" % (len(liste), len(Nm) - 1), okF)
    okD = True
    for mu in liste:
        for nu in liste:
            if mu != nu:
                d = plus[mu][neg[nu]]
                if d not in gs:
                    gs[d] = [H[H[X][d]][X] for X in R]
                if any(plus[gs[mu][X]][neg[gs[nu][X]]] != gs[d][X] for X in R):
                    okD = False
    pruefe(T + "g_mu - g_nu = g_(mu-nu)", okD)
    res = dict(H=H, Nl=Nl, Nm=Nm, Nr=Nr, eins=eins, gs=gs)
    print("     (%s: %.1f s)" % (name, time.time() - t0))
    return res

def albert(p, h, k, modulus=None):
    F = GF(p, h, modulus)
    q = F.q
    fr = [F.pw(x, p ** k) for x in range(q)]
    circ = [[F.add[F.mul[fr[x]][y]][F.mul[x][fr[y]]] for y in range(q)] for x in range(q)]
    return F, circ, [p ** i for i in range(h)]

def dickson(p, k):
    K = GF(p, k)
    r = K.q
    # nu: Nichtquadrat
    quad = {K.mul[x][x] for x in range(r)}
    nu = next(x for x in range(1, r) if x not in quad)
    q = r * r
    fr = [K.pw(x, p) for x in range(r)]
    plus = [[K.add[a // r][c // r] * r + K.add[a % r][c % r] for c in range(q)] for a in range(q)]
    neg = [K.neg[a // r] * r + K.neg[a % r] for a in range(q)]
    circ = [[0] * q for _ in range(q)]
    for x in range(q):
        a, b = divmod(x, r)
        for y in range(q):
            c, d = divmod(y, r)
            circ[x][y] = K.add[K.mul[a][c]][K.mul[nu][K.mul[fr[b]][fr[d]]]] * r + K.add[K.mul[a][d]][K.mul[b][c]]
    basis = [p ** i * r for i in range(k)] + [p ** i for i in range(k)]
    return K, plus, neg, circ, basis

# Kontrolle: Koerper F_27 als "Praehalbkoerper"
F = GF(3, 3, [2, 2, 0, 1])
untersuche("F_27 (Kontrolle)", 27, 3, F.add, F.neg, F.mul, [1, 3, 9], (27, 27, 27), soll_assoz=True)
F, circ, basis = albert(3, 3, 1, [2, 2, 0, 1])
untersuche("Albert p=3,h=3,k=1 (q=27)", F.q, 3, F.add, F.neg, circ, basis, (3, 3, 3), voll=True)
K, plus, neg, circ81, basis = dickson(3, 2)
res81 = untersuche("Dickson p=3,k=2 (q=81)", 81, 3, plus, neg, circ81, basis, (3, 9, 3), voll=True)
F, circ, basis = albert(5, 3, 1)
untersuche("Albert p=5,h=3,k=1 (q=125)", F.q, 5, F.add, F.neg, circ, basis, (5, 5, 5), voll=True)
for k in (1, 2):
    F, circ, basis = albert(3, 5, k)
    untersuche("Albert p=3,h=5,k=%d (q=243)" % k, F.q, 3, F.add, F.neg, circ, basis, (3, 3, 3), voll=True)
if True:
    F, circ, basis = albert(7, 3, 1)
    untersuche("Albert p=7,h=3,k=1 (q=343)", F.q, 7, F.add, F.neg, circ, basis, (7, 7, 7), voll=True)
    K, plus5, neg5, circ625, basis = dickson(5, 2)
    untersuche("Dickson p=5,k=2 (q=625)", 625, 5, plus5, neg5, circ625, basis, (5, 25, 5), voll=True)

# Gegenprobe: Albert mit h/ggT(h,k) gerade (p=3,h=2,k=1) hat Nullteiler -> Pruefung muss anschlagen
F2, c2, b2 = albert(3, 2, 1)
pruefe("Gegenprobe: x^3 y + x y^3 ueber F_9 hat Nullteiler", any(c2[x][y] == 0 for x in range(1, 9) for y in range(1, 9)))

# Dickson 81: direkte Pruefung der 8 Schichten S_mu (paarweise vertraeglich) und des Satzes nach Folgerung H
q = 81
H, Nl, Nm = res81["H"], res81["Nl"], res81["Nm"]
gs = res81["gs"]
mus = [mu for mu in Nm if mu != 0]
okV = True
for i, mu in enumerate(mus):
    for nu in mus[i + 1:]:
        for n in range(q):
            cnt = {}
            for X in range(q):
                v = plus[plus[gs[mu][X]][neg[gs[nu][X]]]][H[n][X]]
                cnt[v] = cnt.get(v, 0) + 1
            if max(cnt.values()) > 2:
                okV = False
pruefe("Dickson 81: die 8 Schichten S_mu paarweise vertraeglich (direkt, alle 28 Paare, alle n, s)", okV)
# innerhalb einer Schicht: n#X + s hat fuer (n,s) != 0 hoechstens eine Nullstelle (klar aus Nullteilerfreiheit)
# Satz nach Folgerung H: "S_mu mit mu im linken Kern bilden eine G_V-Bahn; die uebrigen kommen von den Homologien (x,y)->(x o mu, y)"
# Bild des Bogens Y = X#X unter (X,Y) -> (X#mu, Y): in welcher Schicht S_nu liegt es?
def schicht_von(graph):          # graph: dict X -> Y ; sucht nu, n, s mit Y = g_nu(X) + n#X + s
    for nu in mus:
        # n, s aus zwei Stuetzstellen X=0 und X=eins bestimmen
        s = plus[graph[0]][neg[gs[nu][0]]]
        e1 = res81["eins"]
        n = plus[plus[graph[e1]][neg[gs[nu][e1]]]][neg[s]]          # n#eins = n
        if all(graph[X] == plus[plus[gs[nu][X]][H[n][X]]][s] for X in range(q)):
            return nu
    return None
e1 = res81["eins"]
erreicht = set()
okh = True
for mu in mus:
    graph = {H[X][mu]: gs[e1][X] for X in range(q)}
    nu = schicht_von(graph)
    if nu is None:
        okh = False
        continue
    # erwartet: nu = mu^-2 im Mittelkern
    muinv = next(a for a in mus if H[mu][a] == e1)
    if nu != H[muinv][muinv]:
        okh = False
    erreicht.add(nu)
for lam in Nl:                   # G_V: (X,Y) -> (X, lam#Y), lam im linken Kern
    if lam == 0:
        continue
    for nu in list(erreicht):
        graph = {X: H[lam][gs[nu][X]] for X in range(q)}
        erreicht.add(schicht_von(graph))
pruefe("Dickson 81: (X,Y)->(X#mu,Y) bildet S_1 auf S_(mu^-2) ab", okh)
print("     Dickson 81: von den 8 Schichten S_mu sind aus S_1 durch G_V und die Homologien (X,Y)->(X#mu,Y) erreichbar: %d" % len(erreicht))
if len(erreicht) != 8:
    print("ABWEICHUNG Satz nach Folgerung H (§3): 'die uebrigen [Schichten S_mu] kommen von den Homologien (x,y)->(x o mu,y)' - in Dickson 81 sind so nur %d der 8 Schichten S_mu aus S_1 erreichbar (S_1 -> S_(mu^-2); mu^-2 * linker Kern = Quadrate von F_9)" % len(erreicht))
else:
    print("ok   Satz nach Folgerung H: alle 8 Schichten erreichbar")

print("halb: Fehler %d" % fehler)
sys.exit(1 if fehler else 0)
