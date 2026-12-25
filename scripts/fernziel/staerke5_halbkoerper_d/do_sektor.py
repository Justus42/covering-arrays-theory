#!/usr/bin/env python3
"""DO-Sektor an der Lage Typ I einer kommutativen Halbkoerperebene.

Zu docs/fernziel/STAERKE5_HALBKOERPER_D_OPUS.md, Teil 2 §3 (Lemma E, Rechnung A).

Lage Typ I: V = (oo) (Translationspunkt), a = [x=0], b = l_oo (Translationsgerade).
Sichtbare Geraden [x=c], c != 0. Boegen der Form = Graphen g: K* -> K, die mit V einen
q-Bogen bilden. DO-Boegen an der Scherungsfahne (V,b):
    g_{A,m,t}(x) = (x*A)*x + x*m + t,  A im mittleren Nukleus N_m, A != 0
(* = kommutativer Halbkoerper mit Eins, Kaplansky-Isotop des Praesemikoerpers).

Geprueft wird je Ebene:
  (1) Tafel: kommutativ, distributiv, nullteilerfrei; Eins; N_m.
  (2) Jedes g_{A,0,0} (A in N_m*) ist Graph eines Ovals mit Tangente l_oo in (oo)
      (also Bogen der Form, ueber a ergaenzbar durch (0,0)).
  (3) Durch jedes Punktepaar auf zwei sichtbaren Geraden gehen genau |N_m|-1 DO-Boegen
      (je A genau ein (m,t)), also n_2^DO = |N_m| - 1 gegen verlangte 3(q-1).
  (4) Je nicht kollinearem Tripel tau hoechstens ein DO-Bogen (Lemma E), gezaehlt fuer
      alle dritten Punkte zu festen Paaren und fuer Zufallstripel (Seed fest).
Nur Standardbibliothek. Deterministisch.
"""
import random
import sys
import time


# ---------- endliche Koerper GF(p^n), Elemente als ganze Zahlen (Ziffern zur Basis p) ----------

