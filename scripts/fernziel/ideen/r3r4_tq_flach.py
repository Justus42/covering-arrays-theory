"""Prüfrechnung zur Abnahme R3_TQ_UNTEN (ChatGPT), Claude 08.12.2026.

Für A ⊂ [q]^n (n = t+2) werden exakt gezählt: m_F, a_F, b_F je 2-Fläche, X = Σ(a_F b_F − m_F),
Σ M_F, E, H_0, R_L. Geprüft: (1) Σ M_F = J d + E; (1') X ≥ (n(q−1)+1−q²)B − (n−1)d + H_0
(bei n = q+2: (q−1)B − (q+1)d + H_0; nur bei |π_i(A)| ≥ B); Lemma 1 je Fläche; Lemma 2
(Schwanzungleichung) für alle L = 1..q; flache Schranke mit C = max m_F.
Eingaben: Tabellen-Arrays aus ca-tools (Pfad als Argument) und C_lin (q = 3, 4, 5).
Aufruf: python3 r3r4_tq_flach.py <ausgabe> <array.txt q> ...
"""
import itertools, sys
from math import comb, ceil


def stats(A, q, n):
    B = q ** (n - 2); J = comb(n, 2); d = len(A) - B
    Aset = set(A)
    X = SM = E = 0; mF = []; lemma1 = True
    for i, j in itertools.combinations(range(n), 2):
        rest = [k for k in range(n) if k not in (i, j)]
        faces = {}
        for w in A:
            faces.setdefault(tuple(w[k] for k in rest), []).append((w[i], w[j]))
        E += B - len(faces)
        for pts in faces.values():
            m = len(pts); a = len({x for x, _ in pts}); b = len({y for _, y in pts})
            X += a * b - m; SM += m - 1; mF.append(m)
            lemma1 &= (a * b - m <= min(m, q) * (m - 1))
    # H_0 und Projektionen
    proj_ok = all(len({w[:i] + w[i + 1:] for w in A}) >= B for i in range(n))
    H0 = 0
    for w in itertools.product(range(q), repeat=n):
        if w in Aset:
            continue
        if not any(w[:i] + (x,) + w[i + 1:] in Aset for i in range(n) for x in range(q) if x != w[i]):
            H0 += 1
    return dict(B=B, J=J, d=d, X=X, SM=SM, E=E, mF=mF, lemma1=lemma1, proj_ok=proj_ok, H0=H0)


def check(name, A, q, n, L_out):
    s = stats(A, q, n)
    B, J, d, X, E, H0 = s["B"], s["J"], s["d"], s["X"], s["E"], s["H0"]
    rhs = (n * (q - 1) + 1 - q * q) * B
    ok1 = s["SM"] == J * d + E
    ok1b = X >= rhs - (n - 1) * d + H0 if s["proj_ok"] else None
    tails = []
    for L in range(1, q + 1):
        R = sum(m - 1 for m in s["mF"] if m > L)
        lhs = (L * J + n - 1) * d + L * E + (q - L) * R
        tails.append((L, R, lhs - rhs - H0))
    C = max(s["mF"]); Lc = min(C, q)
    flat = ceil((rhs + H0) / (Lc * J + n - 1)) if E == 0 else None
    hist = {m: s["mF"].count(m) for m in sorted(set(s["mF"]))}
    L_out.append(f"{name}: q={q} n={n} N={len(A)} d={d} E={E} H0={H0} X={X} | (1) {ok1}, (1') {ok1b}, "
                 f"Lemma1 {s['lemma1']} | m_F-Histogramm {hist}")
    L_out.append("   Schwanz (3): " + ", ".join(f"L={L}: R_L={R}, Reserve={r}" for L, R, r in tails)
                 + f" | alle >= 0: {all(r >= 0 for _, _, r in tails)}")
    if flat is not None:
        L_out.append(f"   flache Schranke mit C = max m_F = {C}: d >= {flat}  (tatsächlich {d})")
    print("\n".join(L_out[-3:]), flush=True)


def c_lin(q):
    n = q + 2
    # F_q für q prim (3, 5); q = 4 über F_4 = {0,1,a,a+1}
    if q == 4:
        add = lambda x, y: x ^ y
        mul_t = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
        mul = lambda x, y: mul_t[x][y]
    else:
        add = lambda x, y: (x + y) % q
        mul = lambda x, y: (x * y) % q
    pts = [(1, a) for a in range(q)] + [(0, 1)]
    h = pts + [pts[0]]
    A = []
    for w in itertools.product(range(q), repeat=n):
        s0 = s1 = 0
        for i in range(n):
            s0 = add(s0, mul(w[i], h[i][0])); s1 = add(s1, mul(w[i], h[i][1]))
        if s0 == 0 and s1 == 0:
            A.append(w)
    return A


def main(argv):
    out = argv[0]; L = []
    for q in (3, 4, 5):
        check(f"C_lin q={q}", c_lin(q), q, q + 2, L)
    for path, q in zip(argv[1::2], argv[2::2]):
        q = int(q)
        A = [tuple(int(x) for x in ln.split()) for ln in open(path) if ln.strip()]
        check(path.split("/")[-1], A, q, len(A[0]), L)
    open(out, "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
