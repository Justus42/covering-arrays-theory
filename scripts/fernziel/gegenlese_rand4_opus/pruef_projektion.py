"""Gegenlese Rand 4 (Opus): spektrale Einzelschritte aus Nachtrag 403, §3.

Unabhaengige Implementierung (nur Standardbibliothek). Gerechnet wird auf dem
vollen Raum [q]^n, n = q + 2, ohne Quotientengeometrie. Alle Projektionen
P_I werden einzeln ueber den vollen Teilmengenbaum (2^n Blaetter) mit
ganzzahligen Liniensummen gebildet, nicht ueber eine Erzeugendenfunktion.

Geprueft wird:
  (a) h = q*sum_i E_i f - (n-1) f   (Kugeloperator), h direkt gezaehlt;
  (b) P_I g = (q(|I|-1)-1) P_I f fuer alle I != [n]   (Eigenwert);
  (c) q^2 sum_{r<n} (r-1)(r-2)/2 A_r
        = sum_F m_F(m_F-1) - (q-1)|S| - C(q+1,2)|S| d/B   (geradeneinfach);
  (d) sum_y C(h,2) = sum_F m_F(m_F-1) und D = (q-1)B + (q^2+q-1)d + #{h=0};
  (e) sum_i ||E_i p||^2 = 2||p||^2 und ||g||^2 = ||g-p||^2 + ||p||^2 + Rest;
  (f) min p, verglichen mit Astras Tabelle (Nachtrag 403, §5).
"""
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[3]


def read(path):
    return [tuple(map(int, l.split())) for l in (ROOT / path).read_text().splitlines()
            if l.strip() and not l.startswith("#")]


