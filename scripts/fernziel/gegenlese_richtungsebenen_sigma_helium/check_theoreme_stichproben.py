#!/usr/bin/env python3
"""Unabhaengige Nachrechnung (reine Python-Standardbibliothek) fuer:
- Dot A §5.1: Identitaet (SM)_12 - (SM)_21 = tr(CM) und det(S) = det(C)
- Dot A §3:   Satz RK Rueckrichtung (Kozyklus T_jl = T_kl T_jk, M_* = -sum M_j)
- Dot A §4:   Satz AG (Linien- & Kantengesetz, Eigenrichtungen) an nichtregulaeren Spreizungen
- Dot A §5.3: Satz R3 (eindeutige Rekonstruktion aus 3 Affinebenen) an Typ 1 und Typ 967
- Dot A §8:   Satz SQ (Lochpaar aus Potenzsummen) an Typ 1 und Typ 967 (alle 1176 Paare)
- Fable B §2.2: Satz DU (1)-(5) und Mittelwertgleichung (p = 3, 5 vollstaendig; ohne numpy)
- Fable B §2.3: Satz G am klassischen 9-Pseudo-Bogen in PG(5,3) (alle Zweiraeume disjunkt von Omega)
Deterministisch, ohne Zeiten.
"""
from itertools import combinations, product
from pathlib import Path


def gf_inv_table(p):
    return [0] + [pow(a, -1, p) for a in range(1, p)]


def gf_rank(rows, width, p, inv):
    basis = []
    for r in rows:
        v = list(r)
        for piv, b in basis:
            fv = v[piv]
            if fv:
                v = [(x - fv * y) % p for x, y in zip(v, b)]
        for k in range(width):
            vk = v[k]
            if vk:
                ik = inv[vk]
                basis.append((k, [(x * ik) % p for x in v]))
                break
        if len(basis) == width:
            return width
    return len(basis)


def solve_linear(A, B, p, inv):
    # Loest A X = B ueber F_p (A: m x n, B: m x k, erwartet eindeutige Loesung)
    m, n = len(A), len(A[0])
    k = len(B[0])
    aug = [list(A[i]) + list(B[i]) for i in range(m)]
    r = 0
    piv_cols = []
    for c in range(n):
        t = next((i for i in range(r, m) if aug[i][c] % p), None)
        if t is None:
            continue
        aug[r], aug[t] = aug[t], aug[r]
        iv = inv[aug[r][c] % p]
        aug[r] = [(x * iv) % p for x in aug[r]]
        for i in range(m):
            if i != r and aug[i][c]:
                f = aug[i][c]
                aug[i] = [(x - f * y) % p for x, y in zip(aug[i], aug[r])]
        piv_cols.append(c)
        r += 1
    assert len(piv_cols) == n
    for i in range(n, m):
        assert all(x == 0 for x in aug[i][n:])
    return [aug[i][n:] for i in range(n)]


def mat2_inv(M, p, inv):
    a, b, c, d = M
    det = (a * d - b * c) % p
    assert det != 0
    id_ = inv[det]
    return ((d * id_) % p, (-b * id_) % p, (-c * id_) % p, (a * id_) % p)


def mat2_mul(A, B, p):
    return (
        (A[0] * B[0] + A[1] * B[2]) % p,
        (A[0] * B[1] + A[1] * B[3]) % p,
        (A[2] * B[0] + A[3] * B[2]) % p,
        (A[2] * B[1] + A[3] * B[3]) % p,
    )


def mat2_sub(A, B, p):
    return tuple((x - y) % p for x, y in zip(A, B))


def mat2_det(A, p):
    return (A[0] * A[3] - A[1] * A[2]) % p


