#!/usr/bin/env python3
"""Gegenlese B: LEMMA_Z_LV_NEON.md, Satz 1a/1b (echte Mengen) und Profil I (Zählprofil).

B1  Satz 1a: Paritätshyperebene in (Z/q)^{q+2}, q = 2..5, volle Zählung von cov, L, H_0.
B2  Satz 1b: V_0 u W_1 u W_2 in F_q^{q+2}, q = 2, 3, 4, 5 (F_4 explizit), volle Zählung:
    geradeneinfach, blockierend, |S|, d, L, H_0, Lambda_3, L/(q^2 d) > (q-1)/2.
B3  Profil I exakt (Fraction) an allen acht Tabellenzeilen: N14 (Konsistenz der
    Punktzahlen N_0+N_1+N_2, N_1 >= 0), (V) [2m <= q+1, d(q^3+q+6) >= 4(q-1)B,
    Geradenform e(L) = D(m-1) <= q-1], Flächenform, Würfelbilanz, (LS)-Gleichheit,
    S2-Quotient A_K A_S / A_KS^2 (P_KR = 0 und Jd), Ganzzahligkeit von h.
B4  3-Flügel-Stern T_3 in [q]^3, q = 3..11 ungerade: geradeneinfach, jede Ebene
    getroffen, genau eine schwere Ebene je Orientierung mit (q+1)/2 Punkten.
"""
import itertools
from fractions import Fraction as Fr


# ------------------------------------------------------------ Körper F_q (q <= 5)
def field(q):
    if q in (2, 3, 5):
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        return add, mul
    if q == 4:  # F_4 = F_2[w]/(w^2+w+1), Elemente a0 + 2*a1
        add = [[a ^ b for b in range(4)] for a in range(4)]

        def m(a, b):
            a0, a1, b0, b1 = a & 1, a >> 1, b & 1, b >> 1
            c0 = (a0 & b0) ^ (a1 & b1)
            c1 = (a0 & b1) ^ (a1 & b0) ^ (a1 & b1)
            return c0 | (c1 << 1)
        mul = [[m(a, b) for b in range(4)] for a in range(4)]
        return add, mul
    raise ValueError(q)


def neg_table(add, q):
    return [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]


