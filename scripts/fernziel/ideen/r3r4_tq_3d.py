"""Prüfrechnung zur Abnahme R3_TQ_3D_REICHWEITE (ChatGPT), Claude 08.12.2026. Eigener Code.

Teil L: lokale Lemmata an Zufallsmengen S ⊂ [q]^3 (q = 3, 4, 5) und an S_1 (R8):
        (2) W_S = Σ a_v b_v − 3(|S| + T_S) = X_S − 3T_S = q(3k+e) − Z_S − 3T_S,
        (3) W_S = ½ Σ_Kanten |N Δ N|, (4) W_S ≤ Q|S| + C_q Z_S, (10) Z_S + Qe ≥ 3(Q−k)_+ k.
Teil G: globale Aussagen an 9 Mengen (C_lin q=3,4,5; Parität q=3,4; vier ca-tools-Arrays):
        (17) Identität je Fläche, (18) Z ≥ A_q(nd − P_1) (nur n = q+2), (14) Σ_S T̃_S = qG,
        (13) Z + G + QE ≥ γ_q qJd (nur n = q+2).
Teil S: Schranke (20) exakt als Bruch/Wurzel für q = 3..9, Vergleich mit B2-Werten.
Aufruf: python3 r3r4_tq_3d.py <ausgabe> <array.txt q> ...
"""
import itertools, sys, os, runpy, random
from math import comb, sqrt, ceil
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
c_lin = runpy.run_path(os.path.join(HERE, "r3r4_tq_flach.py"))["c_lin"]
parity = runpy.run_path(os.path.join(HERE, "r3r4_tq_k4a.py"))["parity"]


def local(S, q):
    S = set(S); Q = q - 1
    k = len(S) - q
    # Ebenen: Klasse ax (fest), Knoten (ax, v)
    nodes = {}
    e = 0; Z = 0; X = 0; sum_ab = 0
    for ax in range(3):
        o = [c for c in range(3) if c != ax]
        for v in range(q):
            pts = [p for p in S if p[ax] == v]
            m = len(pts)
            if m == 0:
                e += 1; nodes[(ax, v)] = (0, set(), set()); continue
            A = {p[o[0]] for p in pts}; Bv = {p[o[1]] for p in pts}
            nodes[(ax, v)] = (m, A, Bv)
            X += len(A) * len(Bv) - m; Z += q * (m - 1) - (len(A) * len(Bv) - m)
            sum_ab += len(A) * len(Bv)
    # T_S
    l01 = {(p[0], p[1]) for p in S}; l02 = {(p[0], p[2]) for p in S}; l12 = {(p[1], p[2]) for p in S}
    T = sum(1 for c in itertools.product(range(q), repeat=3)
            if c not in S and (c[0], c[1]) in l01 and (c[0], c[2]) in l02 and (c[1], c[2]) in l12)
    # Kanten und (3)
    def nb(ax, v, third):
        m, A, Bv = nodes[(ax, v)]
        o = [c for c in range(3) if c != ax]
        return A if o[0] == third else Bv
    edges = set()
    for p in S:
        for (i, j) in ((0, 1), (0, 2), (1, 2)):
            edges.add((i, p[i], j, p[j]))
    W3 = Fraction(0)
    for (i, vi, j, vj) in edges:
        c = 3 - i - j
        W3 += len(nb(i, vi, c) ^ nb(j, vj, c))
    W3 /= 2
    W = sum_ab - 3 * (len(S) + T)
    Cq = Fraction(q + 1, q - 1)
    return dict(k=k, e=e, Z=Z, X=X, T=T, W=W,
                ok2=(W == X - 3 * T == q * (3 * k + e) - Z - 3 * T), ok3=(W3 == W),
                ok4=(W <= Q * len(S) + Cq * Z), ok10=(Z + Q * e >= 3 * max(Q - k, 0) * k))


