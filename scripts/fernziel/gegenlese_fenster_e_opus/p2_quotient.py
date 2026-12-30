"""P2: Korang-5-Lifts im Quotienten (§3, Satz 1).
Fuer Spalten v_1..v_q in F_q^5 (q prim) und W = U ∪ E:
  (4)  e_ij >= 0 auf allen q^3 Nebenklassen, Summe delta; Geradeneinfachheit
  P2   = q^(q-5)/2 * Sum_{i<j} Sum_z e(e+1); bei q = 5, 7 Abgleich mit der Brute-Force-Zaehlung (P1)
  (5)  je Basispaar (k,l): Sum_i u_i(u_i-1) <= H_3 delta^2, Sum_i w_i^2 <= H_3 delta^2,
       Sum_i s_i <= q N0 + N1 + sqrt(N1 H_3) delta, Sum_i t_i <= q N0 + sqrt(N1 H_3) delta
  (6)  K - m = Summe ueber die affine Ebene z + <pi v_k, pi v_l> ohne z; Inzidenzzahl je Differenz
       <= (q-3)(H_3-2) + (q-2)(H_4-3), auf der Normkurve <= 2(q-3)
  (L)  im Quotienten (s, t als Maxima ueber alle Geraden: obere Schranken)
  Satz 1: Kennzahlen mbar, sbar+tbar gegen 1 + sqrt(q H_3), rbar gegen H_4
Bei q = 5, 7 werden s, t, m, r aus dem Quotienten mit der Brute-Force-Rechnung aus P1 verglichen.
"""
import itertools
import math
import numpy as np
import schicht as S
from p1_lokal import analyse


class Lift:
    def __init__(self, cols, W, q):
        self.q, self.cols, self.W = q, [np.array(c, dtype=np.int64) for c in cols], W
        n = len(cols)
        assert n == q and S.rank_mod(cols, q) == 5
        self.delta = len(W) - q ** 3
        self.P = {}
        self.e = {}
        for i in range(n):  # Geradeneinfachheit
            P1 = S.annihilator([cols[i]], q)
            cnt = np.bincount(S.code(W @ P1.T % q, q), minlength=q ** 4)
            assert cnt.max() <= 1
        for i, j in itertools.combinations(range(n), 2):
            P = S.annihilator([cols[i], cols[j]], q)
            assert P.shape == (3, 5)
            cnt = np.bincount(S.code(W @ P.T % q, q), minlength=q ** 3)
            assert cnt.min() >= 1, "Blockierung"
            e = cnt - 1
            assert int(e.sum()) == self.delta
            self.P[i, j] = self.P[j, i] = P
            self.e[i, j] = self.e[j, i] = e
        self.H = S.H_values(cols, q)

    def pi(self, i, j, v):
        return (self.P[i, j] @ v) % self.q

    def P2(self):
        q = self.q
        tot = sum(int((e * (e + 1)).sum()) for (i, j), e in self.e.items() if i < j)
        return q ** (q - 5) * tot // 2, tot


def gerade_ids(d, q):
    """Fuer Richtung d != 0 in F_q^3: Geraden-ID jedes Punktes (Projektion mit Kern <d>)."""
    P = S.annihilator([list(map(int, d))], q, dim=3)
    pts = np.array(list(itertools.product(range(q), repeat=3)), dtype=np.int64)
    return S.code(pts @ P.T % q, q), P


def projektiv(d, q):
    d = [int(x) % q for x in d]
    piv = next(x for x in d if x)
    inv = pow(piv, q - 2, q)
    return tuple(x * inv % q for x in d)