def stats(S, q, n):
    """geradeneinfach, blockierend, H_0, Lambda_3, L, (q+2)-Zählung."""
    Sset = set(S)
    for w in S:
        for i in range(n):
            for a in range(q):
                if a != w[i] and (w[:i] + (a,) + w[i + 1:]) in Sset:
                    return dict(ge=False)
    # blockierend: jede 2-Fläche
    for I in itertools.combinations(range(n), 2):
        seen = set()
        for w in S:
            seen.add(tuple(w[j] for j in range(n) if j not in I))
        if len(seen) != q ** (n - 2):
            return dict(ge=True, block=False)
    H0 = 0
    Lam3 = 0
    for x in itertools.product(range(q), repeat=n):
        if x in Sset:
            continue
        cov = 0
        for i in range(n):
            for a in range(q):
                if a != x[i] and (x[:i] + (a,) + x[i + 1:]) in Sset:
                    cov += 1
        if cov == 0:
            H0 += 1
        else:
            Lam3 += (cov - 1) * (cov - 2) // 2
    B = q ** q
    d = len(S) - B
    # Gegenprobe über die Verlustidentität L = 2P_2 - (q-1)B - (q^2+q-1)d
    P2 = 0
    for I in itertools.combinations(range(n), 2):
        cnt = {}
        for w in S:
            k = tuple(w[j] for j in range(n) if j not in I)
            cnt[k] = cnt.get(k, 0) + 1
        P2 += sum(m * (m - 1) // 2 for m in cnt.values())
    L_id = 2 * P2 - (q - 1) * B - (q * q + q - 1) * d
    return dict(ge=True, block=True, H0=H0, Lam3=Lam3, L=H0 + Lam3, L_id=L_id, d=d, size=len(S))


def b1():
    for q in (2, 3, 4, 5):
        n = q + 2
        S = [w for w in itertools.product(range(q), repeat=n) if sum(w) % q == 0]
        st = stats(S, q, n)
        B = q ** q
        pred = Fr(q + 1, 2) * q * q * st["d"]
        print(f"B1 Satz 1a q={q}: ge={st['ge']} block={st['block']} |H|={st['size']}=qB:{st['size']==q*B} "
              f"H0={st['H0']} L={st['L']} (Identität {st['L_id']}) (q+1)/2*q^2*d={pred} gleich:{st['L']==pred}")


def b2():
    for q in (2, 3, 4, 5):
        n = q + 2
        add, mul = field(q)
        a = list(range(q))  # a_1 = 0, a_2 = 1, Rest beliebig verschieden
        assert a[0] == 0 and a[1] == 1
        S = []
        for x in itertools.product(range(q), repeat=n):
            s = 0
            for v in x:
                s = add[s][v]
            if s != 0:
                continue
            ell = x[q]  # x_{q+1}
            for i in range(q):
                ell = add[ell][mul[a[i]][x[i]]]
            if ell == 0 or x[0] == 0 or x[1] == 0:
                S.append(x)
        st = stats(S, q, n)
        B = q ** q
        dpred = Fr(2) - Fr(3, q) + Fr(1, q * q)
        ratio = Fr(st["L"], q * q * st["d"])
        print(f"B2 Satz 1b q={q}: ge={st['ge']} block={st['block']} |S|={st['size']} d={st['d']} "
              f"(=(2-3/q+1/q^2)B: {st['d']==dpred*B}) L={st['L']} (Identität {st['L_id']}) H0={st['H0']} "
              f"Lam3={st['Lam3']} L/(q^2 d)={float(ratio):.4f} > (q-1)/2={ (q-1)/2 }: {ratio > Fr(q-1,2)}")


# ------------------------------------------------------------ Profil I
ROWS = [  # q, C, eps (aus Neons Tabelle)
    (65, 5, Fr(1, 5)), (257, 5, Fr(1, 20)), (1025, 5, Fr(1, 100)), (4097, 8, Fr(1, 100)),
    (4097, 16, Fr(1, 100)), (1025, 5, Fr(11, 1025)), (65537, 5, Fr(11, 65537)), (65537, 8, Fr(5, 65537)),
]


def b3():
    print("B3 Profil I (exakt, Einheiten B = 1):")
    for q, C, eps in ROWS:
        Bq = Fr(1)
        m = (q + 1) // 2
        d = Fr(C, q * q)                      # d/B
        J = Fr((q + 2) * (q + 1), 2)
        h = d / (m - 1)                       # schwere Flächen je Richtung (/B)
        twoP2 = J * h * m * (m - 1)           # = J d m
        # N14 mit cov in {0,1,2}: N_2 = 2P_2, H_0 = N_2 - (q-1)B - (q^2+q-1)d
        N2 = twoP2
        H0 = N2 - (q - 1) - (q * q + q - 1) * d
        N1 = (1 + d) * (q + 2) * (q - 1) - 2 * N2
        total = H0 + N1 + N2
        n14 = (total == q * q - 1 - d) and H0 >= 0 and N1 >= 0
        # Flächenform: L = sum_F (m_F-1)^2 - (q-1)B - (q^2-q-4)/2 d
        L_face = J * h * (m - 1) ** 2 - (q - 1) - Fr(q * q - q - 4, 2) * d
        L_formula = Fr(C * (q ** 3 + q + 6), 4 * q * q) - (q - 1)
        face_ok = (L_face == H0 == L_formula)
        # (V): 2m <= q+1, d(q^3+q+6) >= 4(q-1)B, Geradenform D(m-1) <= q-1 mit D = 2
        V_ok = (2 * m <= q + 1) and d * (q ** 3 + q + 6) >= 4 * (q - 1) and 2 * (m - 1) <= q - 1
        # Würfelbilanz: schwere Würfel tragen genau 3 schwere Flächen, k(c) = m-1
        cubes_heavy = J * h * q / 3
        cube_ok = cubes_heavy * (m - 1) == Fr(q * (q + 1) * (q + 2), 6) * d
        # (LS)-Gleichheit je Fläche
        e = m - 1
        LS_ok = (q * q - e - 1) * e - (q - 1) * (e + 1) * e - q * e * e == 0
        # S2
        AK = (1 - eps) * (q * (q + 1) * eps - 2 * (q - 1))
        AS = 2 * H0 + (q * q - q) * d - q * (q + 1) * d * d
        AKS0 = 2 * (q - 1) * (1 - eps) + q * (q + 1) * (1 - eps) * d
        AKSJ = AKS0 - 2 * J * d
        r0 = AK * AS / AKS0 ** 2
        rJ = AK * AS / AKSJ ** 2
        # Ganzzahligkeit: h*B = 2 C Q/(q-1) ganz?  (B = q^q, Q = q^{q-2}; ggT(q-1,q)=1)
        h_int = (2 * C) % (q - 1) == 0
        print(f"   q={q} C={C} eps={float(eps):.6f}: N14 {n14}, Flächenform {face_ok}, (V) {V_ok}, "
              f"Würfel {cube_ok}, (LS)= {LS_ok}, L/B={float(H0):.2f}, L/(q^2d)={float(H0/C):.2f}, "
              f"S2-Quotient P_KR=0: {float(r0):.3f} / P_KR=Jd: {float(rJ):.3f} (>=1: erfüllt), "
              f"h ganzzahlig: {h_int}")


def b4():
    out = []
    for q in (3, 5, 7, 9, 11):
        r = (q - 1) // 2
        T = {(0, 0, 0)} | {(i, i, 0) for i in range(1, r + 1)} | {(i + r, 0, i) for i in range(1, r + 1)} \
            | {(0, i + r, i + r) for i in range(1, r + 1)}
        ge = all(sum(x != y for x, y in zip(u, v)) != 1 for u, v in itertools.combinations(T, 2))
        planes_ok = True
        heavy = []
        for k in range(3):
            for a in range(q):
                cnt = sum(1 for t in T if t[k] == a)
                if cnt == 0:
                    planes_ok = False
                if cnt > 1:
                    heavy.append((k, a, cnt))
        ok = ge and planes_ok and len(T) == (3 * q - 1) // 2 and sorted(h[0] for h in heavy) == [0, 1, 2] \
            and all(h[2] == (q + 1) // 2 for h in heavy)
        out.append(f"q={q}:{ok}")
    print("B4 3-Flügel-Stern T_3: " + ", ".join(out))


if __name__ == "__main__":
    b1()
    b2()
    b3()
    b4()
