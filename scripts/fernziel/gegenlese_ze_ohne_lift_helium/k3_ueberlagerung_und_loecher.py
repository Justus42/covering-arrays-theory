"""Unabhaengige Pruefung zu §4 (Rundung, Loecher/Caro-Wei, Satz (5)).

Nur Standardbibliothek. Alle Schranken exakt (int / Fraction), ausser
Rundungs-Logarithmus (float64).
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
import math


def drop_axes(x, i, j):
    return x[:i] + x[i + 1:j] + x[j + 1:]


def core_words(q):
    out = set()
    for x in product(range(q), repeat=q - 2):
        s = sum(x) % q
        m = sum(k * a for k, a in enumerate(x)) % q
        xq1 = ((q - 2) * s - m) % q
        xq2 = (-s - xq1) % q
        out.add(x + (xq2, xq1))
    assert len(out) == q ** (q - 2)
    return out


def parity_box_words(q, m):
    out = set()
    for x in product(range(m), repeat=q - 1):
        a = (-sum(x)) % q
        if a < m:
            out.add(x + (a,))
    return out


def ball_counts(pts, q, n):
    cnt = Counter(pts)
    for x in pts:
        for k in range(n):
            xk = x[k]
            pre, suf = x[:k], x[k + 1:]
            for a in range(q):
                if a != xk:
                    cnt[pre + (a,) + suf] += 1
    for x in pts:
        assert cnt[x] == 1
    return cnt


def check_holes_and_carowei(name, T, q):
    """Prueft (k_G-1)_+ <= sum_{y in G} (h_T(y)-1)_+, sum <= q*D(T), Caro-Wei."""
    Q = q ** (q - 2)
    cT = len(T) - Q
    cov = ball_counts(T, q, q)
    DT = sum(h - 1 for h in cov.values() if h >= 2)
    all_space = set(product(range(q), repeat=q))
    H = all_space - set(cov.keys())
    assert len(H) == q ** q - (1 + q * (q - 1)) * len(T) + DT

    sum_k_minus1 = 0
    sum_choose2 = 0
    deg = Counter()
    for i in range(q):
        for base in product(range(q), repeat=q - 1):
            G = [base[:i] + (a,) + base[i:] for a in range(q)]
            in_T = any(y in T for y in G)
            in_H = [y for y in G if y in H]
            kG = len(in_H)
            if in_T:
                assert kG == 0
            else:
                sum_h = sum(cov[y] for y in G)
                assert sum_h >= q - 1
                sum_ex = sum(max(0, cov[y] - 1) for y in G)
                assert max(0, kG - 1) <= sum_ex
            sum_k_minus1 += max(0, kG - 1)
            sum_choose2 += math.comb(kG, 2)
            for u in in_H:
                deg[u] += kG - 1

    assert sum_k_minus1 <= q * DT
    # Pruefe exakte Caro-Wei-Ungleichung
    cw_lhs = sum(Fraction(1, 1 + deg[u]) for u in H)
    cw_rhs = Fraction(len(H) * len(H), len(H) + 2 * sum_choose2)
    assert cw_lhs >= cw_rhs
    print(f"sec4 holes {name}: q={q} |T|={len(T)} D={DT} |H|={len(H)} "
          f"excess={sum_k_minus1}<={q*DT} edges={sum_choose2} "
          f"cw={float(cw_lhs):.2f}>={float(cw_rhs):.2f}")


def round_box_balanced(q, beta, K):
    """Balanced rounding: ceil(q*alpha), dann jede Koordinate hoechstens einmal abrunden."""
    target = Fraction(K, beta) / (q ** 3)
    target_f = float(target)
    alpha = target_f ** (1.0 / q)
    m = [min(q, math.ceil(q * alpha)) for _ in range(q)]
    # Falls Rundung nach oben minimal unter Ziel lag (float), pruefe exakt
    while math.prod(Fraction(mi, q) for mi in m) < target:
        idx = m.index(min(m))
        m[idx] += 1
    p = math.prod(Fraction(mi, q) for mi in m)
    assert p >= target
    # Runde Koordinaten in Reihenfolge (jede hoechstens einmal) ab
    for i in range(q):
        if m[i] <= 1:
            continue
        cand = p * Fraction(m[i] - 1, m[i])
        if cand >= target:
            p = cand
            m[i] -= 1
    assert p >= target
    # Pruefe dass alle m_i innerhalb von 1 liegen (q - m_i = 3 log q + O_{K,beta}(1))
    assert max(m) - min(m) <= 1
    ratio = float(p / target)
    drift = (q - min(m)) - 3.0 * math.log(q)
    return m, ratio, drift


def round_box_naive_bug_demo(q, beta, K):
    """Demonstriert, dass wiederholtes Abrunden derselben Koordinate q-m_0 sprengt."""
    target = Fraction(K, beta) / (q ** 3)
    alpha = float(target) ** (1.0 / q)
    m = [math.ceil(q * alpha) for _ in range(q)]
    p = math.prod(Fraction(mi, q) for mi in m)
    while m[0] > 1 and p * Fraction(m[0] - 1, m[0]) >= target:
        p = p * Fraction(m[0] - 1, m[0])
        m[0] -= 1
    return q - m[0], 3.0 * math.log(q)


def check_q5_satz5():
    """Testet Satz (5) direkt an q=5 (T0 + R aus Box {0,1,2}^5)."""
    q, m = 5, 3
    Q = q ** (q - 2)
    T0 = core_words(q)
    U = parity_box_words(q, q) - T0
    assert len(U) == (q - 1) * Q
    R = parity_box_words(q, m) - T0
    s = len(R)
    T_prime = T0 | R
    # Pruefe (i) und (ii)
    cov0 = ball_counts(T0, q, q)
    covP = ball_counts(T_prime, q, q)
    D0 = sum(h - 1 for h in cov0.values() if h >= 2)
    DP = sum(h - 1 for h in covP.values() if h >= 2)
    assert D0 == 0
    assert DP <= D0 + (1 + q * (q - 1)) * s

    # Cauchy-Untergrenze fuer P2(R)
    J = math.comb(q, 2)
    F_ij = m ** (q - 2)
    p2_R_direct = 0
    for i, j in combinations(range(q), 2):
        faces = Counter(drop_axes(x, i, j) for x in R)
        assert len(faces) <= F_ij
        p2_R_direct += sum(math.comb(v, 2) for v in faces.values())
    cauchy_lb = J * Fraction(s, 2) * (Fraction(s, F_ij) - 1)
    assert p2_R_direct >= cauchy_lb
    p2_T_prime = sum(math.comb(h, 2) for h in covP.values()) // 2
    assert p2_T_prime >= p2_R_direct
    print(f"sec4 satz5 q=5 m=3: |R|={s} F_ij={F_ij} P2(R)={p2_R_direct}>={float(cauchy_lb):.2f} "
          f"P2(T')={p2_T_prime} D(T')={DP}<={(1+q*(q-1))*s}")


def check_q7_full_layer():
    """Unabhaengige volle Pruefung der expliziten Schicht q=7, m=4 (18 739 Woerter)."""
    q, m = 7, 4
    Q = q ** (q - 2)
    T0 = core_words(q)
    R = parity_box_words(q, m) - T0
    T = T0 | R
    assert len(T0) == Q and len(R) == 1932 and len(T) == Q + 1932
    # (i) Mindestabstand >= 2: Summe mod q == 0 erzwingt Abstand >= 2
    for x in T:
        assert sum(x) % q == 0
    # (ii) Blockierung und direkte P2-Zaehlung ueber alle Flaechen
    p2_dir = 0
    adj = defaultdict(list)  # bipartit: R -> T0
    for i, j in combinations(range(q), 2):
        faces = defaultdict(list)
        for x in T:
            faces[drop_axes(x, i, j)].append(x)
        assert len(faces) == Q
        for grp in faces.values():
            p2_dir += math.comb(len(grp), 2)
            base_in = [x for x in grp if x in T0]
            assert len(base_in) == 1
            b = base_in[0]
            for x in grp:
                if x != b:
                    adj[x].append(b)
    assert p2_dir == 68964
    assert 4 * p2_dir >= q * Q
    assert len(R) * q * q <= 8 * Q  # C = 4

    # Exaktes Maximum-Matching via bipartitem Hopcroft-Karp (jede Kante trifft R => M <= |R|)
    pair_u = {}
    pair_v = {}
    from collections import deque

    def bfs():
        dist = {}
        dq = deque()
        for u in R:
            if u not in pair_u:
                dist[u] = 0
                dq.append(u)
        found = False
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                u2 = pair_v.get(v)
                if u2 is None:
                    found = True
                elif u2 not in dist:
                    dist[u2] = dist[u] + 1
                    dq.append(u2)
        return found, dist

    def dfs(u, dist):
        for v in adj[u]:
            u2 = pair_v.get(v)
            if u2 is None or (dist.get(u2) == dist[u] + 1 and dfs(u2, dist)):
                pair_u[u] = v
                pair_v[v] = u
                return True
        dist[u] = -1
        return False

    while True:
        ok, dist = bfs()
        if not ok:
            break
        for u in R:
            if u not in pair_u:
                dfs(u, dist)
    M = len(pair_u)
    assert M == len(R) == 1932
    assert 2 * q * M >= Q  # (iv) gilt bei q=7 endlich!
    # Jede Kante des Matchings hat Abstand 2 und verbindet R mit T0
    for u, v in pair_u.items():
        assert u in R and v in T0
        assert sum(a != b for a, b in zip(u, v)) == 2
    print(f"sec4/7 q=7 m=4 full: |T|={len(T)} c={len(R)} P2={p2_dir} M={M} (iv)_holds={2*q*M >= Q}")


def main():
    T0 = core_words(5)
    check_holes_and_carowei("q5_core", T0, 5)
    check_holes_and_carowei("q5_box_m3", T0 | parity_box_words(5, 3), 5)
    star = (T0 - {(0,) * 5}) | {tuple(int(j == i) for j in range(5)) for i in range(4)}
    check_holes_and_carowei("q5_star", star, 5)
    # Zweiter Austauschtest: zwei getrennte Punkte durch je zwei Achsennachbarn ersetzen
    p0 = (0, 0, 0, 0, 0)
    p1 = (1, 1, 1, 1, 1)  # in T0, da sum=0 und sum i*1 = 10 = 0 mod 5
    assert p0 in T0 and p1 in T0
    star2 = (T0 - {p0, p1}) | {
        tuple(int(j == i) for j in range(5)) for i in range(4)
    } | {
        tuple(1 + int(j == i) for j in range(5)) for i in range(4)
    }
    for i, j in combinations(range(5), 2):
        assert len({drop_axes(x, i, j) for x in star2}) == 125
    check_holes_and_carowei("q5_star2", star2, 5)

    # Rundungstest
    for beta, K in [(Fraction(3, 4), 2), (Fraction(1, 4), 5)]:
        drifts = []
        for q in (13, 17, 50, 200):
            m_vec, ratio, drift = round_box_balanced(q, beta, K)
            assert ratio >= 1.0 and ratio <= 1.0 + 2.0 / min(m_vec)
            drifts.append(round(drift, 3))
        print(f"sec4 rounding beta={beta} K={K}: max_drift_range=({min(drifts)}, {max(drifts)})")

    qm0, target_log = round_box_naive_bug_demo(200, Fraction(3, 4), 2)
    assert qm0 > 4 * target_log
    print(f"sec4 rounding naive_demo q=200: q-m0={qm0} vs 3logq={target_log:.2f} (naive exceeds)")

    check_q5_satz5()
    check_q7_full_layer()
    print("OK: k3_ueberlagerung_und_loecher")


if __name__ == "__main__":
    main()
