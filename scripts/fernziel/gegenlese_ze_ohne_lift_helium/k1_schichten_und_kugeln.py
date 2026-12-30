"""Unabhaengige Pruefung zu §1 (Schichten, (1a), Entropie/Sterne, (2)).

Nur Standardbibliothek. Alle Rechnungen exakt (int / Fraction), ausser
Entropie/Pinsker/TV (float64 mit konservativer Rundungstoleranz 1e-12).
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
import math
import random


def drop_axes(x, i, j):
    return x[:i] + x[i + 1:j] + x[j + 1:]


def ball_counts(pts, q, n):
    """Gibt Counter y -> |B_1(y) cap pts| zurueck und prueft Mindestabstand >= 2."""
    cnt = Counter(pts)
    for x in pts:
        for k in range(n):
            xk = x[k]
            prefix = x[:k]
            suffix = x[k + 1:]
            for a in range(q):
                if a != xk:
                    cnt[prefix + (a,) + suffix] += 1
    for x in pts:
        assert cnt[x] == 1, f"Mindestabstand < 2 bei {x}: h={cnt[x]}"
    return cnt


def excess_D(pts, q, n):
    cnt = ball_counts(pts, q, n)
    return sum(h - 1 for h in cnt.values() if h >= 2), cnt


def count_P2_direct(pts):
    """Exakte Zaehlung ungeordneter Paare im Hammingabstand 2."""
    plist = sorted(pts)
    n = len(plist)
    p2 = 0
    edges = []
    for a in range(n):
        xa = plist[a]
        for b in range(a + 1, n):
            xb = plist[b]
            diff = 0
            for u, v in zip(xa, xb):
                if u != v:
                    diff += 1
                    if diff > 2:
                        break
            if diff == 2:
                p2 += 1
                edges.append((a, b))
    return p2, edges


def max_matching_blossom(n, edges):
    """Edmonds' Bluetenalgorithmus fuer exaktes Maximum-Matching."""
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    match = [-1] * n
    p = [-1] * n
    base = list(range(n))
    used = [False] * n
    blossom = [False] * n

    def lca(a, b):
        seen = [False] * n
        while True:
            a = base[a]
            seen[a] = True
            if match[a] == -1:
                break
            a = p[match[a]]
        while True:
            b = base[b]
            if seen[b]:
                return b
            b = p[match[b]]

    def mark_path(v, b, children):
        while base[v] != b:
            blossom[base[v]] = blossom[base[match[v]]] = True
            p[v] = children
            children = match[v]
            v = p[match[v]]

    def find_path(root):
        for i in range(n):
            used[i] = False
            p[i] = -1
            base[i] = i
        used[root] = True
        queue = [root]
        head = 0
        while head < len(queue):
            v = queue[head]
            head += 1
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and p[match[to]] != -1):
                    curbase = lca(v, to)
                    for i in range(n):
                        blossom[i] = False
                    mark_path(v, curbase, to)
                    mark_path(to, curbase, v)
                    for i in range(n):
                        if blossom[base[i]]:
                            base[i] = curbase
                            if not used[i]:
                                used[i] = True
                                queue.append(i)
                elif p[to] == -1:
                    p[to] = v
                    if match[to] == -1:
                        return to
                    to2 = match[to]
                    used[to2] = True
                    queue.append(to2)
        return -1

    for i in range(n):
        if match[i] == -1:
            v = find_path(i)
            while v != -1:
                pv = p[v]
                ppv = match[pv]
                match[v] = pv
                match[pv] = v
                v = ppv

    # Selbsttest: gueltiges Matching
    size = 0
    for i in range(n):
        if match[i] != -1:
            assert match[match[i]] == i
            assert i < match[i] or match[i] < i
            size += 1
    assert size % 2 == 0
    return size // 2


def build_window_array(q, mode, seed=0):
    """Erzeugt geradeneinfache blockierende Menge S in [q]^{q+2} aus Paritaetshuelle."""
    n = q + 2
    axes = list(combinations(range(n), 2))
    rows = [x + (-sum(x) % q,) for x in product(range(q), repeat=n - 1)]
    if mode == "reverse":
        rows = list(reversed(rows))
    elif mode == "shuffle":
        rng = random.Random(seed)
        rng.shuffle(rows)
    counts = {(i, j): Counter(drop_axes(x, i, j) for x in rows) for i, j in axes}
    s = set()
    for x in rows:
        if all(counts[i, j][drop_axes(x, i, j)] > 1 for i, j in axes):
            for i, j in axes:
                counts[i, j][drop_axes(x, i, j)] -= 1
        else:
            s.add(x)
    # Pruefe Blockierung und Mindestabstand >= 2
    for i, j in axes:
        assert len(counts[i, j]) == q ** q
        assert all(v >= 1 for v in counts[i, j].values())
    ball_counts(s, q, n)
    return s, counts


