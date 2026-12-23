# Gegenlese STAERKE5-SCHICHT: eigene Koerperarithmetik und Ebenenbau (nur Standardbibliothek).
# Elemente von GF(p^h) sind Zahlen 0..q-1, Ziffern zur Basis p = Koeffizienten (niedrigster Grad zuerst).
import itertools

class GF:
    def __init__(self, p, h, modulus=None):
        """modulus: Liste der Koeffizienten c_0..c_{h-1} mit t^h = -(c_0 + c_1 t + ...) ... hier direkt:
        modulus = Koeffizienten a_0..a_h des normierten Polynoms a_0 + a_1 t + ... + t^h."""
        self.p, self.h, self.q = p, h, p ** h
        q = self.q
        if modulus is None:
            modulus = self._find_irreducible()
        assert len(modulus) == h + 1 and modulus[h] % p == 1
        self.modulus = [c % p for c in modulus]
        self.dig = [self._digits(a) for a in range(q)]
        self.add = [[self._undig([(x + y) % p for x, y in zip(self.dig[a], self.dig[b])]) for b in range(q)] for a in range(q)]
        self.neg = [self._undig([(-x) % p for x in self.dig[a]]) for a in range(q)]
        self.mul = [[0] * q for _ in range(q)]
        for a in range(q):
            for b in range(a, q):
                c = self._polymul(self.dig[a], self.dig[b])
                self.mul[a][b] = c
                self.mul[b][a] = c
        self.inv = [None] * q
        for a in range(1, q):
            for b in range(1, q):
                if self.mul[a][b] == 1:
                    self.inv[a] = b
                    break
            assert self.inv[a] is not None, "kein Koerper (Polynom reduzibel?)"

    def _digits(self, a):
        d = []
        for _ in range(self.h):
            d.append(a % self.p)
            a //= self.p
        return d

    def _undig(self, d):
        r = 0
        for x in reversed(d):
            r = r * self.p + x
        return r

    def _polymul(self, a, b):
        p, h = self.p, self.h
        r = [0] * (2 * h - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    r[i + j] = (r[i + j] + x * y) % p
        for k in range(2 * h - 2, h - 1, -1):
            c = r[k]
            if c:
                r[k] = 0
                for j in range(h):
                    r[k - h + j] = (r[k - h + j] - c * self.modulus[j]) % p
        return self._undig(r[:h])

    def _find_irreducible(self):
        p, h = self.p, self.h
        for low in itertools.product(range(p), repeat=h):
            m = list(low) + [1]
            if m[0] == 0:
                continue
            if self._irreducible(m):
                return m
        raise RuntimeError

    def _irreducible(self, m):
        # Probedivision durch alle normierten Polynome vom Grad 1..h//2
        p, h = self.p, self.h
        for d in range(1, h // 2 + 1):
            for low in itertools.product(range(p), repeat=d):
                g = list(low) + [1]
                r = m[:]
                for k in range(h, d - 1, -1):
                    c = r[k]
                    if c:
                        for j in range(d + 1):
                            r[k - d + j] = (r[k - d + j] - c * g[j]) % p
                if not any(r):
                    return False
        return True

    def sub(self, a, b):
        return self.add[a][self.neg[b]]

    def pw(self, a, n):
        r = 1
        while n:
            if n & 1:
                r = self.mul[r][a]
            a = self.mul[a][a]
            n >>= 1
        return r

    def field_check(self):
        """vollstaendige Pruefung fuer kleine q: Kommutativitaet, Assoziativitaet, Distributivitaet"""
        q, A, M = self.q, self.add, self.mul
        for a in range(q):
            for b in range(q):
                if M[a][b] != M[b][a]:
                    return False
                for c in range(q):
                    if M[M[a][b]][c] != M[a][M[b][c]]:
                        return False
                    if M[a][A[b][c]] != A[M[a][b]][M[a][c]]:
                        return False
        return True


class Ebene:
    """Ebene mit Punkten (x,y) -> x*q+y, (m) -> q^2+m, (oo) -> q^2+q und
    Geraden [m,t]: y = prod(m,x) + t  -> m*q+t ; [x=c] -> q^2+c ; l_oo -> q^2+q.
    plus(a,b) ist die Addition, prod(m,x) die Steigungsverknuepfung."""
    def __init__(self, q, plus, prod):
        self.q = q
        q2 = q * q
        self.n = q2 + q + 1
        self.OO = q2 + q
        self.LOO = q2 + q
        L = []
        for m in range(q):
            row = [prod(m, x) for x in range(q)]
            for t in range(q):
                L.append([x * q + plus[row[x]][t] for x in range(q)] + [q2 + m])
        for c in range(q):
            L.append([c * q + y for y in range(q)] + [q2 + q])
        L.append([q2 + m for m in range(q)] + [q2 + q])
        self.lines = L
        self.mask = [sum(1 << pt for pt in l) for l in L]
        self.thru = [[] for _ in range(self.n)]
        for i, l in enumerate(L):
            for pt in l:
                self.thru[pt].append(i)

    def P(self, x, y):
        return x * self.q + y

    def vert(self, c):
        return self.q * self.q + c

    def axiome(self):
        """vollstaendig: jede Gerade q+1 Punkte, jeder Punkt auf q+1 Geraden, je zwei Geraden genau ein
        gemeinsamer Punkt, je zwei Punkte genau eine gemeinsame Gerade. Legt join/meet-Tabellen an."""
        n, q = self.n, self.q
        ok = all(len(set(l)) == q + 1 for l in self.lines) and len(self.lines) == n
        ok = ok and all(len(t) == q + 1 for t in self.thru)
        join = [[-1] * n for _ in range(n)]
        for i, l in enumerate(self.lines):
            for a in l:
                ja = join[a]
                for b in l:
                    if a != b:
                        if ja[b] != -1:
                            ok = False
                        ja[b] = i
        for a in range(n):
            ja = join[a]
            for b in range(n):
                if a != b and ja[b] == -1:
                    ok = False
        meet = [[-1] * n for _ in range(n)]
        for pt in range(n):
            t = self.thru[pt]
            for i in t:
                mi = meet[i]
                for j in t:
                    if i != j:
                        if mi[j] != -1:
                            ok = False
                        mi[j] = pt
        for i in range(n):
            mi = meet[i]
            for j in range(n):
                if i != j and mi[j] == -1:
                    ok = False
        self.join, self.meet = join, meet
        return ok

    def desargues_verletzung(self, rng, versuche):
        """sucht zwei zentralperspektive Dreiecke, deren drei Seitenschnittpunkte nicht kollinear sind.
        Rueckgabe (Anzahl verletzter Konfigurationen, erste verletzte Konfiguration oder None, Anzahl gueltiger Versuche)."""
        n, join, meet = self.n, self.join, self.meet
        bad, first, valid = 0, None, 0
        for _ in range(versuche):
            O = rng.randrange(n)
            ls = rng.sample(self.thru[O], 3)
            pts = []
            for l in ls:
                cand = [x for x in self.lines[l] if x != O]
                pts.append(rng.sample(cand, 2))
            (A, A2), (B, B2), (C, C2) = pts
            ab, a2b2 = join[A][B], join[A2][B2]
            ac, a2c2 = join[A][C], join[A2][C2]
            bc, b2c2 = join[B][C], join[B2][C2]
            if ab == a2b2 or ac == a2c2 or bc == b2c2:
                continue
            X, Y, Zp = meet[ab][a2b2], meet[ac][a2c2], meet[bc][b2c2]
            if len({X, Y, Zp}) < 3:
                continue  # entartet
            valid += 1
            if join[X][Y] != join[X][Zp]:
                bad += 1
                if first is None:
                    first = (O, A, A2, B, B2, C, C2, X, Y, Zp)
        return bad, first, valid


def popcount(x):
    return bin(x).count("1")


def zentralkollineationen(E, V, achsen=None):
    """Alle Zentralkollineationen != 1 mit Zentrum V, direkt aus join/meet konstruiert und an ALLEN Geraden geprueft.
    Fuer jede Achse l: fester Punkt X ausserhalb l, X != V; jedes moegliche Bild X' auf VX.
    Rueckgabe: Liste (perm, achse)."""
    n, join, meet, lines, mask = E.n, E.join, E.meet, E.lines, E.mask
    lineset = {mk: i for i, mk in enumerate(mask)}
    res = []
    for ell in (range(n) if achsen is None else achsen):
        ml = mask[ell]
        X = next(pt for pt in range(n) if pt != V and not (ml >> pt) & 1)
        g = join[V][X]
        Y0 = next(pt for pt in range(n) if pt != V and not (ml >> pt) & 1 and not (mask[g] >> pt) & 1)
        for X2 in lines[g]:
            if X2 == V or X2 == X or (ml >> X2) & 1:
                continue
            Y02 = meet[join[meet[join[X][Y0]][ell]][X2]][join[V][Y0]]
            perm = [-1] * n
            def bild(Y):
                r = perm[Y]
                if r >= 0:
                    return r
                if Y == V or (ml >> Y) & 1:
                    r = Y
                elif not (mask[g] >> Y) & 1:
                    r = meet[join[meet[join[X][Y]][ell]][X2]][join[V][Y]]
                else:
                    r = meet[join[meet[join[Y0][Y]][ell]][Y02]][g]
                perm[Y] = r
                return r
            ok = True
            for l in lines:
                mk = 0
                for pt in l:
                    mk |= 1 << bild(pt)
                if mk not in lineset:
                    ok = False
                    break
            if ok and sorted(perm) == list(range(n)):
                res.append((perm, ell))
    return res