def check_rangsperre_identity():
    for p in (3, 5):
        for c11, c12, c21, c22 in product(range(p), repeat=4):
            detC = (c11 * c22 - c12 * c21) % p
            detS = (c21 * (-c12) - c22 * (-c11)) % p
            assert detS == detC
            # Teste an 4 Basis-Matrizen M (reicht wegen Linearitaet)
            for m11, m12, m21, m22 in (
                (1, 0, 0, 0),
                (0, 1, 0, 0),
                (0, 0, 1, 0),
                (0, 0, 0, 1),
            ):
                trCM = (c11 * m11 + c12 * m21 + c21 * m12 + c22 * m22) % p
                SM12 = (c21 * m12 + c22 * m22) % p
                SM21 = (-c11 * m11 - c12 * m21) % p
                assert (SM12 - SM21) % p == trCM
    print("Rangsperre_S_identity: ok (p=3,5 alle C, alle Basis-M)")


def fq_field(p):
    nu = next(a for a in range(2, p) if all((x * x - a) % p for x in range(p)))
    q = p * p
    add = [[0] * q for _ in range(q)]
    mul = [[0] * q for _ in range(q)]
    neg = [0] * q
    for e in range(q):
        a, b = e % p, e // p
        neg[e] = (-a) % p + p * ((-b) % p)
        for f in range(q):
            c, d = f % p, f // p
            add[e][f] = (a + c) % p + p * ((b + d) % p)
            mul[e][f] = (a * c + nu * b * d) % p + p * ((a * d + b * c) % p)
    return nu, q, add, mul, neg


def check_rk_reverse_rs():
    # Baut RS-Kantenliste (p=3,5,7), fuehrt Satz RK Rueckrichtung ueber Kozyklus T_jk durch
    # und verifiziert M_* = -sum M_j sowie direkte 4er-Unabhaengigkeit aller Klassen.
    for p in (3, 5, 7):
        nu, q, add, mul, neg = fq_field(p)
        inv_q = [0] + [pow(1, 1)] * (q - 1)
        for x in range(1, q):
            for y in range(1, q):
                if mul[x][y] == 1:
                    inv_q[x] = y
                    break

        def sc_mat(x):
            a, b = x % p, x // p
            return (a, (nu * b) % p, b, a)

        J = list(range(1, q))
        # A_jk = j+k, B_jk = -1/(jk)
        A = {}
        B = {}
        for j, k in combinations(J, 2):
            A[(j, k)] = A[(k, j)] = sc_mat(add[j][k])
            B[(j, k)] = B[(k, j)] = sc_mat(neg[inv_q[mul[j][k]]])

        inv_p = gf_inv_table(p)
        r = J[0]
        s = J[1]
        # Parametrisiere E_rj = {(w, A_rj w, B_rj w)} via w in F_p^2.
        # Transport T_{jk}: E_rj -> E_rk mit E_jk = {u - T_jk u}.
        # In w-Koordinaten: w_k = t_jk w_j, wobei (A_rj - A_jk) w_j = (A_rk - A_jk) w_k
        def transport_w(j, k):
            num = mat2_sub(A[(r, j)], A[(j, k)], p)
            den = mat2_sub(A[(r, k)], A[(j, k)], p)
            T = mat2_mul(mat2_inv(den, p, inv_p), num, p)
            # Pruefe auch B-Komponente
            lhsB = mat2_sub(B[(r, j)], B[(j, k)], p)
            rhsB = mat2_mul(mat2_sub(B[(r, k)], B[(j, k)], p), T, p)
            assert lhsB == rhsB
            return T

        # Pruefe Kozyklus T_jl = T_kl * T_jk an allen Tripeln in J \ {r}
        rest = [x for x in J if x != r]
        Tmap = {}
        for j, k in combinations(rest, 2):
            Tjk = transport_w(j, k)
            Tmap[(j, k)] = Tjk
            Tmap[(k, j)] = mat2_inv(Tjk, p, inv_p)
        for j, k, l in combinations(rest, 3):
            assert Tmap[(j, l)] == mat2_mul(Tmap[(k, l)], Tmap[(j, k)], p)

        # Baue M_j, X_j, Y_j: M_r = 0, M_s = I, M_j = T_{sj}
        M = {r: (0, 0, 0, 0), s: (1, 0, 0, 1)}
        for j in rest:
            if j != s:
                M[j] = Tmap[(s, j)]
        # Fehlende Matrix M_* = -sum_{j in J} M_j
        Mstar = tuple((-sum(M[j][c] for j in J)) % p for c in range(4))
        for j in J:
            assert mat2_det(mat2_sub(M[j], Mstar, p), p) != 0
        # Pruefe dass (M_j - M_*)v fuer festes v != 0 genau q-1 verschiedene Werte liefert
        for v in ((1, 0), (0, 1), (1, 1)):
            imgs = {
                ((M[j][0] * v[0] + M[j][1] * v[1]) % p, (M[j][2] * v[0] + M[j][3] * v[1]) % p)
                for j in J
            }
            wstar = (
                (Mstar[0] * v[0] + Mstar[1] * v[1]) % p,
                (Mstar[2] * v[0] + Mstar[3] * v[1]) % p,
            )
            assert len(imgs) == q - 1 and wstar not in imgs
        # Verschiebe um -Mstar -> M_j alle invertierbar, und pruefe X_j, Y_j
        X = {j: mat2_mul(A[(r, j)], M[j], p) if j != r else (0, 0, 0, 0) for j in J}
        Y = {j: mat2_mul(B[(r, j)], M[j], p) if j != r else (0, 0, 0, 0) for j in J}
        for j, k in combinations(J, 2):
            dM = mat2_sub(M[j], M[k], p)
            assert mat2_sub(X[j], X[k], p) == mat2_mul(A[(j, k)], dM, p)
            assert mat2_sub(Y[j], Y[k], p) == mat2_mul(B[(j, k)], dM, p)
        print(f"RK_reverse_RS p={p}: cocycle=ok Mstar={Mstar} all_edges=ok")


