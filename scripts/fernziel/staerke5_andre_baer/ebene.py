"""Spreizungen von GF(q)^2 ueber GF(p): regulaer, Andre, subregulaer.

Punkte (x, y) in GF(q)^2, Index x*q + y.  Komponente = Liste der q Punktindizes
eines GF(p)-Teilraums.  Klasse = Komponente mit ihren q Nebenklassen (Geraden).
"""
from gf import GF


def frob_pow(F, a, e):
    return F.pw(a, e)


def regulaer_komp(F):
    q = F.q
    kom = [('inf', [0 * q + y for y in range(q)])]
    for m in range(q):
        kom.append((('m', m), [x * q + F.mul[m][x] for x in range(q)]))
    return kom


def andre_komp(F, C, e=None):
    """Andre: Normklassen N(m) in C werden durch y = m x^e ersetzt (e = p)."""
    q = F.q
    e = e or F.p
    kom = [('inf', [y for y in range(q)])]
    for m in range(q):
        if m and F.norm(m) in C:
            kom.append((('b', m), [x * q + F.mul[m][F.pw(x, e)] for x in range(q)]))
        else:
            kom.append((('m', m), [x * q + F.mul[m][x] for x in range(q)]))
    return kom


def moebius(F, G, m):
    """Steigung m (oder None = unendlich) unter G = (a,b,c,d): (1,m) -> (a+bm, c+dm)."""
    a, b, c, d = G
    if m is None:
        u, v = b, d
    else:
        u, v = F.add[a][F.mul[b][m]], F.add[c][F.mul[d][m]]
    return None if u == 0 else F.mul[v][F.inv[u]]


def baer_regulus(F, G):
    """Regulus G(GF(p) u {inf}) als Steigungsmenge."""
    return [moebius(F, G, m) for m in F.sub_field] + [moebius(F, G, None)]


def subreg_komp(F, Gs):
    """Ersetze die (paarweise disjunkten) Reguli G_i(GF(p) u inf) durch die Gegenreguli
    lambda * G_i(GF(p)^2), lambda in GF(q)*/GF(p)*."""
    q, p = F.q, F.p
    ersetzt = set()
    for G in Gs:
        R = baer_regulus(F, G)
        assert len(set(R)) == p + 1
        assert not (ersetzt & set(R)), "Reguli nicht disjunkt"
        ersetzt |= set(R)
    kom = []
    if None not in ersetzt:
        kom.append(('inf', [y for y in range(q)]))
    for m in range(q):
        if m not in ersetzt:
            kom.append((('m', m), [x * q + F.mul[m][x] for x in range(q)]))
    # Vertreter von GF(q)*/GF(p)*
    reps, gesehen = [], set()
    for lam in range(1, q):
        if lam in gesehen:
            continue
        reps.append(lam)
        for t in F.sub_field[1:]:
            gesehen.add(F.mul[lam][t])
    for i, G in enumerate(Gs):
        a, b, c, d = G
        B = []
        for u in F.sub_field:
            for v in F.sub_field:
                B.append((F.add[F.mul[a][u]][F.mul[b][v]], F.add[F.mul[c][u]][F.mul[d][v]]))
        for lam in reps:
            kom.append((('B', i, lam), [F.mul[lam][x] * q + F.mul[lam][y] for (x, y) in B]))
    return kom


def pruefe_spreizung(F, kom):
    q = F.q
    assert len(kom) == q + 1, len(kom)
    gesehen = [0] * (q * q)
    for _, K in kom:
        assert len(set(K)) == q and 0 in K
        for P in K:
            gesehen[P] += 1
    assert gesehen[0] == q + 1 and all(g == 1 for g in gesehen[1:]), "keine Spreizung"
    # Teilraum ueber GF(p): abgeschlossen unter Addition
    for _, K in kom:
        S = set(K)
        for P in K[:4]:
            for Q in K:
                x = F.add[P // q][Q // q]; y = F.add[P % q][Q % q]
                assert x * q + y in S
    return True


def linien(F, kom):
    """lineof[j][P] = Index der Nebenklasse von Komponente j durch P (Ursprung -> 0)."""
    q = F.q
    lineof = []
    for _, K in kom:
        lo = [-1] * (q * q)
        idx = 0
        for P in range(q * q):
            if lo[P] >= 0:
                continue
            x0, y0 = P // q, P % q
            for Q in K:
                lo[F.add[x0][Q // q] * q + F.add[y0][Q % q]] = idx
            idx += 1
        assert idx == q and lo[0] == 0
        lineof.append(lo)
    return lineof


def kollineationen(F, kom):
    """Erzeugende der Fixgruppe des Ursprungs, soweit gefunden unter
    (x,y) -> (a x^f, b y^f) und Vertauschung; Rueckgabe: Permutationen der Klassen."""
    q = F.q
    pos = {}
    for j, (_, K) in enumerate(kom):
        for P in K:
            if P:
                pos[P] = j
    gens = []
    frobs = [1]
    e = F.p
    while e < q:
        frobs.append(e); e *= F.p
    for swap in (0, 1):
        for fe in frobs:
            for a in range(1, q):
                for b in range(1, q):
                    def abb(P):
                        x, y = P // q, P % q
                        if swap:
                            x, y = y, x
                        return F.mul[a][F.pw(x, fe)] * q + F.mul[b][F.pw(y, fe)]
                    perm = []
                    ok = True
                    for j, (_, K) in enumerate(kom):
                        bild = {pos[abb(P)] for P in K if P}
                        if len(bild) != 1:
                            ok = False
                            break
                        perm.append(bild.pop())
                    if ok:
                        gens.append(tuple(perm))
    return gens


def paarbahnen(nk, gens):
    vater = {}

    def finde(x):
        while vater.setdefault(x, x) != x:
            vater[x] = vater[vater[x]]
            x = vater[x]
        return x
    paare = [(a, b) for a in range(nk) for b in range(a + 1, nk)]
    for g in set(gens):
        for (a, b) in paare:
            c, d = sorted((g[a], g[b]))
            ra, rb = finde((a, b)), finde((c, d))
            if ra != rb:
                vater[ra] = rb
    bahnen = {}
    for pr in paare:
        bahnen.setdefault(finde(pr), []).append(pr)
    return sorted((min(v), len(v)) for v in bahnen.values())


def schreibe(F, kom, datei, paare):
    lineof = linien(F, kom)
    with open(datei, 'w') as f:
        f.write(f"{F.q} {len(kom)}\n")
        for lo in lineof:
            f.write(' '.join(map(str, lo)) + '\n')
        # Homothetie mit einem Erzeuger von GF(p)^* (Kern), als Punktpermutation
        g = next(a for a in F.sub_field[1:] if len({F.pw(a, k) for k in range(1, F.p)}) == F.p - 1)
        f.write(f"{F.p - 1}\n")
        f.write(' '.join(str(F.mul[g][P // F.q] * F.q + F.mul[g][P % F.q]) for P in range(F.q * F.q)) + '\n')
        f.write(f"{len(paare)}\n")
        for (a, b), n in paare:
            f.write(f"{a} {b} {n}\n")
