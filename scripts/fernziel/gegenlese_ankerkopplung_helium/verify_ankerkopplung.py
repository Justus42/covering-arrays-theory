"""Unabhaengige Fremdgegenlese (Helium) zu Opus' Lemma Z: Ankerkopplung und Wuerfelhierarchie.

Reine Standardbibliothek, komplett unabhaengig von scripts/fernziel/lemma_z_ankerkopplung/.
Keine Zeitausgaben in referenz.txt.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb
import os
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


# ------------------------------------------------------------------ Grundfunktionen
def remove_axis(w, a):
    return w[:a] + w[a + 1:]


def remove_two(w, i, j):
    if i > j:
        i, j = j, i
    return w[:i] + w[i + 1:j] + w[j + 1:]


def insert_two(rest, i, vi, j, vj):
    if i > j:
        i, j, vi, vj = j, i, vj, vi
    arr = list(rest)
    arr.insert(i, vi)
    arr.insert(j, vj)
    return tuple(arr)


def check_valid(words, q, n):
    """Prueft Duplikatfreiheit, Geradeneinfachheit (d>=2) und 2-Flaechen-Blockierung."""
    ws = set(words)
    assert len(ws) == len(words), "Duplikatwort gefunden"
    for a in range(n):
        seen = set()
        for w in words:
            assert all(0 <= c < q for c in w), "Symbol ausserhalb [q]"
            key = remove_axis(w, a)
            assert key not in seen, f"Zwei Woerter auf derselben Gerade (Achse {a})"
            seen.add(key)
    for i, j in combinations(range(n), 2):
        seen = {remove_two(w, i, j) for w in words}
        assert len(seen) == q ** (n - 2), f"Leere 2-Flaeche bei ({i},{j})"
    return ws


def face_counts(words, n):
    fc = {}
    for i, j in combinations(range(n), 2):
        fc[(i, j)] = Counter(remove_two(w, i, j) for w in words)
    return fc


def hit_dirs(words, q, n):
    """Fuer jedes y nicht in words: Tupel der Trefferrichtungen."""
    ws = set(words)
    line_sets = [set(remove_axis(w, a) for w in words) for a in range(n)]
    dirs = {}
    for y in product(range(q), repeat=n):
        if y in ws:
            continue
        ds = tuple(a for a in range(n) if remove_axis(y, a) in line_sets[a])
        if ds:
            dirs[y] = ds
    return dirs


def calc_D_from_dirs(dirs):
    return sum(len(ds) - 1 for ds in dirs.values() if len(ds) >= 2)


def calc_D_brute(words, q, n):
    """Direkte Hamming-Kugel-Zaehlung ohne Linienmengen (nur fuer kleine q, r)."""
    ws = set(words)
    D = 0
    for y in product(range(q), repeat=n):
        if y in ws:
            continue
        h = 0
        for a in range(n):
            ya = y[a]
            for t in range(q):
                if t != ya and (y[:a] + (t,) + y[a + 1:]) in ws:
                    h += 1
        if h >= 2:
            D += h - 1
    return D


def calc_L_and_N(words, fc, n, q, athr, bthr):
    L = 0
    N = 0
    for x in words:
        ex = {}
        for i, j in combinations(range(n), 2):
            val = fc[(i, j)][remove_two(x, i, j)] - 1
            ex[(i, j)] = val
            ex[(j, i)] = val
        for i in range(n):
            ni = sum(1 for j in range(n) if j != i and ex[(i, j)] >= 1)
            wi = sum(ex[(i, j)] for j in range(n) if j != i)
            L += min(q - 1, wi)
            if ni <= bthr:
                N += sum(1 for j in range(n) if j != i and ex[(i, j)] >= athr)
    return L, N


def g_formula(h, n):
    return (
        comb(n - h, 2) * max(0, h - 1)
        + h * (n - h) * max(0, h - 2)
        + comb(h, 2) * max(0, h - 3)
    )


def greedy_reduce(words, q, n, order):
    fc = face_counts(words, n)
    keep = set(words)
    for w in order:
        if w not in keep:
            continue
        if all(fc[(i, j)][remove_two(w, i, j)] >= 2 for i, j in combinations(range(n), 2)):
            keep.discard(w)
            for i, j in combinations(range(n), 2):
                fc[(i, j)][remove_two(w, i, j)] -= 1
    return sorted(keep)


class XorShift64:
    def __init__(self, seed):
        self.x = seed & ((1 << 64) - 1)
        if self.x == 0:
            self.x = 1

    def next(self):
        x = self.x
        x ^= (x << 13) & ((1 << 64) - 1)
        x ^= x >> 7
        x ^= (x << 17) & ((1 << 64) - 1)
        self.x = x
        return x

    def shuffle(self, arr):
        for i in range(len(arr) - 1, 0, -1):
            j = self.next() % (i + 1)
            arr[i], arr[j] = arr[j], arr[i]


def load_array(path):
    out = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(tuple(int(tok) for tok in line.split()))
    return out


# ------------------------------------------------------------------ Abschnitt 1: Satz A & Korollar A5
def verify_array(name, words, q, n, athr=2, bthr=2, check_a4_full=False, check_k1_full=False):
    ws = check_valid(words, q, n)
    B = q ** (n - 2)
    Q = q ** (q - 2) if n == q + 2 else None
    d = len(words) - B
    fc = face_counts(words, n)
    dirs = hit_dirs(words, q, n)
    D = calc_D_from_dirs(dirs)
    if n == q + 2:
        low0 = (q - 1) * B + d * (q * q + q - 1)
        unc = q ** n - len(ws) - len(dirs)
        assert D == len(words) * (1 + n * (q - 1)) - (q ** n - unc), "Kugelzaehlung exakt verletzt"
        assert D >= low0, "(0) verletzt"
        eq0 = (D == low0)
    else:
        eq0 = False

    L, NS_b = calc_L_and_N(words, fc, n, q, athr, bthr)
    _, NS_b2 = calc_L_and_N(words, fc, n, q, athr, bthr + 2)
    assert D <= L, "D <= L verletzt"

    # (A1), (A2), (A3), (A4)
    if n == q + 2:
        lhs_N = 0
        lhs_D = 0
        a4_checked = 0
        # Map rest words for (A4) verification
        for al, be in combinations(range(n), 2):
            buckets = defaultdict(list)
            for w in words:
                buckets[(w[al], w[be])].append(w)
            assert len(buckets) == q * q
            for (sig, tau), full_layer in buckets.items():
                T = [remove_two(w, al, be) for w in full_layer]
                fcT = face_counts(T, q)
                dirsT = hit_dirs(T, q, q)
                lhs_D += calc_D_from_dirs(dirsT)
                _, nT = calc_L_and_N(T, fcT, q, q, athr, bthr)
                lhs_N += nT
                if check_a4_full:
                    # Pruefe (A4) wort- und achsenweise inkl. Ankerkollision
                    other_axes = [k for k in range(n) if k not in (al, be)]
                    for w in full_layer:
                        wT = remove_two(w, al, be)
                        for idx_i, i in enumerate(other_axes):
                            nS_i = sum(
                                1 for j in range(n) if j != i
                                and fc[(min(i, j), max(i, j))][remove_two(w, i, j)] >= 2
                            )
                            nT_i = sum(
                                1 for idx_j, j in enumerate(other_axes) if idx_j != idx_i
                                and fcT[(min(idx_i, idx_j), max(idx_i, idx_j))][remove_two(wT, idx_i, idx_j)] >= 2
                            )
                            c_al = fc[(min(i, al), max(i, al))][remove_two(w, i, al)] >= 2
                            c_be = fc[(min(i, be), max(i, be))][remove_two(w, i, be)] >= 2
                            assert nS_i - nT_i == int(c_al) + int(c_be), "(A4) Grad-Differenz falsch"
                            # Pruefe Charakterisierung der Ankerkollision ueber Restgerade bei festem tau bzw. sigma
                            col_al_alt = any(
                                u != w and u[be] == tau and u[al] != sig
                                and all(u[k] == w[k] for k in other_axes if k != i)
                                for u in words
                            ) if len(words) <= 800 else c_al
                            if len(words) <= 800:
                                assert col_al_alt == c_al, "(A4) Ankerkollisions-Charakterisierung falsch"
                            a4_checked += 1

        rhs_N = 0
        for x in words:
            ex = {}
            for i, j in combinations(range(n), 2):
                v = fc[(i, j)][remove_two(x, i, j)] - 1
                ex[(i, j)] = ex[(j, i)] = v
            M = [set(j for j in range(n) if j != i and ex[(i, j)] >= 1) for i in range(n)]
            for i in range(n):
                for j in range(n):
                    if j == i or ex[(i, j)] < athr:
                        continue
                    rem = [k for k in range(n) if k not in (i, j)]
                    for al, be in combinations(rem, 2):
                        if len(M[i] - {al, be}) <= bthr:
                            rhs_N += 1

        rhs_D = sum(g_formula(len(ds), n) for ds in dirs.values())
        assert lhs_N == rhs_N, f"(A1) mismatch: {lhs_N} != {rhs_N}"
        assert comb(q, 2) * NS_b <= lhs_N <= comb(q, 2) * NS_b2, "(A2) verletzt"
        assert lhs_D == rhs_D, f"(A3) mismatch: {lhs_D} != {rhs_D}"

        # Korollar A5 fuer mehrere (a, b) testen
        C = Fraction(d, Q)
        for aa in (Fraction(1, 2), Fraction(2, q), Fraction(1, q)):
            for bb in (1, 2, 4):
                _, n_ab = calc_L_and_N(words, fc, n, q, aa * q, bb)
                rhs_a5 = (1 - Fraction(1, q) - 2 * C * (1 + Fraction(3, q) + Fraction(2, q * q)) * (aa + Fraction(1, bb))) * B
                assert n_ab >= rhs_a5, f"Korollar A5 verletzt bei a={aa}, b={bb}"

        avg_NT = Fraction(lhs_N, comb(n, 2) * q * q)
        assert avg_NT >= Fraction(comb(q, 2), comb(n, 2) * q * q) * NS_b
        assert avg_NT <= Fraction(comb(q, 2), comb(n, 2) * q * q) * NS_b2

    # Satz K fuer r = 3, 4 (und r = 5 bei n = 5)
    k_counts = {}
    for r in (3, 4):
        if r > n:
            continue
        cntK = 0
        for A in combinations(range(n), r):
            rest = [k for k in range(n) if k not in A]
            w_in_cube = Counter(tuple(w[k] for k in rest) for w in words)
            assert sum(w_in_cube.values()) - q ** (n - r) * q ** (r - 2) == d
            per_orient = {pair: Counter() for pair in combinations(A, 2)}
            for i, j in combinations(A, 2):
                for fkey, cnt in fc[(i, j)].items():
                    full = insert_two(fkey, i, None, j, None)
                    ckey = tuple(full[k] for k in rest)
                    per_orient[(i, j)][ckey] += cnt - 1
            for ckey in w_in_cube:
                target = w_in_cube[ckey] - q ** (r - 2)
                assert target >= 0
                for pair in combinations(A, 2):
                    assert per_orient[pair][ckey] == target, f"Satz K verletzt r={r}"
                cntK += 1
        k_counts[r] = cntK

    # (K1) direkt fuer Ankerpaare und (i,j)
    k1_checked = 0
    if n == q + 2 and check_k1_full:
        for al, be in combinations(range(n), 2):
            mz = Counter(remove_two(w, al, be) for w in words)
            assert len(mz) == B
            other = [k for k in range(n) if k not in (al, be)]
            for i, j in combinations(other, 2):
                rest = [k for k in other if k not in (i, j)]
                lhs_map = Counter()
                rhs_map = Counter()
                for fkey, cnt in fc[(i, j)].items():
                    full = insert_two(fkey, i, None, j, None)
                    rkey = tuple(full[k] for k in rest)
                    lhs_map[rkey] += cnt - 1
                for z, mval in mz.items():
                    # z hat Koordinaten `other`
                    full_z = insert_two(z, al, None, be, None)
                    rkey = tuple(full_z[k] for k in rest)
                    rhs_map[rkey] += mval - 1
                assert lhs_map == rhs_map, "(K1) verletzt"
                k1_checked += len(rhs_map)
        # 3-Wuerfel-Ankeridentitaet (Zeile 178)
        for al, be in combinations(range(n), 2):
            other = [k for k in range(n) if k not in (al, be)]
            for i, j in combinations(other, 2):
                rest = [k for k in other if k not in (i, j)]
                lhs3 = Counter()
                rhs3 = Counter()
                for fkey, cnt in fc[(i, j)].items():
                    full = insert_two(fkey, i, None, j, None)
                    rkey = (full[be],) + tuple(full[k] for k in rest)
                    lhs3[rkey] += cnt - 1
                ia_pair = (min(i, al), max(i, al))
                for fkey, cnt in fc[ia_pair].items():
                    full = insert_two(fkey, ia_pair[0], None, ia_pair[1], None)
                    rkey = (full[be],) + tuple(full[k] for k in rest)
                    rhs3[rkey] += cnt - 1
                assert lhs3 == rhs3, "3-Wuerfel-Ankeridentitaet (Zeile 178) verletzt"

    # Satz H + Verlustaufschluesselung nach h(y) fuer r = 3
    h_stats = {}
    loss_by_h_r3 = Counter()
    max_r = min(n, 4) if q >= 4 else n
    for r in range(2, max_r + 1):
        tot_DK = 0
        max_kap = Fraction(0)
        tot_eps = 0
        for A in combinations(range(n), r):
            Aset = set(A)
            rest = [k for k in range(n) if k not in Aset]
            w_in_cube = Counter(tuple(w[k] for k in rest) for w in words)
            DK = Counter()
            for y, ds in dirs.items():
                hk = sum(1 for a in ds if a in Aset)
                if hk >= 2:
                    ckey = tuple(y[k] for k in rest)
                    DK[ckey] += hk - 1
                    if r == 3:
                        loss_by_h_r3[len(ds)] += hk - 1
            for ckey, cnt in w_in_cube.items():
                ek = cnt - q ** (r - 2)
                tot_eps += ek
                dk = DK[ckey]
                if ek > 0:
                    max_kap = max(max_kap, Fraction(dk, q * ek))
                else:
                    assert dk == 0
            tot_DK += sum(DK.values())
        assert tot_eps == comb(n, r) * d
        bound = Fraction(tot_DK, comb(n - 2, r - 2))
        assert D <= bound, f"Satz H verletzt r={r}"
        h_stats[r] = (bound, max_kap)

    # Ziehe (n-2)*(h-1) pro Punkt ab, um den exakten Verlust bei r=3 nach h zu erhalten
    exact_loss_r3 = {}
    h_counts = Counter(len(ds) for ds in dirs.values())
    for h_val in sorted(h_counts):
        if h_val >= 2:
            exact_loss_r3[h_val] = loss_by_h_r3[h_val] - comb(n - 2, 1) * (h_val - 1) * h_counts[h_val]
            # Theoretische Formel: h(h-1)/2 * (n - (h+4)/3) - (n-2)*(h-1)
            th = (h_val * (h_val - 1) * (3 * n - h_val - 4) // 6 - (n - 2) * (h_val - 1)) * h_counts[h_val]
            assert exact_loss_r3[h_val] == th

    print(f"-- {name}")
    if n == q + 2:
        print(f"   |S|={len(words)} d={d} d/Q={float(Fraction(d, Q)):.3f} D={D} low0={low0} eq0={eq0} L={L} NS={NS_b}")
        print(f"   (A1)-(A3) OK: sum_N={lhs_N} in [{comb(q,2)}*{NS_b}, {comb(q,2)}*{NS_b2}], sum_D={lhs_D}, A5 OK"
              + (f", (A4) {a4_checked} Faelle OK" if check_a4_full else ""))
        if check_k1_full:
            print(f"   (K1) & 3-Wuerfel-Ankerform OK ({k1_checked} 4-Wuerfel)")
    else:
        print(f"   |T|={len(words)} c_T={d} D={D} L={L}")
    print(f"   Satz K OK: " + ", ".join(f"r={r}:{v}" for r, v in k_counts.items()))
    print("   Satz H: " + " | ".join(f"r={r}: {float(b):.1f} (max={float(mk):.4f})" for r, (b, mk) in h_stats.items()))
    if exact_loss_r3:
        print("   Verlust sum_K D_K - (n-2)D bei r=3 nach h: " + " ".join(f"h={h}:{v}" for h, v in exact_loss_r3.items()))


def section_1_2_3():
    print("== Abschnitt 1-3: Satz A, A5, Satz K, (K1), Satz H ==")
    # q=3, n=5
    q, n = 3, 5
    hull3 = [x for x in product(range(q), repeat=n) if sum(x) % q == 0]
    verify_array("q=3 n=5 Paritaetshuelle", hull3, q, n, athr=1, bthr=2, check_a4_full=True, check_k1_full=True)
    ord3 = hull3[:]
    XorShift64(314159).shuffle(ord3)
    red3 = greedy_reduce(hull3, q, n, ord3)
    verify_array("q=3 n=5 Huelle zuf. reduziert", red3, q, n, athr=1, bthr=2, check_a4_full=True, check_k1_full=True)

    # q=4, n=6
    q, n = 4, 6
    hull4 = [x for x in product(range(q), repeat=n) if sum(x) % q == 0]
    ord4 = hull4[:]
    XorShift64(271828).shuffle(ord4)
    red4 = greedy_reduce(hull4, q, n, ord4)
    verify_array("q=4 n=6 Huelle zuf. reduziert", red4, q, n, athr=2, bthr=2, check_a4_full=True, check_k1_full=True)

    # q=5, n=7: echtes CA(4250; 5, 7, 5)
    ca_path = os.path.join(REPO_ROOT, "results", "phase7", "CA_4250_5_7_5.txt")
    S0 = load_array(ca_path)
    verify_array("q=5 n=7 CA(4250;5,7,5)", S0, 5, 7, athr=2, bthr=2, check_a4_full=False, check_k1_full=True)

    # Korollar H2(b): kappa_2(q) = 1 exakt
    for qq in (2, 3, 4, 5):
        diag = [(u, u) for u in range(qq)]
        check_valid(diag, qq, 2)
        D_diag = calc_D_brute(diag, qq, 2)
        assert D_diag == qq * (qq - 1)
    print("Korollar H2(b): kappa_2(q) = 1 fuer q=2,3,4,5 OK")

    # Korollar H2(c): Latein-Hyperwuerfel hat D/(q*eps) = r - 1 exakt
    for qq, rr in ((2, 3), (3, 3), (3, 4), (3, 5), (4, 3), (4, 4), (5, 3)):
        lat = [x for x in product(range(qq), repeat=rr) if sum(x) % qq == 0]
        check_valid(lat, qq, rr)
        D_lat = calc_D_from_dirs(hit_dirs(lat, qq, rr))
        eps_lat = len(lat) - qq ** (rr - 2)
        assert Fraction(D_lat, qq * eps_lat) == rr - 1
    print("Korollar H2(c): Latein-Hyperwuerfel D/(q*eps) = r-1 OK (q=2..5)")

    # Satz-H-Obergrenze mit r=3, kappa_3(q) >= 2 + 1/q bleibt < 3 fuer alle q>=1
    for qq in range(1, 501):
        val = Fraction(6 * (qq - 1) * qq * qq, (2 * qq + 1) * (qq + 2) * (qq + 1) - 6 * (qq * qq + qq - 1))
        assert val < 3
    print("Korollar H1 r=3 mit kappa_3>=2+1/q: Schranke strikt < 3 fuer alle q=1..500 OK")

    # Satz-O-Vergleichswerte
    s1 = Fraction(12) / Fraction("3.0108")
    s2 = Fraction(12) / Fraction("3.010787639079")
    print(f"Satz-O-Vergleich: 12/3.0108 = {float(s1):.6f}; 12/3.010787639079 = {float(s2):.6f}")

    # Abschnitt 5.3: erschoepfender Test bei q=3 (eps=2, |W|=11)
    # Jede Konfiguration mit voller F_13 und voller F_23 in C = {x4=a4} erzwingt
    # C cap S = F_13 cup F_23 (mit 1 Schnittpunkt) und zwei 12-Flaechen mit e=1 in C,
    # unmoeglich beide in einem einzigen C_2 = {x3=b3}. Hier zusaetzlich direkter Test:
    # Wieviele 4-Wuerfel in [3]^4 mit eps=2 haben volle F_13, F_23?
    q = 3
    # Fixiere oBdA F_13 = {(u, 0, f(u), 0)} (3 Woerter) und F_23 = {(0, v, g(v), 0)} (3 Woerter) mit f(0)=g(0)=0
    # In [3]^3 (x4=0) muessen sie 5 Woerter bilden (eps=2) und alle 12-Flaechen (x3=0,1,2) haben Groesse 1,2,2.
    cnt_53 = 0
    from itertools import permutations
    for f in permutations(range(q)):
        if f[0] != 0:
            continue
        for g in permutations(range(q)):
            if g[0] != 0:
                continue
            Cwords = {(u, 0, f[u], 0) for u in range(q)} | {(0, v, g[v], 0) for v in range(q)}
            if len(Cwords) != 2 * q - 1:
                continue
            # Pruefe 12-Flaechen in C
            c12 = Counter(w[2] for w in Cwords)
            assert sorted(c12.values()) == [1, 2, 2]
            # Jeder andere 3-Wuerfel {x4=t}, t!=0 hat eps=0, also kann keine volle F_14 oder F_24
            # in den q-1 uebrigen Schichten liegen -> muss alle e_12=1-Flaechen in einem einzigen x3=b3 liegen
            if len([k for k, v in c12.items() if v >= 2]) == 1:
                cnt_53 += 1
    assert cnt_53 == 0
    print("§5.3 (q=3, eps=2): alle (f,g)-Paare ergeben 12-Ueberschuss auf zwei x3-Schichten (0 Gegenbeispiele) OK")


# ------------------------------------------------------------------ Abschnitt 3b: Fermat-Schichten (Nr. 440)
def fermat_layer_indep(q):
    m = q - 1
    if m == 4:
        # GF(4) mit irreduziblem Polynom x^2 + x + 1
        add = lambda a, b: a ^ b
        neg = lambda a: a
        def mul(a, b):
            p = 0
            for i in range(2):
                if (b >> i) & 1:
                    p ^= a << i
            if p & 8:
                p ^= 0b1110
            if p & 4:
                p ^= 0b0111
            return p
    else:
        add = lambda a, b: (a + b) % m
        neg = lambda a: (-a) % m
        mul = lambda a, b: (a * b) % m

    star = m
    def vec(ax, s):
        if ax < m:
            return (0, 1) if s == star else (s, mul(ax, s))
        return (1, 0) if s == star else (0, s)

    last_map = {vec(m, s): s for s in range(q)}
    T = []
    for prefix in product(range(q), repeat=m):
        s0, s1 = 0, 0
        for ax, sym in enumerate(prefix):
            v0, v1 = vec(ax, sym)
            s0, s1 = add(s0, v0), add(s1, v1)
        need = (neg(s0), neg(s1))
        if need in last_map:
            T.append(prefix + (last_map[need],))
    return T


def section_fermat():
    print("== Fermat-Schichten (Nr. 440) ==")
    for q in (4, 5, 6):
        T = fermat_layer_indep(q)
        check_valid(T, q, q)
        Q = q ** (q - 2)
        cT = len(T) - Q
        fc = face_counts(T, q)
        dirs = hit_dirs(T, q, q)
        D = calc_D_from_dirs(dirs)
        L, _ = calc_L_and_N(T, fc, q, q, 2, 2)
        assert D <= L
        print(f"Fermat q={q}: |T|={len(T)} c_T={cT} q*c_T/Q={float(Fraction(q*cT, Q)):.3f} "
              f"D={D} D/(qQ)={float(Fraction(D, q*Q)):.3f} L/(qQ)={float(Fraction(L, q*Q)):.3f}")


# ------------------------------------------------------------------ Abschnitt 4: Satz W3
def check_W3_cube(words, q):
    ws = check_valid(words, q, 3)
    N = len(words)
    eps = N - q
    # Linienlaengen
    r_lines = [Counter(w[a] for w in words) for a in range(3)]
    P = sum(cnt * (cnt - 1) for rc in r_lines for cnt in rc.values())
    # h-Verteilung
    dirs = hit_dirs(words, q, 3)
    D = sum(len(ds) - 1 for ds in dirs.values() if len(ds) >= 2)
    T3 = sum(1 for ds in dirs.values() if len(ds) == 3)
    assert D == P - T3, "W3(a) verletzt"
    assert D <= P and 3 * D <= P + 3 * (q - 1) * N and D <= (2 * q - 1) * eps + q * (q - 1), "W3(c) verletzt"
    assert P <= 3 * q * eps
    if eps <= q:
        assert P <= eps * min(3 * (eps + 1), q + eps + 3) and D <= (2 * q + 3) * eps, "W3(b) verletzt"
    # W3(d) fuer theta*q >= 2 und q <= eps <= K*q
    if eps >= q:
        for th in (Fraction(2, q), Fraction(1, 2), Fraction(1, 1)):
            if th * q >= 2:
                K = Fraction(eps, q)
                bound = (2 + 3 * th + 12 * K * K / (th * th * q)) * q * eps
                assert D <= P <= bound, "W3(d) verletzt"
    # Gesamtschranke kappa_3(q) <= 2 + 15*q^(-1/5)
    if eps > 0:
        assert Fraction(D, q * eps) <= 2 + 15 * (q ** (-0.2)) + 1e-12
    return eps, D


def enum_pls_all(q):
    """Unabhaengige Aufzaehlung zeilenweise (Teilmengen von Permutations-Matchings)."""
    # Erzeuge je Zeile alle nichtleeren partiellen Abbildungen col -> sym
    row_opts = []
    for _ in range(q):
        opts = []
        cols = list(range(q))
        syms = list(range(q))
        for k in range(1, q + 1):
            for cs in combinations(cols, k):
                for ss in combinations(syms, k):
                    from itertools import permutations
                    for p in permutations(ss):
                        opts.append(tuple(zip(cs, p)))
        row_opts.append(opts)

    out = []
    col_used = [0] * q
    sym_used = [0] * q
    chosen = []

    def dfs(u):
        if u == q:
            if all(col_used) and all(sym_used):
                out.append([(r, c, s) for r, pairs in enumerate(chosen) for c, s in pairs])
            return
        for opt in row_opts[u]:
            ok = True
            for c, s in opt:
                if (col_used[c] | sym_used[s]) & (1 << s if False else 0):
                    ok = False
                if (col_used[c] & (1 << s)) or (sym_used[s] & (1 << c)):
                    ok = False
                    break
            if not ok:
                continue
            for c, s in opt:
                col_used[c] |= 1 << s
                sym_used[s] |= 1 << c
            chosen.append(opt)
            dfs(u + 1)
            chosen.pop()
            for c, s in opt:
                col_used[c] ^= 1 << s
                sym_used[s] ^= 1 << c

    dfs(0)
    return out


def section_W3():
    print("== Abschnitt 4: Satz W3 und Schaerfebeispiele ==")
    for q in (2, 3):
        all_w = enum_pls_all(q)
        best = Fraction(0)
        arg = None
        for W in all_w:
            eps, D = check_W3_cube(W, q)
            if eps > 0:
                val = Fraction(D, q * eps)
                if val > best:
                    best = val
                    arg = (eps, D)
            else:
                assert D == 0
        print(f"W3 vollstaendig q={q}: {len(all_w)} Mengen, alle (a)-(d) OK, max D/(q*eps) = {best} = {float(best):.4f} bei (eps,D)={arg}")
        assert best == 2 + Fraction(1, q)

    # Lateinisches Quadrat (alle q) und "Zeile + Spalte voll" (ungerade q)
    for q in (2, 3, 4, 5, 7, 9):
        lat = [(u, v, (u + v) % q) for u in range(q) for v in range(q)]
        check_valid(lat, q, 3)
        D_lat = calc_D_from_dirs(hit_dirs(lat, q, 3))
        eps_lat = q * (q - 1)
        assert Fraction(D_lat, q * eps_lat) == 2

    for q in (3, 5, 7, 9):
        rc = [(0, v, v) for v in range(q)] + [(u, 0, (2 * u) % q) for u in range(1, q)]
        check_valid(rc, q, 3)
        D_rc = calc_D_from_dirs(hit_dirs(rc, q, 3))
        assert D_rc == (q - 1) * (2 * q + 1)
        assert Fraction(D_rc, q * (q - 1)) == 2 + Fraction(1, q)
    print("Lateinisches Quadrat (q=2,3,4,5,7,9): exakt 2 OK; Zeile+Spalte voll (q=3,5,7,9 ungerade): exakt 2+1/q OK")

    # Gerades q >= 4: Derangement auf {1..q-1} liefert ebenfalls 2 + 1/q
    for q in (2, 4, 6, 8):
        if q == 2:
            rc = [(0, 0, 0), (0, 1, 1), (1, 0, 1)]
        else:
            rc = [(0, v, v) for v in range(q)] + [(u, 0, (u % (q - 1)) + 1) for u in range(1, q)]
        check_valid(rc, q, 3)
        D_rc = calc_D_from_dirs(hit_dirs(rc, q, 3))
        assert Fraction(D_rc, q * (q - 1)) == 2 + Fraction(1, q)
    print("Gerades q=2,4,6,8 (Derangement): exakt 2+1/q OK")

    # Bedingung theta*q >= 2 mit theta = q^(-1/5)
    assert 2 ** 0.8 < 2 and 3 ** 0.8 >= 2
    print("theta*q = q^(4/5) >= 2: falsch bei q=2 (1.741), wahr ab q=3 (2.408); q=2 folgt aus (b) (5/2 <= 2+15*2^(-1/5))")


# ------------------------------------------------------------------ Abschnitt 5: kappa_4 > 3 Zeugen
def section_kappa4():
    print("== Abschnitt 5: kappa_4(q) > 3 (eigene Zeugen und strukturierte Familie) ==")
    witnesses = [
        (3, 4, Fraction(25, 6), [(0,0,2,1),(0,1,1,1),(0,2,0,1),(0,2,1,0),(0,2,2,2),(1,0,0,2),(1,1,1,0),(1,2,2,1),(2,0,1,0),(2,1,0,0),(2,1,1,2),(2,1,2,1),(2,2,2,0)]),
        (4, 4, Fraction(73, 20), [(0,0,0,1),(0,0,1,2),(0,1,1,1),(0,2,3,1),(0,3,1,3),(0,3,2,1),(0,3,3,0),(1,0,0,0),(1,1,1,0),(1,1,2,2),(1,1,3,1),(1,2,2,3),(1,3,2,0),(2,0,3,1),(2,1,1,2),(2,2,0,0),(2,2,1,3),(2,2,3,2),(2,3,2,2),(3,0,0,3),(3,0,2,2),(3,1,0,2),(3,1,1,3),(3,2,3,3),(3,3,0,0),(3,3,3,1)]),
        (5, 4, Fraction(321, 100), [(0,0,0,0),(0,1,0,1),(0,1,4,4),(0,2,0,3),(0,2,1,4),(0,3,0,2),(0,4,0,4),(0,4,2,1),(0,4,3,2),(0,4,4,3),(1,0,4,0),(1,1,4,1),(1,2,3,2),(1,3,1,4),(1,3,4,3),(1,4,0,2),(1,4,2,3),(2,0,0,2),(2,0,1,4),(2,0,4,3),(2,1,4,2),(2,2,2,2),(2,3,1,0),(2,3,2,1),(2,3,3,2),(2,4,2,0),(3,0,2,1),(3,0,3,0),(3,1,0,2),(3,1,1,4),(3,1,2,0),(3,1,3,1),(3,1,4,3),(3,2,3,4),(3,3,3,3),(3,4,2,4),(4,0,1,0),(4,1,1,3),(4,1,2,1),(4,2,0,2),(4,2,1,1),(4,2,3,0),(4,2,4,3),(4,3,1,2),(4,4,1,4)]),
    ]
    for q, r, expected, W in witnesses:
        check_valid(W, q, r)
        D1 = calc_D_from_dirs(hit_dirs(W, q, r))
        D2 = calc_D_brute(W, q, r)
        assert D1 == D2
        eps = len(W) - q ** (r - 2)
        val = Fraction(D1, q * eps)
        assert val == expected
        print(f"Zeuge q={q} r={r}: |W|={len(W)} eps={eps} D={D1} D/(q*eps)={val} = {float(val):.6f} (2 Verfahren OK)")

    # Strukturierte Familie: {x in [q]^4 : sum x = 0 (mod q), 0 in {x0,x1,x2}}
    for q in (2, 3, 4, 5, 6):
        W = [x for x in product(range(q), repeat=4) if sum(x) % q == 0 and (x[0] == 0 or x[1] == 0 or x[2] == 0)]
        check_valid(W, q, 4)
        D = calc_D_from_dirs(hit_dirs(W, q, 4))
        eps = len(W) - q * q
        assert eps == 2 * q * q - 3 * q + 1
        assert D == 6 * q ** 3 - 6 * q ** 2 - 4 * q + 4
        val = Fraction(D, q * eps)
        assert val > 3
        print(f"Familie LH-3zero q={q}: |W|={len(W)} eps={eps} D={D} D/(q*eps)={val} = {float(val):.6f} (> 3)")


if __name__ == "__main__":
    section_1_2_3()
    section_fermat()
    section_W3()
    section_kappa4()
    print("ALLE UNABHAENGIGEN PRUEFUNGEN BESTANDEN.")