class GF:
    def __init__(self, p, n):
        self.p, self.n, self.q = p, n, p ** n
        q = self.q
        self.poly = self._primitives_polynom()
        # exp/log ueber x als Erzeuger
        self.exp = [0] * (2 * (q - 1))
        self.log = [None] * q
        e = 1  # Element "1"
        for i in range(q - 1):
            self.exp[i] = e
            self.log[e] = i
            e = self._mal_x(e)
        assert e == 1 and len(set(self.exp[:q - 1])) == q - 1
        for i in range(q - 1, 2 * (q - 1)):
            self.exp[i] = self.exp[i - (q - 1)]
        dig = [self._ziffern(a) for a in range(q)]
        self.addt = [[self._zahl([(u + v) % p for u, v in zip(dig[a], dig[b])]) for b in range(q)]
                     for a in range(q)]
        self.neg = [self._zahl([(-u) % p for u in dig[a]]) for a in range(q)]

    def _ziffern(self, a):
        d = []
        for _ in range(self.n):
            d.append(a % self.p)
            a //= self.p
        return d

    def _zahl(self, d):
        a = 0
        for c in reversed(d):
            a = a * self.p + c
        return a

    def _mal_x_mod(self, a, poly):
        p, n = self.p, self.n
        d = self._ziffern(a)
        top = d[-1]
        d = [0] + d[:-1]
        # x^n = -(poly[0] + poly[1] x + ... + poly[n-1] x^{n-1})
        for i in range(n):
            d[i] = (d[i] - top * poly[i]) % p
        return self._zahl(d)

    def _primitives_polynom(self):
        p, n, q = self.p, self.n, self.q
        for code in range(p ** n):
            poly = [(code // p ** i) % p for i in range(n)]  # monisch, Grad n
            if poly[0] == 0:
                continue
            e, k = 1, 0
            while True:
                e = self._mal_x_mod(e, poly)
                k += 1
                if e == 1:
                    break
                if k > q:
                    break
            if k == q - 1:
                return poly
        raise ValueError("kein primitives Polynom")

    def _mal_x(self, a):
        return self._mal_x_mod(a, self.poly)

    def add(self, a, b):
        return self.addt[a][b]

    def sub(self, a, b):
        return self.addt[a][self.neg[b]]

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]

    def pw(self, a, k):
        if a == 0:
            return 0 if k > 0 else 1
        return self.exp[(self.log[a] * k) % (self.q - 1)]


# ---------- Praesemikoerper ----------

def albert(p, n, k):
    """x o y = x^(p^k) y + x y^(p^k) ueber GF(p^n); k = 0 gibt 2xy (desarguessch)."""
    F = GF(p, n)
    q = F.q
    s = p ** k
    fr = [F.pw(a, s) for a in range(q)]
    tab = [[F.add(F.mul(fr[x], y), F.mul(x, fr[y])) for y in range(q)] for x in range(q)]
    return F.addt, F.neg, tab


def dickson81():
    """GF(9)^2, (a,b) o (c,d) = (ac + w (bd)^3, ad + bc), w Nichtquadrat; Element a + 9 b."""
    F = GF(3, 2)
    quad = {F.mul(a, a) for a in range(1, 9)}
    w = min(a for a in range(1, 9) if a not in quad)
    q = 81
    addt = [[F.add(x % 9, y % 9) + 9 * F.add(x // 9, y // 9) for y in range(q)] for x in range(q)]
    neg = [F.neg[x % 9] + 9 * F.neg[x // 9] for x in range(q)]
    tab = [[0] * q for _ in range(q)]
    for x in range(q):
        a, b = x % 9, x // 9
        for y in range(q):
            c, d = y % 9, y // 9
            u = F.add(F.mul(a, c), F.mul(w, F.pw(F.mul(b, d), 3)))
            v = F.add(F.mul(a, d), F.mul(b, c))
            tab[x][y] = u + 9 * v
    return addt, neg, tab


# ---------- Halbkoerper mit Eins, Nukleus, DO-Sektor ----------

class Halbkoerper:
    def __init__(self, name, addt, neg, pre):
        self.name = name
        q = len(addt)
        self.q, self.addt, self.neg = q, addt, neg
        self.fehler = 0
        # Praesemikoerper pruefen: kommutativ, nullteilerfrei (x o . bijektiv fuer x != 0)
        for x in range(q):
            for y in range(x + 1, q):
                if pre[x][y] != pre[y][x]:
                    self.fehler += 1
        for x in range(1, q):
            if len(set(pre[x])) != q:
                self.fehler += 1
        # Distributiv (Stichprobe ueber alle x, y und z aus einer festen Liste)
        rng = random.Random(7)
        for _ in range(2000):
            x, y, z = rng.randrange(q), rng.randrange(q), rng.randrange(q)
            if pre[x][addt[y][z]] != addt[pre[x][y]][pre[x][z]]:
                self.fehler += 1
        # Kaplansky: x * y = R_e^{-1}(x) o R_e^{-1}(y), e = 1 (Element mit Zahl 1)
        e = 1
        rinv = [0] * q
        for x in range(q):
            rinv[pre[x][e]] = x
        self.mul = [[pre[rinv[x]][rinv[y]] for y in range(q)] for x in range(q)]
        self.eins = pre[e][e]
        mul = self.mul
        for y in range(q):
            if mul[self.eins][y] != y:
                self.fehler += 1
        # Division: zu x != 0, y das m mit x * m = y
        self.div = [[0] * q for _ in range(q)]
        for x in range(1, q):
            row = mul[x]
            for m in range(q):
                self.div[x][row[m]] = m
        self.nm = self._mittlerer_nukleus()
        # Assoziativ? (dann desarguessch)
        self.assoziativ = len(self.nm) == q

    def sub(self, a, b):
        return self.addt[a][self.neg[b]]

    def _mittlerer_nukleus(self):
        q, mul = self.q, self.mul
        rng = random.Random(11)
        probe = [(rng.randrange(q), rng.randrange(q)) for _ in range(40)]
        kand = [c for c in range(q)
                if all(mul[mul[x][c]][y] == mul[x][mul[c][y]] for x, y in probe)]
        nm = []
        for c in kand:
            ok = True
            for x in range(q):
                mx = mul[x]
                xc = mx[c]
                mxc = mul[xc]
                for y in range(q):
                    if mxc[y] != mx[mul[c][y]]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                nm.append(c)
        return nm

    def g(self, A):
        """g_A(x) = (x*A)*x als Liste ueber alle x in K."""
        mul = self.mul
        return [mul[mul[x][A]][x] for x in range(self.q)]


def oval_graph(H, gl):
    """Ist {(x, gl[x]) : x in K} u {(oo)} ein Oval mit Tangente l_oo in (oo)?
    Gleichwertig: fuer jedes m ist x -> gl[x] - x*m hoechstens 2-zu-1."""
    q = H.q
    for m in range(q):
        z = [0] * q
        for x in range(q):
            v = H.sub(gl[x], H.mul[x][m])
            z[v] += 1
            if z[v] > 2:
                return False
    return True


def zaehle_tau(H, gA, pts):
    """Zahl der DO-Boegen durch die drei Punkte pts (x verschieden, != 0)."""
    (x1, y1), (x2, y2), (x3, y3) = pts
    mul, div = H.mul, H.div
    n = 0
    for A, ga in gA.items():
        z1 = H.sub(y1, ga[x1])
        z2 = H.sub(y2, ga[x2])
        z3 = H.sub(y3, ga[x3])
        m = div[H.sub(x2, x1)][H.sub(z2, z1)]
        if mul[H.sub(x3, x1)][m] == H.sub(z3, z1):
            n += 1
    return n


def kollinear(H, pts):
    (x1, y1), (x2, y2), (x3, y3) = pts
    m = H.div[H.sub(x2, x1)][H.sub(y2, y1)]
    return H.mul[H.sub(x3, x1)][m] == H.sub(y3, y1)


def pruefe(name, addt, neg, pre, seed):
    t0 = time.time()
    H = Halbkoerper(name, addt, neg, pre)
    q = H.q
    nm = H.nm
    nms = [A for A in nm if A != 0]
    gA = {A: H.g(A) for A in nms}
    fehler = H.fehler
    # (2) Ovale
    ov = sum(1 for A in nms if oval_graph(H, gA[A]))
    if ov != len(nms):
        fehler += len(nms) - ov
    # (3) je Paar genau |N_m|-1: fuer jedes A Gleichungssystem eindeutig loesbar, Bogen geht durch
    rng = random.Random(seed)
    paar_ok = 0
    for _ in range(200):
        x1, x2 = rng.sample(range(1, q), 2)
        y1, y2 = rng.randrange(q), rng.randrange(q)
        n = 0
        for A in nms:
            ga = gA[A]
            m = H.div[H.sub(x2, x1)][H.sub(H.sub(y2, ga[x2]), H.sub(y1, ga[x1]))]
            t = H.sub(H.sub(y1, ga[x1]), H.mul[x1][m])
            if (H.addt[H.addt[ga[x1]][H.mul[x1][m]]][t] == y1 and
                    H.addt[H.addt[ga[x2]][H.mul[x2][m]]][t] == y2):
                n += 1
        if n == len(nms):
            paar_ok += 1
        else:
            fehler += 1
    # (4) Tripel: alle dritten Punkte zu 3 festen Paaren, dazu 3000 Zufallstripel
    hist = {}
    nkoll = 0
    paare = [((1, 0), (2 if q > 3 else 1, 0))]
    for _ in range(2):
        x1, x2 = rng.sample(range(1, q), 2)
        paare.append(((x1, rng.randrange(q)), (x2, rng.randrange(q))))
    nt = 0
    for (u1, u2) in paare:
        for x3 in range(1, q):
            if x3 in (u1[0], u2[0]):
                continue
            for y3 in range(q):
                pts = (u1, u2, (x3, y3))
                if kollinear(H, pts):
                    nkoll += 1
                    continue
                c = zaehle_tau(H, gA, pts)
                hist[c] = hist.get(c, 0) + 1
                nt += 1
    for _ in range(3000):
        xs = rng.sample(range(1, q), 3)
        pts = tuple((x, rng.randrange(q)) for x in xs)
        if kollinear(H, pts):
            continue
        c = zaehle_tau(H, gA, pts)
        hist[c] = hist.get(c, 0) + 1
        nt += 1
    maxtau = max(hist)
    if maxtau > 1:
        fehler += 1
    # Erwartung fuer die festen Paare: genau (|N_m|-1)(q-3) Tripel mit einem Bogen je Paar
    dt = time.time() - t0
    print(f"{name}: q = {q}, |N_m| = {len(nm)}, assoziativ = {H.assoziativ}")
    print(f"  DO-Boegen an (V,b): (|N_m|-1) q^2 = {len(nms) * q * q}, alle {ov} Vertreter Ovale")
    print(f"  n_2^DO je Paar = {len(nms)} in {paar_ok}/200 Paaren; verlangt 3(q-1) = {3 * (q - 1)};"
          f" Fehlbetrag {3 * (q - 1) - len(nms)} Bahnen")
    print(f"  Tripel (nicht kollinear): {nt}, kollinear uebersprungen {nkoll};"
          f" Verteilung DO-Boegen je tau: {dict(sorted(hist.items()))}; max {maxtau}")
    print(f"  Fehler {fehler}   [{dt:.1f} s]", file=sys.stderr)
    print(f"  Fehler {fehler}")
    return fehler


def main():
    gesamt = 0
    faelle = [
        ("PG(2,27)  (2xy, desarguessch)", albert(3, 3, 0), 1),
        ("tw27      (Albert x^3y+xy^3)", albert(3, 3, 1), 2),
        ("Dickson81 (GF(9)^2)", dickson81(), 3),
        ("PG(2,125) (2xy, desarguessch)", albert(5, 3, 0), 4),
        ("Albert125 (x^5y+xy^5)", albert(5, 3, 1), 5),
        ("Albert243 (x^3y+xy^3)", albert(3, 5, 1), 6),
        ("Albert343 (x^7y+xy^7)", albert(7, 3, 1), 7),
    ]
    for name, (addt, neg, pre), seed in faelle:
        gesamt += pruefe(name, addt, neg, pre, seed)
    print(f"Gesamt Fehler {gesamt}")


if __name__ == "__main__":
    main()
