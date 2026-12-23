# Gegenlese zu Lemma Z, Satz E (§2), §5 und den Formeln in §6 an PG(2,5) und PG(2,7).
# Eigenes Programm; benutzt keine Datei des Autors.
import sys, time
from gl_gf import GF, Ebene, zentralkollineationen

fehler = 0
def pruefe(name, ok, info=""):
    global fehler
    if not ok:
        fehler += 1
    print(("ok   " if ok else "FEHLER ") + name + ((" | " + str(info)) if info != "" else ""))

def rang2(rows):
    rk, piv = 0, {}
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

def lauf(p, h=1, voll=True):
    t0 = time.time()
    F = GF(p, h)
    q, A, M, NEG = F.q, F.add, F.mul, F.neg
    E = Ebene(q, A, lambda m, x: M[m][x])
    T = "PG(2,%d): " % q
    schritt = 1 if voll else 11
    pruefe(T + "Ebenenaxiome vollstaendig", E.axiome())
    V = E.OO
    mask = E.mask
    Zl = [l for l in range(E.n) if not (mask[l] >> V) & 1]
    a_ger, b_ger = E.LOO, E.vert(0)
    sicht = [E.vert(c) for c in range(1, q)]

    # Zentralkollineationen mit Zentrum V aus der Geradenliste
    G = zentralkollineationen(E, V)
    El = [(perm, ax) for perm, ax in G if (mask[ax] >> V) & 1]
    Ho = [(perm, ax) for perm, ax in G if not (mask[ax] >> V) & 1]
    pruefe(T + "|E_V| = q^2, |G_V| = q^2 (q-1)", len(El) + 1 == q * q and len(G) + 1 == q * q * (q - 1), "|E_V|=%d |G_V|=%d" % (len(El) + 1, len(G) + 1))
    # (Z-a): Fixpunkte = V und Achse ; (Z-b): Elationen bilden Gruppe, normal in G_V; frei auf Z
    okZa = all(set(pt for pt in range(E.n) if perm[pt] == pt) == set(E.lines[ax]) | {V} for perm, ax in G)
    pruefe(T + "(Z-a) Fixpunkte jeder Zentralkollineation != 1 sind genau V und die Punkte der Achse", okZa)
    Eset = {tuple(perm) for perm, ax in El} | {tuple(range(E.n))}
    Gset = {tuple(perm) for perm, ax in G} | {tuple(range(E.n))}
    def komp(f, g):
        return tuple(f[g[i]] for i in range(E.n))
    def invp(f):
        r = [0] * E.n
        for i, v in enumerate(f):
            r[v] = i
        return tuple(r)
    okgrp = all(komp(f, g) in Eset for f in Eset for g in Eset)
    oknorm = all(komp(komp(g, e), invp(g)) in Eset for g in list(Gset)[::7] for e in Eset)
    okab = all(komp(f, g) == komp(g, f) for f in Eset for g in Eset)
    okexp = all(all(x == i for i, x in enumerate(__import__('functools').reduce(lambda u, _: komp(u, f), range(p - 1), f))) for f in Eset)
    pruefe(T + "(Z-b),(Z-c) E_V ist Gruppe, abelsch, Exponent p, normal in G_V (Stichprobe jedes 7. g)", okgrp and oknorm and okab and okexp)
    lineperm_free = True
    for perm, ax in El:
        for l in Zl:
            mk = 0
            for pt in E.lines[l]:
                mk |= 1 << perm[pt]
            if mk == mask[l]:
                lineperm_free = False
    pruefe(T + "E_V wirkt frei auf den q^2 Geraden ausserhalb von V", lineperm_free)

    # alle Boegen der Form durch eigene Rueckverfolgung
    boegen = []
    def rec(i, pts, w):
        if i == len(sicht):
            boegen.append(w)
            return
        for pt in E.lines[sicht[i]]:
            if pt == V:
                continue
            ok = True
            for j in range(len(pts)):
                l = E.join[pts[j]][pt]
                if (mask[l] & w).bit_count() >= 2:
                    ok = False
                    break
            if ok:
                rec(i + 1, pts + [pt], w | (1 << pt))
    rec(0, [], 0)
    N = len(boegen)
    pruefe(T + "N_Form = 2 q^2 (q-1), teilbar durch |G_V|", N == 2 * q * q * (q - 1) and N % (len(G) + 1) == 0, "N_Form=%d, |G_V|=%d" % (N, len(G) + 1))
    # jede Kontrolle: Bogen gegen alle Geraden
    pruefe(T + "jeder gefundene Bogen: <=2 Punkte auf jeder Geraden von Z, genau 1 je sichtbarer Gerade",
           all(all((w & mask[l]).bit_count() <= 2 for l in Zl) and all((w & mask[l]).bit_count() == 1 for l in sicht) for w in boegen))
    # Segre-Formel
    inv = F.inv
    formel = set()
    for c in range(1, q):
        for m in range(q):
            for t in range(q):
                formel.add(sum(1 << (x * q + A[A[M[c][M[x][x]]][M[m][x]]][t]) for x in range(1, q)))
                formel.add(sum(1 << (x * q + A[A[M[c][inv[x]]][M[m][x]]][t]) for x in range(1, q)))
    pruefe(T + "Boegen der Form = Graphen von c x^2 + m x + t und c/x + m x + t (c != 0)", formel == set(boegen))

    bset = set(boegen)
    def bildw(perm, w):
        v = 0
        for pt in range(q * q):
            if (w >> pt) & 1:
                v |= 1 << perm[pt]
        return v
    # Lemma Z (a),(b),(c) fuer alle gamma in G_V und alle Boegen
    okZ = True
    for perm, ax in G[::schritt]:
        for w in boegen:
            v = bildw(perm, w)
            if v not in bset or v == w or (v & w) != (w & mask[ax]):
                okZ = False
    pruefe(T + "Lemma Z: gamma K Bogen der Form, K geschnitten gamma K = K geschnitten Achse, gamma K != K (%s gamma, alle K)" % ("alle" if voll else "jedes 11."), okZ)
    # Bahnen
    par = sum(1 << (x * q + M[x][x]) for x in range(1, q))
    hyp = sum(1 << (x * q + inv[x]) for x in range(1, q))
    def ist_schicht(S):
        S = list(S)
        if len(S) != q * q:
            return False
        for i in range(len(S)):
            for j in range(i + 1, len(S)):
                if (S[i] & S[j]).bit_count() > 1:
                    return False
        paare = set()
        for w in S:
            pts = [i for i in range(q * q) if (w >> i) & 1]
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    paare.add((pts[i], pts[j]))
        return len(paare) == q * q * (q - 1) * (q - 2) // 2
    for name, w0 in (("Parabel y=x^2", par), ("Hyperbel y=1/x", hyp)):
        bahn = {w0} | {bildw(perm, w0) for perm, ax in El}
        pruefe(T + "Bahn der %s unter E_V: q^2 Boegen, Schicht (paarweise <=1, jedes Paar genau einmal)" % name, ist_schicht(bahn), len(bahn))
        gb = {w0} | {bildw(perm, w0) for perm, ax in G}
        pruefe(T + "Bahn der %s unter G_V hat |G_V| Boegen" % name, len(gb) == len(G) + 1, len(gb))
    # E_V-Bahnen aller Boegen
    bahnen, rest = [], set(boegen)
    while rest:
        w0 = next(iter(rest))
        bahn = frozenset({w0} | {bildw(perm, w0) for perm, ax in El})
        bahnen.append(bahn)
        rest -= bahn
    pruefe(T + "E_V-Bahnen: 2(q-1) Stueck, alle Schichten", len(bahnen) == 2 * (q - 1) and all(ist_schicht(b) for b in bahnen), len(bahnen))

    # alle Schichten als exakte Ueberdeckung der Punktpaare (eigene Suche)
    idx = {w: i for i, w in enumerate(boegen)}
    komp_mask = []
    for w in boegen:
        mk = 0
        for j, v in enumerate(boegen):
            if v != w and (v & w).bit_count() <= 1:
                mk |= 1 << j
        komp_mask.append(mk)
    vis = [pt for pt in range(q * q) if pt >= q]
    through = {pt: 0 for pt in vis}
    for j, w in enumerate(boegen):
        for pt in vis:
            if (w >> pt) & 1:
                through[pt] |= 1 << j
    # Paare in fester Reihenfolge; Verzweigung ueber das unbedeckte Paar mit den wenigsten Kandidaten
    paarliste = [(u, v) for i, u in enumerate(vis) for v in vis[i + 1:] if u // q != v // q]
    pmask = [through[u] & through[v] for u, v in paarliste]
    loes = []
    knoten = [0]
    def suche(avail, chosen, cov):
        knoten[0] += 1
        if len(chosen) == q * q:
            loes.append(frozenset(boegen[j] for j in chosen))
            return
        best, bc = None, None
        for k in range(len(paarliste)):
            if cov[k]:
                continue
            c = (pmask[k] & avail).bit_count()
            if bc is None or c < bc:
                best, bc = k, c
                if c <= 1:
                    break
        if not bc:
            return
        cand = pmask[best] & avail
        j = 0
        while cand:
            if cand & 1:
                w = boegen[j]
                newcov = cov[:]
                for k in range(len(paarliste)):
                    u, v = paarliste[k]
                    if (w >> u) & 1 and (w >> v) & 1:
                        newcov[k] = True
                suche(avail & komp_mask[j], chosen + [j], newcov)
            cand >>= 1
            j += 1
    suche((1 << N) - 1, [], [False] * len(paarliste))
    pruefe(T + "Schichten (exakte Ueberdeckung, vollstaendige Suche): 2(q-1), alle E_V-Bahnen", len(loes) == 2 * (q - 1) and set(loes) == set(bahnen),
           "%d Schichten, %d Suchknoten" % (len(loes), knoten[0]))
    # vertraegliche Paare von Schichten
    vertr = 0
    for i in range(len(bahnen)):
        for j in range(i + 1, len(bahnen)):
            if all((u & v).bit_count() <= 2 for u in bahnen[i] for v in bahnen[j]):
                vertr += 1
    pruefe(T + "vertraegliche Schichtpaare = 2 * C(q-1,2) (zwei Familien)", vertr == (q - 1) * (q - 2), vertr)

    # §6 Formeln fuer jede Schicht
    def zab(l):       # Koordinaten im Turmgraphen: Punkt auf a, Punkt auf b
        return E.meet[l][a_ger], E.meet[l][b_ger]
    okM = okT = okTTT = okR = okJT = True
    formelbahnen = bahnen if voll else bahnen[:2]
    for S in formelbahnen:
        S = list(S)
        Mm = [[(mask[z] & w).bit_count() for w in S] for z in Zl]
        for i in range(len(Zl)):
            for j in range(len(Zl)):
                v = sum(x * y for x, y in zip(Mm[i], Mm[j]))
                if i == j:
                    soll = (q * q - 2 * q) + (q * q - 2 * q + 2)
                else:
                    ai, bi = zab(Zl[i]); aj, bj = zab(Zl[j])
                    soll = (q * q - 2 * q + 2) - q * (1 if (ai == aj or bi == bj) else 0)
                if v != soll:
                    okM = False
        Tr = [sum(((x & 1) << j) for j, x in enumerate(row)) for row in Mm]
        Pr = []
        for i in range(len(Zl)):
            r = 0
            for j in range(len(Zl)):
                parb = (Tr[i] & Tr[j]).bit_count() & 1
                ai, bi = zab(Zl[i]); aj, bj = zab(Zl[j])
                soll = (1 if i == j else 0) ^ 1 ^ (1 if (i != j and (ai == aj or bi == bj)) else 0)
                if parb != soll:
                    okT = False
                r |= parb << j
            Pr.append(r)
        for i in range(len(Zl)):
            r = 0
            for j in range(len(Zl)):
                if (Pr[i] >> j) & 1:
                    r ^= Tr[j]
            if r != Tr[i]:
                okTTT = False
        if rang2(Tr) != (q - 1) ** 2:
            okR = False
    pruefe(T + "§6.1 M M^T = (q^2-2q) I + (q^2-2q+2) J - q D fuer %d Schichten" % len(formelbahnen), okM)
    pruefe(T + "§6.2 T T^T = I + J + D ueber F_2", okT)
    pruefe(T + "§6.2 T T^T T = T ueber F_2", okTTT)
    pruefe(T + "§6.2 Rang T = (q-1)^2 = %d" % ((q - 1) ** 2), okR)

    # §6.3 Tangentengraph: Kreise der Laenge 2p
    laengen = {}
    okG = True
    for S in formelbahnen:
        for u in vis:
            ls = [l for l in E.thru[u] if l in set(Zl)]
            bs = [w for w in S if (w >> u) & 1]
            adjL = {l: [j for j, w in enumerate(bs) if (mask[l] & w).bit_count() == 1] for l in ls}
            adjB = {j: [l for l in ls if (mask[l] & w).bit_count() == 1] for j, w in enumerate(bs)}
            if len(ls) != q or len(bs) != q or any(len(v) != 2 for v in adjL.values()) or any(len(v) != 2 for v in adjB.values()):
                okG = False
                continue
            seen = set()
            for l0 in ls:
                if l0 in seen:
                    continue
                ln, cur, prev = 0, l0, None
                while True:
                    seen.add(cur)
                    j = [j for j in adjL[cur] if j != prev][0]
                    nxt = [l for l in adjB[j] if l != cur][0]
                    ln += 2
                    prev, cur = j, nxt
                    if cur == l0:
                        break
                laengen[ln] = laengen.get(ln, 0) + 1
    pruefe(T + "§6.3 Tangentengraph 2-regulaer, alle Kreise Laenge 2p", okG and set(laengen) == {2 * p}, laengen)
    print("PG(2,%d): %.1f s" % (q, time.time() - t0))

lauf(5)
lauf(7)
lauf(3, 2, voll=False)
lauf(11, 1, voll=False)
print("pg: Fehler %d" % fehler)
sys.exit(1 if fehler else 0)
