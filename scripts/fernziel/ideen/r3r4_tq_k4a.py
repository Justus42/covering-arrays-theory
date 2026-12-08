"""Prüfrechnung zu R3_TQ_KONSTANTE (K4a, K4b, Σ T_S = U_3) und R3_TQ_ORDNUNG (O1, Muster (6)).
Claude, 08.12.2026. Eigener Code.

K4a allgemein (n = t+2): (qJ + n − 1) d + qE = (n(q−1)+1−q²) B + H_0 + q P_1 + Z + G,
bei n = q+2 ist der Faktor (q−1). Z = Σ_F (q M_F − (a_F b_F − m_F)), G = Σ_{w∉A, D≥1} C(D−1, 2),
U_3 = Σ_{w∉A} C(D,3), P_1 = Σ_i (|π_i(A)| − B).
Aufruf: python3 r3r4_tq_k4a.py <ausgabe> <array.txt q> ...
"""
import itertools, sys, runpy, os
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
c_lin = runpy.run_path(os.path.join(HERE, "r3r4_tq_flach.py"))["c_lin"]


def parity(q):
    n = q + 2
    return [w for w in itertools.product(range(q), repeat=n) if sum(w) % q == 0]


def konto(A, q):
    n = len(A[0]); B = q ** (n - 2); J = comb(n, 2); N = len(A); d = N - B
    Aset = set(A)
    Z = E = 0
    for i, j in itertools.combinations(range(n), 2):
        rest = [k for k in range(n) if k not in (i, j)]
        faces = {}
        for w in A:
            faces.setdefault(tuple(w[k] for k in rest), []).append((w[i], w[j]))
        E += B - len(faces)
        for pts in faces.values():
            m = len(pts); a = len({x for x, _ in pts}); b = len({y for _, y in pts})
            Z += q * (m - 1) - (a * b - m)
    P1 = sum(len({w[:i] + w[i + 1:] for w in A}) - B for i in range(n))
    # D(w) für alle w ∉ A über Linien-Belegung
    occ = [set(w[:i] + w[i + 1:] for w in A) for i in range(n)]
    H0 = G = U3 = 0; Dlist = {}
    for w in itertools.product(range(q), repeat=n):
        if w in Aset:
            continue
        D = sum(1 for i in range(n) if w[:i] + w[i + 1:] in occ[i])
        if D == 0:
            H0 += 1
        else:
            G += comb(D - 1, 2)
        U3 += comb(D, 3)
    lhs = (q * J + n - 1) * d + q * E
    rhs = (n * (q - 1) + 1 - q * q) * B + H0 + q * P1 + Z + G
    return dict(n=n, d=d, E=E, H0=H0, P1=P1, Z=Z, G=G, U3=U3, K4a=(lhs == rhs), K4b=(3 * U3 <= n * G))


def sum_TS(A, q):
    """Σ über alle 3-Schnitte von T_S (Außenpunkte mit Anschluss in allen drei freien Richtungen)."""
    n = len(A[0]); Aset = set(A); total = 0
    for trip in itertools.combinations(range(n), 3):
        rest = [k for k in range(n) if k not in trip]
        slices = {}
        for w in A:
            slices.setdefault(tuple(w[k] for k in rest), set()).add(tuple(w[k] for k in trip))
        for S in slices.values():
            lines = [set((p[1], p[2]) for p in S), set((p[0], p[2]) for p in S), set((p[0], p[1]) for p in S)]
            for c in itertools.product(range(q), repeat=3):
                if c in S:
                    continue
                if (c[1], c[2]) in lines[0] and (c[0], c[2]) in lines[1] and (c[0], c[1]) in lines[2]:
                    total += 1
    return total


def o1_bruteforce(q=3):
    """Lemma O1 für q = 3: keine S ⊂ [3]^3 mit allen Fasern Singleton/voll und 1 <= h <= q−1."""
    cells = list(itertools.product(range(q), repeat=3)); found = 0
    for h in range(1, q):
        size = q + (q - 1) * h
        for S in itertools.combinations(cells, size):
            ok = True
            for ax in range(3):
                for v in range(q):
                    pts = [p for p in S if p[ax] == v]
                    o = [k for k in range(3) if k != ax]
                    if len(pts) == 1:
                        continue
                    if len(pts) == q and len({p[o[0]] for p in pts}) == q and len({p[o[1]] for p in pts}) == q:
                        continue
                    ok = False; break
                if not ok:
                    break
            found += ok
    return found


def muster6(q):
    S = [(0, b, b) for b in range(q)] + [(a, a, (a + 1) % q) for a in range(1, q)]
    prof = []
    for ax in range(3):
        prof.append(sorted((sum(1 for p in S if p[ax] == v) for v in range(q)), reverse=True))
    lines_ok = all(len({p[:k] + p[k + 1:] for p in S}) == len(S) for k in range(3))
    return prof, lines_ok


def main(argv):
    out = argv[0]; L = []
    sets = [(f"C_lin q={q}", c_lin(q), q) for q in (3, 4, 5)] + [(f"Parität q={q}", parity(q), q) for q in (3, 4)]
    for path, q in zip(argv[1::2], argv[2::2]):
        A = [tuple(int(x) for x in ln.split()) for ln in open(path) if ln.strip()]
        sets.append((path.split("/")[-1], A, int(q)))
    for name, A, q in sets:
        k = konto(A, q)
        ts = sum_TS(A, q) if len(A) <= 5000 else None
        L.append(f"{name}: {k} | Σ T_S = {ts} (= U_3: {ts == k['U3'] if ts is not None else '-'})")
        print(L[-1], flush=True)
    L.append(f"O1 Brute force q=3 (h = 1, 2): Gegenbeispiele {o1_bruteforce(3)}")
    for q in (3, 4, 5):
        L.append(f"Muster (6) q={q}: Profile {muster6(q)[0]}, keine Gerade doppelt: {muster6(q)[1]}")
    print("\n".join(L[-4:]))
    open(out, "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