def teil_L(L):
    rng = random.Random(20261208)
    for q in (3, 4, 5):
        cells = list(itertools.product(range(q), repeat=3)); bad = {2: 0, 3: 0, 4: 0, 10: 0}; nmax = 0
        for trial in range(4000 if q < 5 else 1500):
            dens = rng.choice([1 / q, 1.5 / q, 2 / q, 0.3, 0.5, 0.7])
            S = [c for c in cells if rng.random() < dens]
            r = local(S, q)
            for key in bad:
                bad[key] += not r[f"ok{key}"]
            nmax += 1
        L.append(f"L: q={q}, {nmax} Zufallsmengen: Verstöße (2) {bad[2]}, (3) {bad[3]}, (4) {bad[4]}, (10) {bad[10]}")
        S1 = [(0, b, b) for b in range(q)] + [(a, a, a) for a in range(1, q)]
        r = local(S1, q)
        L.append(f"   S_1 q={q}: k={r['k']}, e={r['e']}, X={r['X']}, Z={r['Z']}, T={r['T']} "
                 f"(Soll k=q−1, X=qk, Z=2qk, T=0: {r['k']==q-1 and r['X']==q*r['k'] and r['Z']==2*q*r['k'] and r['T']==0})")
        print("\n".join(L[-2:]), flush=True)


def gamma_q(q):
    s = (q - 1) / q
    r = s / 12 * (3 + s + sqrt((3 + s) ** 2 + 24))
    return s - r


def teil_G(L, sets):
    for name, A, q in sets:
        n = len(A[0]); B = q ** (n - 2); J = comb(n, 2); N = len(A); d = N - B; Q = q - 1
        Aset = set(A); occ = [set(w[:i] + w[i + 1:] for w in A) for i in range(n)]
        Z = E = 0; ok17 = True; rep = 0
        for i, j in itertools.combinations(range(n), 2):
            rest = [k for k in range(n) if k not in (i, j)]
            faces = {}
            for w in A:
                faces.setdefault(tuple(w[k] for k in rest), []).append((w[i], w[j]))
            E += B - len(faces)
            for pts in faces.values():
                m = len(pts); a = len({x for x, _ in pts}); b = len({y for _, y in pts})
                dl = q * (m - 1) - (a * b - m); Z += dl
                rhs = Fraction(q + 1, 2) * ((m - a) + (m - b)) + Fraction((a - 1) * (q - b) + (b - 1) * (q - a), 2)
                ok17 &= (rhs == dl); rep += (m - a) + (m - b)
        P1 = sum(len(o) - B for o in occ)
        ok_rep = rep == (n - 1) * (n * d - P1)
        G = 0; Tt = Fraction(0); H0 = 0
        for w in itertools.product(range(q), repeat=n):
            if w in Aset:
                continue
            D = sum(1 for i in range(n) if w[:i] + w[i + 1:] in occ[i])
            if D == 0:
                H0 += 1
            else:
                G += comb(D - 1, 2)
            if D >= 3:
                Tt += comb(D, 3) * Fraction(3 * q, D)
        ok14 = Tt == q * G
        line = f"G: {name}: d={d} E={E} Z={Z} G={G} P1={P1} | (17) {ok17}, Wiederholungssumme {ok_rep}, (14) {ok14}"
        if n == q + 2:
            Aq = Fraction((q + 1) ** 2, 2)
            ok18 = Z >= Aq * (n * d - P1)
            g = gamma_q(q)
            ok13 = Z + G + Q * E >= g * q * J * d - 1e-9
            line += f", (18) {ok18}, (13) {ok13} [(Z+G+QE)/(qJd) = {((Z+G+Q*E)/(q*J*d)) if d else 'd=0'}; γ_q={g:.6f}]"
        L.append(line); print(line, flush=True)


def teil_S(L):
    b2 = {4: 22, 5: 170, 7: 25095}
    for q in range(3, 10):
        n = q + 2; B = q ** q; J = comb(n, 2)
        g = gamma_q(q); th = 1 - 2 * q / (q + 1) ** 2; Gam = th * g + 2 / (q + 1)
        den = q * J * (1 - Gam) + q + 1
        val = (q - 1) * B / den
        L.append(f"S: q={q}: γ_q={g:.6f}, Γ_q={Gam:.6f}, Nenner={den:.6f}, (q−1)B/Nenner={val:.4f}, Schranke d ≥ {ceil(val - 1e-9)}"
                 + (f", B2: {b2[q]}" if q in b2 else ""))
    print("\n".join(L[-7:]), flush=True)


def main(argv):
    out = argv[0]; L = []
    teil_L(L)
    sets = [(f"C_lin q={q}", c_lin(q), q) for q in (3, 4, 5)] + [(f"Parität q={q}", parity(q), q) for q in (3, 4)]
    for path, q in zip(argv[1::2], argv[2::2]):
        A = [tuple(int(x) for x in ln.split()) for ln in open(path) if ln.strip()]
        sets.append((path.split("/")[-1], A, int(q)))
    teil_G(L, sets)
    teil_S(L)
    open(out, "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