class Space:
    def __init__(self, q, n):
        self.q, self.n, self.V = q, n, q ** n
        self.stride = [q ** (n - 1 - k) for k in range(n)]
        # Basispunkte jeder Geraden in Richtung k (Koordinate k = 0).
        self.bases = []
        for k in range(n):
            st = self.stride[k]
            self.bases.append([x for x in range(self.V) if (x // st) % q == 0])

    def index(self, w):
        x = 0
        for a in w:
            x = x * self.q + a
        return x

    def linesum(self, f, k):
        q, st = self.q, self.stride[k]
        out = [0] * self.V
        for b in self.bases[k]:
            s = 0
            for a in range(q):
                s += f[b + a * st]
            for a in range(q):
                out[b + a * st] = s
        return out


def leaves(sp, f):
    """Liefert dict I(frozenset) -> q^n P_I f (ganzzahlig), per Tiefensuche."""
    q, n = sp.q, sp.n
    out = {}

    def rec(k, I, F):
        if k == n:
            out[frozenset(I)] = F
            return
        Ef = sp.linesum(F, k)                     # q E_k F
        rec(k + 1, I + [k], Ef)
        rec(k + 1, I, [q * a - b for a, b in zip(F, Ef)])  # q(1-E_k) F

    rec(0, [], f)
    return out


def analyse(name, q, rows, compare_minp=None, blocking=True):
    n = q + 2
    sp = Space(q, n)
    V, B = sp.V, q ** q
    S = {sp.index(w) for w in rows}
    assert len(S) == len(rows)
    f = [1 if x in S else 0 for x in range(V)]
    # h direkt: Woerter im abgeschlossenen Einheitsball.
    h = [0] * V
    for x in S:
        h[x] += 1
        for k in range(n):
            st = sp.stride[k]
            a = (x // st) % q
            for c in range(q):
                if c != a:
                    h[x + (c - a) * st] += 1
    # Geradeneinfach: kein Wort hat ein anderes im Abstand 1.
    assert all(h[x] == 1 for x in S), "nicht geradeneinfach"
    # (a) Kugeloperator.
    tot = [0] * V
    for k in range(n):
        Ek = sp.linesum(f, k)
        for x in range(V):
            tot[x] += Ek[x]
    assert all(tot[x] - (n - 1) * f[x] == h[x] for x in range(V))
    g = [a - 1 for a in h]
    Pf, Pg = leaves(sp, f), leaves(sp, g)
    full = frozenset(range(n))
    for I, F in Pf.items():
        if I == full:
            continue
        lam = q * (len(I) - 1) - 1
        assert Pg[I] == [lam * a for a in F], "Eigenwert"
    # A_r exakt.
    scale2 = q ** (2 * n)
    A = [Fraction(0)] * (n + 1)
    for I, F in Pf.items():
        A[len(I)] += Fraction(sum(a * a for a in F), scale2)
    # Flaechen.
    faces = {}
    for i in range(n):
        for j in range(i + 1, n):
            cnt = {}
            for w in rows:
                key = w[:i] + w[i + 1:j] + w[j + 1:]
                cnt[key] = cnt.get(key, 0) + 1
            faces[i, j] = cnt
    nfaces_tot = comb(n, 2) * q ** (n - 2)
    hits = sum(len(c) for c in faces.values())
    sum_mm = sum(m * (m - 1) for c in faces.values() for m in c.values())
    N = len(S)
    d = N - B
    lhs = q * q * sum(Fraction((r - 1) * (r - 2), 2) * A[r] for r in range(n))
    rhs = sum_mm - (q - 1) * N - Fraction(comb(q + 1, 2) * N * d, B)
    assert lhs == rhs, "A_r-Identitaet"
    # (d)
    assert sum(comb(a, 2) for a in h) == sum_mm
    holes = sum(1 for a in h if a == 0)
    D = sum(max(a - 1, 0) for a in h)
    assert D == (q - 1) * B + (q * q + q - 1) * d + holes
    # (e) p = sum_{|I|=2} P_I g, skaliert mit q^n.
    sc = q ** n
    p = [0] * V
    for I, F in Pg.items():
        if len(I) == 2:
            for x in range(V):
                p[x] += F[x]
    pp = sum(a * a for a in p)
    sum_Ep = 0
    for k in range(n):
        E = sp.linesum(p, k)          # q E_k p * q^n
        sum_Ep += sum(a * a for a in E)
    assert sum_Ep == 2 * q * q * pp, "sum ||E_i p||^2 = 2||p||^2"
    gsc = [sc * a for a in g]
    gp = sum((a - b) ** 2 for a, b in zip(gsc, p))
    gg = sum(a * a for a in gsc)
    assert gg == gp + pp   # Orthogonalitaet von p und g-p
    minp = Fraction(min(p), sc)
    blocked = hits == nfaces_tot
    h2 = sum(1 for a in h if a == 2)
    line = (f"{name}: q={q} |S|={N} d/Q={Fraction(d * q * q, B)} blockierend={blocked} "
            f"A_r-Identitaet ok, Eigenwerte ok, D ok | ||g-p||^2={Fraction(gp, sc*sc)} "
            f"||p||^2={Fraction(pp, sc*sc)} #(h=2)={h2} min p={minp}")
    if compare_minp is not None:
        assert minp == compare_minp, (minp, compare_minp)
        line += " (= Astra)"
    print(line)


def random_linesimple(q, n, size, seed):
    rnd = random.Random(seed)
    pts = list(product(range(q), repeat=n))
    rnd.shuffle(pts)
    S = []
    taken = set()
    for w in pts:
        if w in taken:
            continue
        S.append(w)
        taken.add(w)
        for k in range(n):
            for c in range(q):
                taken.add(w[:k] + (c,) + w[k + 1:])
        if len(S) == size:
            break
    return S


def main():
    if not __debug__:
        raise RuntimeError("ohne -O starten")
    for seed in range(3):
        analyse(f"zufaellig-q3-seed{seed}", 3, random_linesimple(3, 5, 40, seed))
    analyse("zufaellig-q4-seed0", 4, random_linesimple(4, 6, 300, 0))
    analyse("344", 4, read("scripts/fernziel/konstruktiv464/out/best_fam2_d3n0_B43_344.txt"),
            Fraction(-435, 512))
    analyse("352", 4, read("scripts/fernziel/konstruktiv464/out/best_fam1_fall2_B22_352.txt"),
            Fraction(-87, 128))
    analyse("4250", 5, read("results/phase7/CA_4250_5_7_5.txt"), Fraction(-336, 625))


if __name__ == "__main__":
    main()
