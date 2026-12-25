"""Tafel B(x,y) = f(x+y) - f(x) - f(y) fuer das Coulter-Matthews-DO-Polynom f = x^10 + s x^6 - x^2 ueber GF(3^n)
(n ungerade; planar nach Coulter-Matthews 1997, hier im Programm wsuche nachgeprueft).  Ausgabe: q*q Zahlen fuer
wsuche (Bauart tafel); Elemente als Zahlen mit Ziffern = Koordinaten zur Polynombasis.  Aufruf: cm_do_tafel.py n s"""
import sys, itertools
n, s = int(sys.argv[1]), int(sys.argv[2])
p = 3; q = p ** n
def irreduzibel():
    for c in itertools.product(range(p), repeat=n):
        poly = list(c) + [1]  # Koeffizienten c0..c_{n-1}, monisch
        if poly[0] == 0: continue
        # kein Faktor kleineren Grades: Pruefe x^(p^n) = x und ggT-Bedingung ueber Ordnung: einfach: Element x hat
        # minimales Polynom vom Grad n <=> x^(p^k) != x fuer k < n und x^(p^n) = x (n prim genuegt k=1)
        def mul(a, b):
            r = [0] * (2 * n)
            for i in range(n):
                for j in range(n): r[i + j] = (r[i + j] + a[i] * b[j]) % p
            for k in range(2 * n - 1, n - 1, -1):
                if r[k]:
                    t = r[k]
                    for i in range(n + 1): r[k - n + i] = (r[k - n + i] - t * poly[i]) % p
            return r[:n]
        x = [0] * n; x[1] = 1
        def potenz(a, e):
            r = [1] + [0] * (n - 1)
            while e:
                if e & 1: r = mul(r, a)
                a = mul(a, a); e >>= 1
            return r
        ok = potenz(x, p ** n) == x and all(potenz(x, p ** k) != x for k in range(1, n) if n % k == 0)
        if ok:
            return mul
    raise SystemExit("kein irreduzibles Polynom")
mul = irreduzibel()
def vec(a): return [(a // p ** i) % p for i in range(n)]
def num(v): return sum(c * p ** i for i, c in enumerate(v))
def potenz(a, e):
    r = [1] + [0] * (n - 1)
    while e:
        if e & 1: r = mul(r, a)
        a = mul(a, a); e >>= 1
    return r
F = []
for a in range(q):
    v = vec(a)
    t = [(x + s * y - z) % p for x, y, z in zip(potenz(v, 10), potenz(v, 6), potenz(v, 2))]
    F.append(num(t))
def add(a, b): return num([(x + y) % p for x, y in zip(vec(a), vec(b))])
def sub(a, b): return num([(x - y) % p for x, y in zip(vec(a), vec(b))])
V = [vec(a) for a in range(q)]
ADD = [[num([(x + y) % p for x, y in zip(V[a], V[b])]) for b in range(q)] for a in range(q)]
out = []
for x in range(q):
    row = []
    for y in range(q):
        row.append(sub(sub(F[ADD[x][y]], F[x]), F[y]))
    out.append(" ".join(map(str, row)))
print("\n".join(out))
