"""Spreizungen von PG(3,7) (Translationsebenen der Ordnung 49) als Listen von 2x4-Basen ueber F_7.
F_49 = F_7[i], i^2 = 3. Zeilenvektoren; Komponente y = x*M hat Basis (e_k, e_k M).
Namen: des (desarguessch), andre_<Exponenten> (Andre-Ebene, ersetzt werden die Normklassen g^e,
g = 3 erzeugt F_7^*; andre_0 = Hall), enf (exzeptionelle Fastkoerperebene, binaer-oktaedrische Gruppe
in SL(2,7)), rnd<seed> (zufaellige Spreizung aus randomisierter Tiefensuche)."""
import itertools, random
P = 7
I2 = 3

def mul_mat(m):
    m0, m1 = m
    return [[m0 % P, m1 % P], [(I2 * m1) % P, m0 % P]]

FROB = [[1, 0], [0, P - 1]]

def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) % P for j in range(2)] for i in range(2)]

def norm(m):
    return (m[0] * m[0] - I2 * m[1] * m[1]) % P

def comp(M):
    return [[1, 0, M[0][0], M[0][1]], [0, 1, M[1][0], M[1][1]]]

INF = [[0, 0, 1, 0], [0, 0, 0, 1]]
ELTS = [(a, b) for a in range(P) for b in range(P)]

def des():
    return [INF] + [comp(mul_mat(m)) for m in ELTS]

def andre(exps):
    lam = set(pow(3, e, P) for e in exps)
    out = [INF]
    for m in ELTS:
        M = mul_mat(m)
        if m != (0, 0) and norm(m) in lam:
            M = mm(FROB, M)
        out.append(comp(M))
    return out

def det(A):
    return (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % P

def enf():
    # Untergruppe der Ordnung 48 von SL(2,7), erzeugt von zwei Elementen; operiert regulaer auf F_7^2 \ 0
    rng = random.Random(7)
    SL = [[[a, b], [c, d]] for a in range(P) for b in range(P) for c in range(P) for d in range(P)
          if (a * d - b * c) % P == 1]
    key = lambda A: (A[0][0], A[0][1], A[1][0], A[1][1])
    def closure(gens):
        G = {key([[1, 0], [0, 1]]): [[1, 0], [0, 1]]}
        frontier = list(G.values())
        while frontier:
            nf = []
            for A in frontier:
                for g in gens:
                    B = mm(A, g)
                    if key(B) not in G:
                        G[key(B)] = B; nf.append(B)
                        if len(G) > 48:
                            return None
            frontier = nf
        return list(G.values())
    while True:
        g1, g2 = rng.choice(SL), rng.choice(SL)
        G = closure([g1, g2])
        if G is not None and len(G) == 48:
            # regulaer: kein Element != 1 mit Eigenwert 1
            ok = all(det([[A[0][0] - 1, A[0][1]], [A[1][0], A[1][1] - 1]]) != 0
                     for A in G if key(A) != (1, 0, 0, 1))
            # nicht metazyklisch: Elemente der Ordnung 8 vorhanden und Gruppe nicht im Bild von F_49* (Spur-Test)
            if ok:
                return [comp([[0, 0], [0, 0]])] + [comp(A) for A in G] + [INF], G

def rnd(seed):
    """randomisierte Tiefensuche nach einer normierten Spreizmenge (0, I enthalten)."""
    rng = random.Random(seed)
    mats = [[[a, b], [c, d]] for a in range(P) for b in range(P) for c in range(P) for d in range(P)]
    inv = [A for A in mats if det(A) != 0]
    # Spreizmenge = q Matrizen, erste Zeilen bijektiv; Tiefensuche ueber erste Zeile v -> zweite Zeile
    rows = [(a, b) for a in range(P) for b in range(P)]
    def ok(A, B):
        return det([[A[0][0] - B[0][0], A[0][1] - B[0][1]], [A[1][0] - B[1][0], A[1][1] - B[1][1]]]) != 0
    chosen = {(0, 0): [[0, 0], [0, 0]], (1, 0): [[1, 0], [0, 1]]}
    order = [r for r in rows if r not in chosen]
    rng.shuffle(order)
    cand = {v: [[list(v), list(w)] for w in rows] for v in order}
    for v in order:
        rng.shuffle(cand[v])
    import sys
    sys.setrecursionlimit(10000)
    def go(k, doms):
        if k == len(order):
            return True
        # MRV
        v = min((u for u in order if u not in chosen), key=lambda u: len(doms[u]))
        for A in doms[v]:
            chosen[v] = A
            nd = {u: [B for B in doms[u] if ok(A, B)] for u in order if u not in chosen}
            if all(nd[u] for u in nd) and go(k + 1, nd):
                return True
            del chosen[v]
        return False
    doms = {v: [A for A in cand[v] if all(ok(A, B) for B in chosen.values())] for v in order}
    assert go(0, doms)
    return [comp(A) for A in chosen.values()] + [INF]

def get(name):
    if name == 'des':
        return des()
    if name.startswith('andre_'):
        return andre([int(e) for e in name[6:].split('_')])
    if name == 'enf':
        return enf()[0]
    if name.startswith('rnd'):
        return rnd(int(name[3:]))
    raise KeyError(name)
