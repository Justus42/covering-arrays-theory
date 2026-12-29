"""G3: Satz E (Nachtrag 360, §1) - Identitaeten und Ungleichungen an kleinen Fensterarrays.
(a) Matrixidentitaet (A+2I)(A-(q-2)I) = (q^2-q+2)I + 2A + 2A_2 und M0 >= 0 fuer H(5,3) voll;
    Eigenwertluecke und Konstanteneigenwert in geschlossener Form fuer q <= 60.
(b) Eigenes geradeneinfaches blockierendes S (Summe-null-Code, entbehrliche Zeilen entfernt; Reihenfolge
    absteigend lexikographisch, also anders als Astra) fuer q = 3, 4:
    (1a), (1b), 2P2 <= q C(q+2,2) d, exakte Marginalidentitaet Pr(Y_e = lam) = c_{e,lam}/d,
    Subadditivitaet sum_e D(X_e) <= D(X) fuer eine feste Paarung und die drei Verteilungen,
    Schichtzaehlungen: erhaltene Matchingkanten <= M(T) (Matching), Abstand-2-Paare je Schicht."""
import itertools
import math
from fractions import Fraction
import numpy as np


def hamming_check(q):
    n = q + 2
    pts = list(itertools.product(range(q), repeat=n))
    N = len(pts)
    idx = {w: k for k, w in enumerate(pts)}
    A = np.zeros((N, N), dtype=np.int64)
    A2 = np.zeros((N, N), dtype=np.int64)
    arr = np.array(pts)
    for k in range(N):
        d = (arr != arr[k]).sum(axis=1)
        A[k] = (d == 1)
        A2[k] = (d == 2)
    I = np.eye(N, dtype=np.int64)
    lhs = (A + 2 * I) @ (A - (q - 2) * I)
    rhs = (q * q - q + 2) * I + 2 * A + 2 * A2
    B = q ** q
    ev = np.linalg.eigvalsh(lhs.astype(float) - q * (q + 1) / B * np.ones((N, N)))
    return bool((lhs == rhs).all()), float(ev.min())


def eig_closed(qmax):
    ok = True
    for q in range(3, qmax + 1):
        lam = [(q + 2) * (q - 1) - q * j for j in range(q + 3)]
        ok &= all(not (-2 < l < q - 2) for l in lam)
        ok &= (lam[0] + 2) * (lam[0] - q + 2) == q ** 3 * (q + 1)
        ok &= all((l + 2) * (l - q + 2) >= 0 for l in lam)
    return ok


def baue_S(q):
    n = q + 2
    S = [w for w in itertools.product(range(q), repeat=n) if sum(w) % q == 0]
    pairs = list(itertools.combinations(range(n), 2))
    occ = {}
    def key(w, pr):
        return (pr, tuple(w[a] for a in range(n) if a not in pr))
    for w in S:
        for pr in pairs:
            occ[key(w, pr)] = occ.get(key(w, pr), 0) + 1
    keep = []
    for w in sorted(S, reverse=True):
        if all(occ[key(w, pr)] >= 2 for pr in pairs):
            for pr in pairs:
                occ[key(w, pr)] -= 1
        else:
            keep.append(w)
    # Kontrolle blockierend
    for pr in pairs:
        proj = {tuple(w[a] for a in range(n) if a not in pr) for w in keep}
        assert len(proj) == q ** q
    return sorted(keep)


def D_def(probs, naxes, q):
    H = -sum(p * math.log(p) for p in probs if p > 0)
    return naxes * math.log(q) - H


def marg(dist, axes):
    out = {}
    for w, pr in dist.items():
        k = tuple(w[a] for a in axes)
        out[k] = out.get(k, 0) + pr
    return out