def pruefe(name, L, brute=None):
    q, n, d, H = L.q, len(L.cols), L.delta, L.H
    P2, tot = L.P2()
    Q = q ** (q - 2)
    zeile = f"{name}: q={q} delta={d} H={H[1]},{H[2]},{H[3]},{H[4]} P2={P2} P2/Q={P2 / Q:.4f}"
    s, t, m, r = {}, {}, {}, {}
    # (5)
    for k, l in itertools.permutations(range(n), 2):
        e = L.e[k, l]
        pos = (e > 0).astype(np.int64)
        N0 = N1 = 0
        uu = ww = 0
        sum_s = sum_t = 0
        cache = {}
        for i in range(n):
            if i in (k, l):
                continue
            dv = L.pi(k, l, L.cols[i])
            if not dv.any():
                N0 += 1
                si = q if pos.any() else 0
                ti = min(q, (q - 1) * int(e.max()))
            else:
                N1 += 1
                R = projektiv(dv, q)
                if R not in cache:
                    ids, _ = gerade_ids(R, q)
                    cp = np.bincount(ids, weights=pos, minlength=q * q)
                    se = np.bincount(ids, weights=e, minlength=q * q)
                    me = np.zeros(q * q)
                    np.maximum.at(me, ids, e)
                    w = se - me
                    cache[R] = (int(cp.max()), int(w.max()))
                u, wv = cache[R]
                uu += u * (u - 1)
                ww += wv * wv
                si, ti = u, min(q, wv)
            s[i, k, l] = si  # s_{i;kl}
            t[i, k, l] = ti  # t_{i;kl}: Variationsachse i, Flaechenpaar (k,l), wie t_{j;ik} in §2
            sum_s += si
            sum_t += ti
        assert uu <= H[3] * d * d and ww <= H[3] * d * d
        assert sum_s <= q * N0 + N1 + math.sqrt(N1 * H[3]) * d + 1e-9
        assert sum_t <= q * N0 + math.sqrt(N1 * H[3]) * d + 1e-9
    # m, z, (6)
    inz_max = 0
    schranke6 = (q - 3) * (H[3] - 2) + (q - 2) * (H[4] - 3)
    for i, j in itertools.permutations(range(n), 2):
        e = L.e[i, j]
        if brute is not None:
            x = brute['X'][i, j]
            zv = sum(x[a] * L.cols[a] for a in range(n) if a not in (i, j)) % q
            z = L.pi(i, j, zv)
        else:
            zi = int(np.argmax(e))
            z = np.array([zi // (q * q), (zi // q) % q, zi % q], dtype=np.int64)
        zc = int(S.code(z[None, :], q)[0])
        m[i, j] = int(e[zc])
        assert m[i, j] == int(e.max())
        bild = {a: L.pi(i, j, L.cols[a]) for a in range(n) if a not in (i, j)}
        inz = {}
        for k, l in itertools.permutations(bild, 2):
            A, B = bild[k], bild[l]
            pl = np.array([(z + c * A + dd * B) % q for c in range(q) for dd in range(q)])
            K = int(e[S.code(pl, q)].sum())
            unabh = S.rank_mod([A, B], q) == 2
            if unabh:
                ys = set(int(c) for c in S.code(pl, q)) - {zc}
                assert K - m[i, j] == sum(int(e[y]) for y in ys)
                for y in ys:
                    if e[y] > 0:
                        inz[y] = inz.get(y, 0) + 1
            r[i, j, k, l] = min(q, K - m[i, j])
        if inz:
            inz_max = max(inz_max, max(inz.values()))
    assert inz_max <= schranke6
    if H[4] == 4:
        assert inz_max <= 2 * (q - 3)  # Astras Grenze fuer die Normkurve
    mean = lambda dct: sum(dct.values()) / len(dct)
    mb, sb, tb, rb = mean(m), mean(s), mean(t), mean(r)
    rhs = tb + rb + math.sqrt(q * q / (q - 3) + q * sb)
    assert mb <= rhs
    zeile += (f"\n  mbar={mb:.4f} sbar={sb:.4f} tbar={tb:.4f} rbar={rb:.4f} (L) rechts={rhs:.4f}"
              f"\n  (sbar+tbar)/(1+sqrt(qH3))={(sb + tb) / (1 + math.sqrt(q * H[3])):.4f} rbar/H4={rb / H[4]:.4f}"
              f" max Inzidenz (6)={inz_max} <= {schranke6}")
    if brute is not None:
        gleich = all(brute['m'][k] == m[k] for k in m) and all(brute['r'][k] == r[k] for k in r)
        s_ok = all(brute['s'][k] <= s[k] for k in s)
        t_ok = all(brute['t'][k] <= t[k] for k in t)
        s_eq = all(brute['s'][k] == s[k] for k in s)
        t_eq = all(brute['t'][k] == t[k] for k in t)
        assert gleich and s_ok and t_ok and brute['P2'] == P2
        zeile += (f"\n  Abgleich Brute-Force: P2, m, r gleich; s, t Quotient >= direkt "
                  f"(gleich: s {s_eq}, t {t_eq})")
    print(zeile)
    return dict(m=m, s=s, t=t, r=r, P2=P2, tot=tot)


def main():
    rng = np.random.default_rng(4411)
    import contextlib, io
    for q in (5, 7):
        cols = S.normkurve(q)
        W = S.W_familie(q, S.E_astra(q))
        with contextlib.redirect_stdout(io.StringIO()):
            b = analyse("", S.lift(cols, W, q))
        pruefe(f"Normkurve, E_Astra", Lift(cols, W, q), b)
    q = 7
    for name, cols in (("H_4=q-1", S.hyperebene_plus_eins(q)), ("H_3=q-2", S.dreierraum_plus_zwei(q))):
        W = S.W_familie(q, S.E_zufall(q, 2 * q, rng))
        with contextlib.redirect_stdout(io.StringIO()):
            b = analyse("", S.lift(cols, W, q))
        pruefe(f"{name}, E zufaellig |E|=2q", Lift(cols, W, q), b)
    for q in (11, 13):
        pruefe("Normkurve, E_Astra", Lift(S.normkurve(q), S.W_familie(q, S.E_astra(q)), q))
        pruefe("Normkurve, E zufaellig |E|=2q",
               Lift(S.normkurve(q), S.W_familie(q, S.E_zufall(q, 2 * q, rng)), q))
    q = 11
    pruefe("H_4=q-1, E zufaellig |E|=2q", Lift(S.hyperebene_plus_eins(q), S.W_familie(q, S.E_zufall(q, 2 * q, rng)), q))
    pruefe("H_3=q-2, E zufaellig |E|=2q", Lift(S.dreierraum_plus_zwei(q), S.W_familie(q, S.E_zufall(q, 2 * q, rng)), q))


if __name__ == "__main__":
    main()
