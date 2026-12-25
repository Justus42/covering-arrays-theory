"""Pruefung von Lemma L (duales Lokalkriterium) an Zufallsbeispielen.

Lemma L: Q planar homogen quadratisch, M additiv, L_w = B(., w).  Q + M ist hoechstens 2-zu-1 genau dann, wenn es
ein y0 gibt mit Q(w) + y0 in Bild(M - L_w) fuer alle w; y0 ist dann der Wert am Einzelpunkt.
Geprueft fuer Albert x^4 ueber GF(27), x^2 ueber GF(25) und Dickson GF(9)^2 (Tafeln wie wsuche.c): alle M = L_c
(beide Seiten wahr, y0 = -Q(c)), M = L_c + Stoerung vom Rang 1 und zufaellige M.  Seed 1."""
import random, itertools
random.seed(1)

def gf(p, n):
    # GF(p^n) per Polynombasis, irreduzibles Polynom durch Suche
    for c in itertools.product(range(p), repeat=n):
        poly = list(c) + [1]
        if poly[0] == 0: continue
        def mul(a, b, poly=poly):
            r = [0] * (2 * n)
            for i in range(n):
                for j in range(n): r[i + j] = (r[i + j] + a[i] * b[j]) % p
            for k in range(2 * n - 1, n - 1, -1):
                t = r[k]
                if t:
                    for i in range(n + 1): r[k - n + i] = (r[k - n + i] - t * poly[i]) % p
            return tuple(r[:n])
        x = tuple([0, 1] + [0] * (n - 2))
        def pw(a, e):
            r = tuple([1] + [0] * (n - 1))
            while e:
                if e & 1: r = mul(r, a)
                a = mul(a, a); e >>= 1
            return r
        if pw(x, p ** n) == x and all(pw(x, p ** k) != x for k in range(1, n) if n % k == 0):
            return mul, pw
    raise SystemExit

def vec(a, p, n): return tuple((a // p ** i) % p for i in range(n))
def num(v, p): return sum(c * p ** i for i, c in enumerate(v))

def tafel_koerper(p, n, k):
    mul, pw = gf(p, n); q = p ** n; pk = p ** k
    E = [vec(a, p, n) for a in range(q)]
    P = [pw(e, pk) for e in E]
    return [[num([(u + v) % p for u, v in zip(mul(P[x], E[y]), mul(E[x], P[y]))], p) for y in range(q)] for x in range(q)]

def tafel_dickson(p, m, s):
    mul, pw = gf(p, m); k = p ** m
    E = [vec(a, p, m) for a in range(k)]
    j = next(a for a in range(1, k) if pw(E[a], (k - 1) // 2) != tuple([1] + [0] * (m - 1)))
    T = []
    for x in range(k * k):
        a, b = E[x % k], E[x // k]; row = []
        for y in range(k * k):
            c, d = E[y % k], E[y // k]
            bd = mul(b, d)
            r1 = [(u + v) % p for u, v in zip(mul(a, c), mul(E[j], pw(bd, p ** s)))]
            r2 = [(u + v) % p for u, v in zip(mul(a, d), mul(b, c))]
            row.append(num(r1, p) + k * num(r2, p))
        T.append(row)
    return T

def pruefe(name, p, n, BT, proben):
    q = p ** n
    V = [vec(a, p, n) for a in range(q)]
    add = lambda a, b: num([(u + v) % p for u, v in zip(V[a], V[b])], p)
    sm = lambda c, a: num([(c * u) % p for u in V[a]], p)
    half = (p + 1) // 2
    Q = [sm(half, BT[x][x]) for x in range(q)]
    basis = [p ** i for i in range(n)]
    def M_aus(bilder):
        Mv = []
        for x in range(q):
            r = 0
            for i, c in enumerate(V[x]):
                for _ in range(c): r = add(r, bilder[i])
            Mv.append(r)
        return Mv
    def zwei_zu_eins(Mv):
        cnt = {}
        for x in range(q):
            v = add(Q[x], Mv[x]); cnt[v] = cnt.get(v, 0) + 1
        return max(cnt.values()) <= 2
    def bild(Mv, w):   # Bild von M - L_w als Menge
        return {add(Mv[x], sm(p - 1, BT[x][w])) for x in range(q)}
    def kriterium(Mv):
        kand = set(range(q))
        for w in range(q):
            im = bild(Mv, w)
            if len(im) == q: continue
            kand = {y for y in kand if add(Q[w], y) in im}
            if not kand: return False
        return True
    fehler = 0; wahr = 0
    tests = []
    for c in range(q): tests.append(("L_c", [BT[b][c] for b in basis]))
    for _ in range(proben):
        c = random.randrange(q); i = random.randrange(n); v = random.randrange(1, q)
        bild_ = [BT[b][c] for b in basis]; bild_[i] = add(bild_[i], v); tests.append(("L_c+Rang1", bild_))
        tests.append(("zufaellig", [random.randrange(q) for _ in range(n)]))
    for art, bilder in tests:
        Mv = M_aus(bilder)
        a, b = zwei_zu_eins(Mv), kriterium(Mv)
        if a != b: fehler += 1
        wahr += a
    print(f"{name}: {len(tests)} M geprueft, davon 2-zu-1 {wahr}, Abweichungen Lemma L {fehler}")
    return fehler

f = 0
f += pruefe("Albert x^4 ueber GF(27)", 3, 3, tafel_koerper(3, 3, 1), 150)
f += pruefe("Koerper x^2 ueber GF(25)", 5, 2, tafel_koerper(5, 2, 0), 100)
f += pruefe("Dickson GF(9)^2", 3, 4, tafel_dickson(3, 2, 1), 60)
print("Fehler", f)