def satz_e(q):
    n = q + 2
    B, Q = q ** q, q ** (q - 2)
    S = baue_S(q)
    d = len(S) - B
    # Abstand
    Sarr = np.array(S)
    P2 = 0
    edges = []
    for k in range(len(S)):
        dd = (Sarr[k + 1:] != Sarr[k]).sum(axis=1)
        assert dd.size == 0 or dd.min() >= 2
        for m in np.nonzero(dd == 2)[0]:
            edges.append((k, k + 1 + int(m)))
    P2 = len(edges)
    # maximales (inklusionsmaximales) Matching, gierig
    used = set()
    mt = []
    for a, b in edges:
        if a not in used and b not in used:
            used |= {a, b}
            mt.append((a, b))
    m = len(mt)
    c1a = 4 * P2 >= len(S) * (Fraction(q * (q + 1) * len(S), B) - (q * q - q + 2))
    c1a2 = 2 * P2 >= (q - 1) * B
    c1b = m >= Fraction((q - 1) * B, q * (q + 1)) + Fraction(d, 2)
    cfl = 2 * P2 <= q * math.comb(n, 2) * d
    # (1) Projektion auf die Achsen 0..q-1 (Achsen q, q+1 gestrichen)
    proj = {}
    for w in S:
        z = w[:q]
        proj[z] = proj.get(z, 0) + 1
    assert len(proj) == q ** q
    Y = {z: Fraction(cnt - 1, d) for z, cnt in proj.items() if cnt > 1}
    exakt = True
    for e in itertools.combinations(range(q), 2):
        for lam in itertools.product(range(q), repeat=2):
            T = [w for w in S if (w[e[0]], w[e[1]]) == lam]
            c = len(T) - Q
            pr = sum(v for z, v in Y.items() if (z[e[0]], z[e[1]]) == lam)
            exakt &= (pr == Fraction(c, d))
    # Subadditivitaet fuer eine feste Paarung (Achsen 0-1, 2-3, ...)
    def subadd(dist, naxes):
        Dx = D_def(dist.values(), naxes, q)
        tot = 0.0
        for k in range(0, naxes - 1, 2):
            tot += D_def(marg(dist, (k, k + 1)).values(), 2, q)
        return tot <= Dx + 1e-8, Dx
    sY, DY = subadd({z: float(v) for z, v in Y.items()}, q)
    X2 = {S[a]: 1.0 / m for a, b in mt}
    s2, D2 = subadd(X2, n)
    X3 = {}
    for a, b in edges:
        X3[S[a]] = X3.get(S[a], 0) + 1.0 / P2
    s3, D3 = subadd(X3, n)
    # Schichten: erhaltene Matchingkanten bilden Matching der Schicht; erhaltene Abstand-2-Kanten = P2(T)
    schicht_ok = True
    verlust = Fraction(0)
    for e in itertools.combinations(range(n), 2):
        for lam in itertools.product(range(q), repeat=2):
            T = [k for k in range(len(S)) if (S[k][e[0]], S[k][e[1]]) == lam]
            Ts = set(T)
            kept_m = [(a, b) for a, b in mt if a in Ts and b in Ts]
            kept_e = [(a, b) for a, b in edges if a in Ts and b in Ts]
            # P2 der Schicht direkt
            P2T = 0
            for x, y in itertools.combinations(T, 2):
                if sum(S[x][t] != S[y][t] for t in range(n) if t not in e) == 2:
                    P2T += 1
            schicht_ok &= (len(kept_e) == P2T)
        lost = sum(1 for a, b in mt if any(S[a][t] != S[b][t] for t in e))
        verlust += Fraction(lost, m)
    verlust /= math.comb(n, 2)
    erwartet = 1 - Fraction(math.comb(q, 2), math.comb(n, 2))
    print(f"q={q}: |S|={len(S)} d={d} P2={P2} Matching(gierig)={m}")
    print(f"  (1a) 4P2 >= |S|(q(q+1)|S|/B-(q^2-q+2)): {c1a}; P2 >= (q-1)B/2: {c1a2}; (1b): {c1b}; 2P2 <= q C(q+2,2) d: {cfl}")
    print(f"  Pr(Y_e=lam) = c_(e,lam)/d exakt fuer alle e in der Projektion: {exakt}")
    print(f"  Subadditivitaet (feste Paarung): Y {sY} (D={DY:.4f}), Matchingenden {s2} (D={D2:.4f}), Kantenanfaenge {s3} (D={D3:.4f})")
    print(f"  erhaltene Abstand-2-Kanten = P2(Schicht) fuer alle (e,lam): {schicht_ok}")
    print(f"  mittlerer Matchingverlust {verlust} = 1 - C(q,2)/C(q+2,2) = {erwartet}: {verlust == erwartet}")


def main():
    print("== G3 Satz E ==")
    ok, mn = hamming_check(3)
    print(f"H(5,3): Matrixidentitaet {ok}, min Eigenwert M0 = {mn:.2e} (>= -1e-9: {mn >= -1e-9})")
    print(f"Eigenwertluecke (-2,q-2) leer und Konstanteneigenwert q^3(q+1), q=3..60: {eig_closed(60)}")
    satz_e(3)
    satz_e(4)


if __name__ == "__main__":
    main()