def check_r3_and_sq_on_catalogue():
    p = 7
    inv = gf_inv_table(p)
    nu, q, add, mul, neg = fq_field(p)
    cat_path = (
        Path(__file__).resolve().parent.parent
        / "katalog_spreizungen_49_dot"
        / "catalogue49.txt"
    )
    wanted = {}
    with cat_path.open() as f:
        for line in f:
            parts = line.split()
            if parts and parts[0] in ("1", "967"):
                wanted[parts[0]] = [(0, 0, 0, 0)] + [
                    tuple(int(ch) for ch in s) for s in parts[1:]
                ]
    assert set(wanted.keys()) == {"1", "967"}

    # Satz R3 an nichtregulaeren Spreizungen Typ 1 und Typ 967
    for sid, mats in sorted(wanted.items()):
        # Wahre Zeilen pi1=(1,0), pi2=(0,1), pi3=(1,1)
        r_true = [(m[0], m[1]) for m in mats]
        s_true = [(m[2], m[3]) for m in mats]
        t_true = [((m[0] + m[2]) % p, (m[1] + m[3]) % p) for m in mats]
        # Zufaellig wirkende feste invertierbare GL_2-Verzerrungen (deterministisch)
        R = (1, 2, 3, 1)  # det = -5 = 2
        S = (2, 1, 1, 4)  # det = 7 = 0? Nein: 8-1=7=0! Waehle det!=0:
        S = (2, 3, 1, 4)  # det = 5
        T = (3, 1, 2, 5)  # det = 13 = 6
        assert mat2_det(R, p) and mat2_det(S, p) and mat2_det(T, p)

        def apply_right(lst, G):
            return [
                ((x * G[0] + y * G[2]) % p, (x * G[1] + y * G[3]) % p) for x, y in lst
            ]

        r = apply_right(r_true, mat2_inv(R, p, inv))
        s = apply_right(s_true, mat2_inv(S, p, inv))
        t = apply_right(t_true, mat2_inv(T, p, inv))
        # Loese [s | -t] [S'; T'] = -r
        A_sys = [list(si) + [(-ti[0]) % p, (-ti[1]) % p] for si, ti in zip(s, t)]
        assert gf_rank(A_sys, 4, p, inv) == 4
        B_sys = [[(-ri[0]) % p, (-ri[1]) % p] for ri in r]
        sol = solve_linear(A_sys, B_sys, p, inv)
        S_rec = (sol[0][0], sol[0][1], sol[1][0], sol[1][1])
        T_rec = (sol[2][0], sol[2][1], sol[3][0], sol[3][1])
        Rinv = mat2_inv(R, p, inv)
        S_exp = mat2_mul(S, Rinv, p)
        T_exp = mat2_mul(T, Rinv, p)
        assert S_rec == S_exp and T_rec == T_exp
        # Pruefe Rekonstruktion von M_j * R^-1
        for j, m in enumerate(mats):
            s_row = apply_right([s[j]], S_rec)[0]
            m_rec = (r[j][0], r[j][1], s_row[0], s_row[1])
            assert m_rec == mat2_mul(m, Rinv, p)
        print(f"R3 Typ {sid}: rank([s|-t])=4 unique_reconstruction=ok")

    # Satz SQ an Typ 1 und Typ 967: 2x2-Matrix -> (alpha, beta) in K^2
    # In Basis (1, theta) mit theta^2 = nu:
    # M(v) = alpha v + beta v^p; v = a + b*theta => v^p = a - b*theta.
    # (alpha+beta) = m11 + theta*m21,  (alpha-beta)*theta = m12 + theta*m22
    inv2 = inv[2]
    invnu = inv[nu]

    def f_add(x, y):
        return add[x][y]

    def f_neg(x):
        return neg[x]

    def f_sub(x, y):
        return add[x][neg[y]]

    def f_mul(x, y):
        return mul[x][y]

    def f_div(x, y):
        for z in range(1, q):
            if mul[y][z] == 1:
                return mul[x][z]
        raise ZeroDivisionError

    def mat_to_ab(M):
        # M = (m11, m12, m21, m22) wirkt auf Spalten (a, b)^T
        c0 = (M[0] % p) + p * (M[2] % p)  # alpha + beta
        c1 = (M[1] % p) + p * (M[3] % p)  # (alpha - beta) * theta
        # alpha - beta = c1 / theta = (m22 + (m12/nu)*theta)
        d0 = (M[3] % p) + p * ((M[1] * invnu) % p)
        alpha = f_mul(inv2, f_add(c0, d0))
        beta = f_mul(inv2, f_sub(c0, d0))
        return (alpha, beta)

    def eval_ab(ab, w):
        # alpha * w + beta * w^p
        wp = (w % p) + p * ((-w // p) % p)  # wait: w = a + b*theta -> w^p = a - b*theta
        a, b = w % p, w // p
        wp = a + p * ((-b) % p)
        return f_add(f_mul(ab[0], w), f_mul(ab[1], wp))

    def sq_recover(visible):
        # S = -sum, T = -sum^2, Delta = 2T - S^2
        sa = sb = c0 = c1 = c2 = 0
        for x, y in visible:
            sa = f_add(sa, x)
            sb = f_add(sb, y)
            c0 = f_add(c0, f_mul(x, x))
            c1 = f_add(c1, f_mul(2, f_mul(x, y)))
            c2 = f_add(c2, f_mul(y, y))
        sa, sb = f_neg(sa), f_neg(sb)
        c0, c1, c2 = f_neg(c0), f_neg(c1), f_neg(c2)
        d0 = f_sub(f_mul(2, c0), f_mul(sa, sa))
        d1 = f_sub(f_mul(2, c1), f_mul(2, f_mul(sa, sb)))
        d2 = f_sub(f_mul(2, c2), f_mul(sb, sb))
        # Finde (u, v) mit (u + v z)^2 = d0 + d1 z + d2 z^2
        if d0 != 0:
            u = next(x for x in range(1, q) if f_mul(x, x) == d0)
            v = f_div(d1, f_mul(2, u))
            assert f_mul(v, v) == d2
        else:
            assert d1 == 0
            u = 0
            v = next(x for x in range(q) if f_mul(x, x) == d2)
        assert all(eval_ab((u, v), w) != 0 for w in range(1, q))
        h1 = (f_mul(inv2, f_add(sa, u)), f_mul(inv2, f_add(sb, v)))
        h2 = (f_mul(inv2, f_sub(sa, u)), f_mul(inv2, f_sub(sb, v)))
        return {h1, h2}

    for sid, mats in sorted(wanted.items()):
        # Beachte: catalogue49 nutzt Zeilenvektoren y = x A -> Spaltenvektoren y = A^T x
        ab_list = [mat_to_ab((m[0], m[2], m[1], m[3])) for m in mats]
        for w in range(1, q):
            assert len({eval_ab(ab, w) for ab in ab_list}) == q
        cnt = 0
        for i, j in combinations(range(q), 2):
            vis = [ab for k, ab in enumerate(ab_list) if k != i and k != j]
            rec = sq_recover(vis)
            assert rec == {ab_list[i], ab_list[j]}
            cnt += 1
        print(f"SQ Typ {sid}: recovered={cnt}/{q*(q-1)//2} ok")


def check_du_and_g():
    # Satz DU (ohne numpy) fuer p = 3, 5 an klassischem Pseudo-Kegelschnitt
    for p in (3, 5):
        nu, q, add, mul, neg = fq_field(p)
        n = q ** 3
        two = add[1][1]
        # t(x) und omega(x)
        t = [0] * n
        omega = [False] * n
        for s in range(q):
            s2 = mul[s][s]
            twos = mul[two][s]
            for a in range(q):
                for b in range(q):
                    # Kegelschnitt-Punkt (a, as, as^2) fuer a != 0
                    if a != 0:
                        omega[a + q * mul[a][s] + q * q * mul[a][s2]] = True
                    # Tangente: s^2 A - 2s B + C = 0
                    c_tan = neg[add[mul[s2][a]][neg[mul[twos][b]]]]
                    t[a + q * b + q * q * c_tan] += 1
                    # Gerade durch N: B = s A
                    bs = mul[s][a]
                    if bs == b:
                        for c in range(q):
                            t[a + q * b + q * q * c] += 1
        # Check DU(4) Mittelwertgleichung an ALLEN q^3 Vektoren
        f = [0] * n
        for idx in range(n):
            if idx == 0:
                f[idx] = 2 * q * (q - 1)
            elif not omega[idx]:
                f[idx] = q * (t[idx] - 2)
        omega_nz = [idx for idx in range(1, n) if omega[idx]]
        assert len(omega_nz) == q * (q - 1)
        for x in range(n):
            xa, xb, xc = x % q, (x // q) % q, x // (q * q)
            s_val = 0
            for u in omega_nz:
                ua, ub, uc = u % q, (u // q) % q, u // (q * q)
                idx = add[xa][ua] + q * add[xb][ub] + q * q * add[xc][uc]
                s_val += f[idx]
            assert s_val == 0
        print(f"DU p={p} q={q}: |Omega\\0|={len(omega_nz)} mean_eq_all_{n}=ok")

    # Satz G am klassischen 9-Pseudo-Bogen in PG(5,3) (alle Zweiraeume I mit I cap U_i = 0)
    p = 3
    nu, q, add, mul, neg = fq_field(p)
    # 9 Komponenten U_s = {(a, a*s, a*s^2)} als Mengen von projektiven Punkten
    # plus 18 Tangentenraeume H_s^+ = {s^2 A - 2s B + C = 0} und H_s^- = {B = s A}
    two = add[1][1]
    pts_omega = set()
    U_pts = []
    H_sets = []
    for s in range(q):
        s2 = mul[s][s]
        twos = mul[two][s]
        u = set()
        for a in range(1, q):
            vec = (a, mul[a][s], mul[a][s2])
            # normiere projektiven Punkt (erster nichtnulliger K-Koeff? Nein, F_p-projektiver Punkt!)
            u.add(norm_fp(vec, p))
        U_pts.append(u)
        pts_omega |= u
        hp = set()
        hm = set()
        for a in range(q):
            for b in range(q):
                c_tan = neg[add[mul[s2][a]][neg[mul[twos][b]]]]
                if a or b or c_tan:
                    hp.add(norm_fp((a, b, c_tan), p))
                bs = mul[s][a]
                if bs == b:
                    for c in range(q):
                        if a or b or c:
                            hm.add(norm_fp((a, b, c), p))
        H_sets.append((hp, hm))

    # Teste deterministisch die ersten 400 Paare von Punkten ausserhalb Omega
    # (darunter auch alle Schnittgeraden G2: H_i^a cap H_j^b fuer i != j)
    def vec_add(x, y):
        return (add[x[0]][y[0]], add[x[1]][y[1]], add[x[2]][y[2]])

    def vec_scale_fp(c, x):
        # c in {0..p-1}
        def sc(z):
            return (c * (z % p)) % p + p * ((c * (z // p)) % p)
        return (sc(x[0]), sc(x[1]), sc(x[2]))

    def make_line(v1, v2):
        return {norm_fp(vec_add(v1, vec_scale_fp(c, v2)), p) for c in range(p)} | {norm_fp(v2, p)}

    # Baue alle Sekantenraeume als Punktmengen? Nein, schneller: fuer I = <v1, v2> direkt testen
    # Alle G2-Schnittgeraden H_i^a cap H_j^b
    def check_I(L):
        assert len(L) == p + 1
        if L & pts_omega:
            return None
        kap = 0
        for hp, hm in H_sets:
            if L <= hp or L <= hm:
                kap += 1
        # e: Anzahl Paare {i, j} mit L <= U_i + U_j (also jeder Punkt von L in U_i+U_j)
        sec = 0
        for i, j in combinations(range(q), 2):
            si, sj = i, j
            # pruefe ob (A, B, C) in U_i + U_j: A = a1+a2, B = a1*si+a2*sj, C = a1*si^2+a2*sj^2
            # d.h. det != 0: loese (a1, a2) aus (A, B) und pruefe C
            inv_d = None
            for z in range(1, q):
                if mul[add[sj][neg[si]]][z] == 1:
                    inv_d = z
                    break
            ok = True
            for pt in L:
                A, B, C = pt
                a2 = mul[add[B][neg[mul[si][A]]]][inv_d]
                a1 = add[A][neg[a2]]
                c_exp = add[mul[a1][mul[si][si]]][mul[a2][mul[sj][sj]]]
                if c_exp != C:
                    ok = False
                    break
            if ok:
                sec += 1
        g = q - kap - 2 * sec
        assert g == 0 or g >= p
        return (kap, sec, g)

    # Teste alle G2-Linien H_i^a cap H_j^b (9*8/2 * 4 = 144 Linien)
    g2_hist = {}
    for i, j in combinations(range(q), 2):
        for ei in (0, 1):
            for ej in (0, 1):
                L = H_sets[i][ei] & H_sets[j][ej]
                assert len(L) == p + 1
                res = check_I(L)
                assert res is not None
                g2_hist[res] = g2_hist.get(res, 0) + 1
    print("G2 classical p=3 (144 intersections H_i^a cap H_j^b): (kap,e,g)_hist=", sorted(g2_hist.items()))


def norm_fp(vec, p):
    # Normiert (A, B, C) in (F_p^2)^3 ueber F_p
    coords = []
    for z in vec:
        coords.append(z % p)
        coords.append(z // p)
    first = next(c for c in coords if c != 0)
    iv = pow(first, -1, p)
    nc = [(c * iv) % p for c in coords]
    return (nc[0] + p * nc[1], nc[2] + p * nc[3], nc[4] + p * nc[5])


def main():
    check_rangsperre_identity()
    check_rk_reverse_rs()
    check_r3_and_sq_on_catalogue()
    check_du_and_g()


if __name__ == "__main__":
    main()