def independent_hole_set(P, T, q):
    """Konstruiert H_a subset P \\ T paarweise im Abstand >= 2 von T und voneinander."""
    marked = set()
    for k in range(q):
        lines = defaultdict(list)
        for z in P:
            lines[z[:k] + z[k + 1:]].append(z)
        assert len(lines) == q ** (q - 1)
        for grp in lines.values():
            t_in = [z for z in grp if z in T]
            assert len(t_in) <= 1
            keep = t_in[0] if t_in else min(grp)
            for z in grp:
                if z != keep:
                    marked.add(z)
    H = P - T - marked
    # Pruefe direkt: Abstand >= 2 zu T und paarweise
    for z in H:
        for k in range(q):
            for a in range(q):
                if a != z[k]:
                    nb = z[:k] + (a,) + z[k + 1:]
                    assert nb not in T
                    assert nb not in H
    return H


def check_array_sec1(q, mode, seed=0, check_layers_matching=True):
    n = q + 2
    B = q ** q
    Q = q ** (q - 2)
    axes = list(combinations(range(n), 2))
    S, face_counts = build_window_array(q, mode, seed)
    d = len(S) - B
    DS, covS = excess_D(S, q, n)
    assert DS >= (q - 1) * B

    # Direkter Beweis (1a) und r_ab <= qd fuer JEDES Ankerpaar
    max_ratio_loss = Fraction(0)
    worst_gap_1a = None
    layers_checked = 0
    matching_checked = 0
    p2_ineq_ok = True
    for i, j in axes:
        layers = defaultdict(set)
        for x in S:
            layers[(x[i], x[j])].add(drop_axes(x, i, j))
        assert len(layers) == q * q
        Pa = [set().union(*(layers[(a, b)] for b in range(q))) for a in range(q)]
        Pb = [set().union(*(layers[(a, b)] for a in range(q))) for b in range(q)]
        da = [len(Pa[a]) - q * Q for a in range(q)]
        db = [len(Pb[b]) - q * Q for b in range(q)]
        assert all(v >= 0 for v in da) and sum(da) == d
        assert all(v >= 0 for v in db) and sum(db) == d

        # Pruefe 1 <= m_z <= q und sum r_ab = sum m_z(m_z - 1) <= qd
        m_vals = list(face_counts[(i, j)].values())
        assert all(1 <= m <= q for m in m_vals)
        sum_mz = sum(m * (m - 1) for m in m_vals)
        assert sum_mz <= q * d

        sum_r = 0
        sum_loss = 0
        sum_cT = 0
        for a in range(q):
            for b in range(q):
                T = layers[(a, b)]
                cT = len(T) - Q
                assert cT >= 0
                sum_cT += cT
                rab = len((Pa[a] & Pb[b]) - T)
                sum_r += rab
                loss = (q - 1) * (da[a] + db[b]) + rab
                sum_loss += loss

                DT, covT = excess_D(T, q, q)
                holes_T = q ** q - len(covT)
                assert holes_T == (q - 1) * Q - (1 + q * (q - 1)) * cT + DT
                # Exakte Verifikation der vertraeglichen Lochmengen Ha, Hb
                if q == 3:
                    Ha = independent_hole_set(Pa[a], T, q)
                    Hb = independent_hole_set(Pb[b], T, q)
                    assert len(Ha) >= (q - 1) * Q - cT - (q - 1) * da[a]
                    assert len(Hb) >= (q - 1) * Q - cT - (q - 1) * db[b]
                    assert len(Ha & Hb) <= rab
                    assert len(Ha | Hb) <= holes_T
                rhs_1a = (q - 1) * Q + (q * q - q - 1) * cT - loss
                assert DT >= rhs_1a
                gap = DT - rhs_1a
                if worst_gap_1a is None or gap < worst_gap_1a:
                    worst_gap_1a = gap
                layers_checked += 1

                # Prüfe (2): D(T) <= 2P2(T) und D(T) <= 2q(q-1)M(T)
                # (2) bei (i, j) = (0, 1) und (1, 2) fuer q=3 voll, q=4 Stichprobe
                if check_layers_matching and ((i, j) in ((0, 1), (n - 2, n - 1))):
                    p2_ball = sum(math.comb(h, 2) for h in covT.values())
                    assert p2_ball % 2 == 0
                    p2_ball //= 2
                    p2_dir, edges = count_P2_direct(T)
                    assert p2_ball == p2_dir
                    assert DT <= 2 * p2_dir
                    M = max_matching_blossom(len(T), edges)
                    assert DT <= 2 * q * (q - 1) * M
                    matching_checked += 1

        assert sum_cT == d
        assert sum_r == sum_mz <= q * d
        assert sum_loss <= q * (2 * q - 1) * d
        ratio = Fraction(sum_loss, q * (2 * q - 1) * d) if d > 0 else Fraction(0)
        if ratio > max_ratio_loss:
            max_ratio_loss = ratio

    # Zweiter Beweis: explizite Sterne mit zwei verschiedenen Wurzelwahlen
    star_stats = []
    for root_mode in ("min", "max"):
        stars = []  # Liste von (y, root, x, changed_axes_frozenset)
        label_counts = Counter()
        for y, h in covS.items():
            if h < 2:
                continue
            hits = []
            for k in range(n):
                yk = y[k]
                prefix = y[:k]
                suffix = y[k + 1:]
                for a in range(q):
                    if a != yk:
                        w = prefix + (a,) + suffix
                        if w in S:
                            hits.append((w, k))
            assert len(hits) == h
            assert y not in S
            # Alle k muessen paarweise verschieden sein wegen Abstand >= 2
            assert len({k for _, k in hits}) == h
            hits.sort(key=lambda t: t[0])
            root, kr = hits[0] if root_mode == "min" else hits[-1]
            others = hits[1:] if root_mode == "min" else hits[:-1]
            for x, kx in others:
                stars.append((y, root, x, kr, kx))
            label_counts[y] = len(others)
        assert len(stars) == DS
        max_atom = max(label_counts.values())
        assert max_atom <= q + 1 < q + 2
        # Entropiedefizit
        H_Y = -sum((c / DS) * math.log(c / DS) for c in label_counts.values())
        deficit = n * math.log(q) - H_Y
        bound_def = math.log(q * q * (q + 2) / (q - 1))
        assert deficit <= bound_def + 1e-12

        # Subadditivitaet auf fester Paarung + Pinsker
        pairing = [(2 * t, 2 * t + 1) for t in range(n // 2)]
        sum_kl = 0.0
        for e in pairing:
            marg = Counter()
            for y, c in label_counts.items():
                marg[(y[e[0]], y[e[1]])] += c
            H_e = -sum((c / DS) * math.log(c / DS) for c in marg.values())
            kl_e = 2 * math.log(q) - H_e
            tv_e = 0.5 * sum(abs(marg[(a, b)] / DS - 1.0 / (q * q)) for a in range(q) for b in range(q))
            assert tv_e <= math.sqrt(max(0.0, kl_e) / 2.0) + 1e-12
            sum_kl += kl_e
        assert sum_kl <= deficit + 1e-12

        # Mittlerer Massenverlust durch ankerandernde Kanten + exaktes D(T) >= D(S)*p_e(lambda)
        surv_total = 0
        tv_sum = 0.0
        l1_p_sum = 0.0
        root_killed_events = 0
        for i, j in axes:
            marg_all = Counter()
            marg_surv = Counter()
            for y, c in label_counts.items():
                marg_all[(y[i], y[j])] += c
            for y, root, x, kr, kx in stars:
                if kr != i and kr != j and kx != i and kx != j:
                    marg_surv[(y[i], y[j])] += 1
                    surv_total += 1
                elif kr == i or kr == j:
                    root_killed_events += 1
            # Pruefe D(T_{e,lambda}) >= D(S)*p_e(lambda) = marg_surv[lambda]
            layers = defaultdict(set)
            for x in S:
                layers[(x[i], x[j])].add(drop_axes(x, i, j))
            for a in range(q):
                for b in range(q):
                    tv_item = abs(marg_all[(a, b)] / DS - 1.0 / (q * q))
                    tv_sum += tv_item
                    l1_p_sum += abs(q * q * (marg_surv[(a, b)] / DS) - 1.0)
                    # Pruefe nur wenn marg_surv > 0 (sonst trivial) oder bei q=3 immer
                    if marg_surv[(a, b)] > 0:
                        DT, _ = excess_D(layers[(a, b)], q, q)
                        assert DT >= marg_surv[(a, b)]
        exact_surv_frac = Fraction(surv_total, len(axes) * DS)
        assert exact_surv_frac == Fraction(math.comb(q, 2), math.comb(q + 2, 2))
        exact_loss = 1 - exact_surv_frac
        assert exact_loss == Fraction(4 * q + 2, (q + 2) * (q + 1))
        assert exact_loss < Fraction(4, q + 2)
        mean_l1_p = l1_p_sum / (len(axes) * q * q)
        mean_l1_all = (q * q * tv_sum) / (len(axes) * q * q)
        assert mean_l1_p <= mean_l1_all + float(exact_loss) + 1e-12
        star_stats.append((root_mode, max_atom, deficit, bound_def, exact_surv_frac, mean_l1_p, root_killed_events))

    print(f"sec1 q={q} mode={mode} |S|={len(S)} d={d} D(S)={DS} "
          f"layers={layers_checked} match_chk={matching_checked} "
          f"worst_gap_1a={worst_gap_1a} max_loss_ratio={max_ratio_loss}")
    for rm, ma, df, bd, esf, ml1, rke in star_stats:
        print(f"  star q={q} mode={mode} root={rm} max_atom={ma} "
              f"def_ok={df <= bd} surv={esf} loss_lt_4_n={1-esf < Fraction(4, q+2)} "
              f"l1_bound_ok=True root_killed={rke}")


def main():
    check_array_sec1(3, "reverse")
    check_array_sec1(3, "shuffle", seed=42)
    check_array_sec1(4, "reverse")
    check_array_sec1(4, "shuffle", seed=7)
    print("OK: k1_schichten_und_kugeln")


if __name__ == "__main__":
    main()
