"""P1: lokale Ungleichung (L) aus §2 und ihre Bausteine (2), (3) direkt an Punktmengen T ⊂ [q]^q.
Keine Lift-Annahme.  Beispiele: Fermat-Schichten p = 5, 8 (Nicht-Lifts), Korang-5-Lifts q = 5, 7.
Geprueft wird jeweils fuer alle geordneten Achsentupel:
  (0) Blockierung und Mindestabstand 2,
  (a) Sum_b a_k(b) >= m_ij und |{Punkte der ik-Flaeche mit k != x_k}| >= a_k(b),
  (2) |U_k(b) ∩ U_h(b)| <= s_{i;kh} (mit den vollen Symbolmengen, also staerker),
  (3) a_k(b_l) >= m - t_{j;il} - r_{ij;kl} und K >= Sum_b max(a_k(b), a_l(b)),
  (C) A^2/q <= n q + Sum_{k != h} s_{i;kh} je (i,j,l),
  (L') m_ij <= t_{j;il} + mittel_k r + sqrt(q^2/n + q (n-1)/n mittel s) je (i,j,l),
  (L)  mbar <= tbar + rbar + sqrt(q^2/(q-3) + q sbar).
"""
import itertools
import math
import numpy as np
import schicht as S


def analyse(name, T):
    q = T.ndim
    ax = range(q)
    N1 = {i: T.sum(axis=i) for i in ax}
    assert max(int(v.max()) for v in N1.values()) <= 1, "Mindestabstand"
    N2 = {}
    for i, j in itertools.combinations(ax, 2):
        N2[i, j] = T.sum(axis=(i, j))
        assert N2[i, j].min() >= 1, "Blockierung"
    N4 = {c: T.sum(axis=c) for c in itertools.combinations(ax, 4)}
    rest = lambda *free: [a for a in ax if a not in free]
    face = lambda i, j: N2[min(i, j), max(i, j)]
    Q = q ** (q - 2)
    c_T = int(T.sum()) - Q
    P2 = sum(int((v * (v - 1) // 2).sum()) for v in N2.values())

    # s_{i;kl}, t_{j;ik}
    s, t = {}, {}
    for i, k, l in itertools.permutations(ax, 3):
        R = rest(min(k, l), max(k, l))
        pos = (face(k, l) >= 2).sum(axis=R.index(i))
        s[i, k, l] = int(pos.max())
    for j, i, k in itertools.permutations(ax, 3):
        R = rest(min(i, k), max(i, k))
        E = face(i, k) - 1
        tt = E.sum(axis=R.index(j)) - E.max(axis=R.index(j))
        t[j, i, k] = min(q, int(tt.max()))
    # m_ij, F, r
    m, X, r, Kd = {}, {}, {}, {}
    for i, j in itertools.permutations(ax, 2):
        E = face(i, j) - 1
        idx = np.unravel_index(int(np.argmax(E)), E.shape)
        m[i, j] = int(E[idx])
        X[i, j] = dict(zip(rest(min(i, j), max(i, j)), map(int, idx)))
    for i, j, k, l in itertools.permutations(ax, 4):
        c = tuple(sorted((i, j, k, l)))
        x = X[i, j]
        K = int(N4[c][tuple(x[a] for a in rest(*c))]) - q * q
        Kd[i, j, k, l] = K
        r[i, j, k, l] = min(q, K - m[i, j])

    # punktweise Pruefungen
    cnt = dict(a=0, zwei=0, drei=0, Kmax=0, C=0, Lp=0)
    n = q - 3
    for i, j in itertools.permutations(ax, 2):
        x = X[i, j]
        a, U = {}, {}
        for k in ax:
            if k in (i, j):
                continue
            for b in range(q):
                sl = [x.get(z, None) for z in ax]
                sl[i] = slice(None)
                sl[k] = slice(None)
                sl[j] = b
                F2 = T[tuple(sl)]  # Achsen (min(i,k), max(i,k))
                pts = np.argwhere(F2)
                if i > k:
                    pts = pts[:, ::-1]
                a[k, b] = len(pts) - 1
                U[k, b] = {int(al) for al, pv in pts if pv != x[k]}
                assert len(U[k, b]) >= a[k, b]
                cnt['a'] += 1
            assert sum(a[k, b] for b in range(q)) >= m[i, j]
        for b in range(q):
            for k, h in itertools.permutations([z for z in ax if z not in (i, j)], 2):
                assert len(U[k, b] & U[h, b]) <= s[i, k, h]
                cnt['zwei'] += 1
        for l in ax:
            if l in (i, j):
                continue
            bl = max(range(q), key=lambda b: a[l, b])
            ks = [k for k in ax if k not in (i, j, l)]
            for k in ks:
                assert a[k, bl] >= m[i, j] - t[j, i, l] - r[i, j, k, l]
                assert Kd[i, j, k, l] >= sum(max(a[k, b], a[l, b]) for b in range(q))
                cnt['drei'] += 1
                cnt['Kmax'] += 1
            A = sum(a[k, bl] for k in ks)
            Ss = sum(s[i, k, h] for k, h in itertools.permutations(ks, 2))
            assert A * A <= q * (n * q + Ss)
            cnt['C'] += 1
            mr = sum(r[i, j, k, l] for k in ks) / n
            ms = Ss / (n * (n - 1))
            assert m[i, j] <= t[j, i, l] + mr + math.sqrt(q * q / n + q * (n - 1) / n * ms) + 1e-9
            cnt['Lp'] += 1
    mean = lambda d: sum(d.values()) / len(d)
    mb, tb, rb, sb = mean(m), mean(t), mean(r), mean(s)
    rhs = tb + rb + math.sqrt(q * q / (q - 3) + q * sb)
    assert mb <= rhs
    print(f"{name}: q={q} |T|={int(T.sum())} c_T={c_T} P2={P2} (2P2 <= C(q,2)c_T(1+mbar): "
          f"{2 * P2 <= q * (q - 1) // 2 * c_T * (1 + mb)})")
    print(f"  mbar={mb:.4f} max m={max(m.values())} tbar={tb:.4f} rbar={rb:.4f} sbar={sb:.4f} "
          f"rechte Seite (L)={rhs:.4f}")
    print(f"  Pruefungen bestanden: a {cnt['a']}, (2) {cnt['zwei']}, (3) {cnt['drei']}, "
          f"K>=Summe max {cnt['Kmax']}, Cauchy {cnt['C']}, (L') {cnt['Lp']}")
    return dict(m=m, s=s, t=t, r=r, X=X, P2=P2)


def main():
    rng = np.random.default_rng(20261230)
    analyse("Fermat p=5", S.fermat(4))
    analyse("Fermat p=8", S.fermat(7))
    for q in (5, 7):
        analyse(f"Normkurve q={q}, W=U∪E_Astra", S.lift(S.normkurve(q), S.W_familie(q, S.E_astra(q)), q))
    analyse("Normkurve q=7, W=U∪E zufaellig, |E|=14",
            S.lift(S.normkurve(7), S.W_familie(7, S.E_zufall(7, 14, rng)), 7))
    analyse("H_4=q-1, q=7, W=U∪E_Astra",
            S.lift(S.hyperebene_plus_eins(7), S.W_familie(7, S.E_astra(7)), 7))
    analyse("H_3=q-2, q=7, W=U∪E zufaellig, |E|=14",
            S.lift(S.dreierraum_plus_zwei(7), S.W_familie(7, S.E_zufall(7, 14, rng)), 7))


if __name__ == "__main__":
    main()
