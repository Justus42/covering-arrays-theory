"""Prüfrechnung zur Abnahme von PR #251 (IDEEN-FERN, P5), Claude 08.12.2026.

Eigener Code, unabhängig von scripts/fernziel/fern/. Gruppen als Permutationen.
Teil A: kleinstes q mit S·b·S = G für alle b (vollständige Suche, 1 ∈ S o.B.d.A.,
        da (gS) b (gS) = g·S(bg)S) für AGL(1,3) = S_3, AGL(1,4) ≅ A_4, AGL(1,5).
        Bericht §9.3: q_min = 4, 5, 7.
Teil C: Satz H3 an C_lin (q = 3, 5).
Teil B: Satz G3 an Diedergruppen D_m (Ordnung 2m, abelsche Untergruppe vom Index 2):
        q_min² ≥ 2|G| = 4m, also |G| ≤ q_min²/2.
Aufruf: python3 r3r4_abnahme_251.py <ausgabedatei>
"""
import itertools, sys


def closure(gens):
    n = len(gens[0]); e = tuple(range(n))
    G = {e}; frontier = [e]
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                x = tuple(g[h[i]] for i in range(n))
                if x not in G:
                    G.add(x); new.append(x)
        frontier = new
    return sorted(G)


def affine(p):
    g = next(g for g in range(2, p) if len({pow(g, k, p) for k in range(p - 1)}) == p - 1)
    return closure([tuple((x + 1) % p for x in range(p)), tuple((g * x) % p for x in range(p))])


def a4():
    return [p for p in itertools.permutations(range(4))
            if sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0]


def dihedral(m):
    return closure([tuple((x + 1) % m for x in range(m)), tuple((-x) % m for x in range(m))])


def q_min(G):
    idx = {g: i for i, g in enumerate(G)}
    n = len(G[0]); N = len(G)
    mul = [[idx[tuple(a[b[i]] for i in range(n))] for b in G] for a in G]
    e = idx[tuple(range(n))]
    others = [i for i in range(N) if i != e]
    for q in range(2, N + 1):
        if q * q < N:
            continue
        for rest in itertools.combinations(others, q - 1):
            S = (e,) + rest
            ok = True
            for b in range(N):
                Sb = {mul[s][b] for s in S}
                if len({mul[x][t] for x in Sb for t in S}) != N:
                    ok = False; break
            if ok:
                return q, S
    return None, None


def main(out):
    L = ["Teil A: AGL(1,s), kleinstes q mit S b S = G für alle b"]
    for name, G in [("AGL(1,3)=S3", affine(3)), ("AGL(1,4)=A4", a4()), ("AGL(1,5)", affine(5))]:
        q, S = q_min(G)
        L.append(f"{name}: |G|={len(G)}, q_min={q}, |G|/q_min^2={len(G)/q/q:.3f}")
        print(L[-1], flush=True)
    L.append("Teil B: Diedergruppen (Satz G3: |G| <= q^2/2)")
    for m in (3, 4, 5, 6, 7):
        G = dihedral(m)
        q, S = q_min(G)
        L.append(f"D_{m}: |G|={len(G)}, q_min={q}, 2|G| <= q_min^2: {2*len(G) <= q*q}")
        print(L[-1], flush=True)
    open(out, "w").write("\n".join(L) + "\n")




def teil_c(out):
    """Satz H3 an C_lin, q = 3, 5 (prim), n = q + 2: |A| = q^(n-2), E = (q-1) q^(q-1),
    leere Flächen nur in Orientierung {j0, k0} (die beiden Spalten mit gleichem Punkt)."""
    L = ["Teil C: Satz H3 (C_lin)"]
    for q in (3, 5):
        n = q + 2
        pts = [(1, a) for a in range(q)] + [(0, 1)]
        h = pts + [pts[0]]                       # Spalten 0 und n-1 doppelt
        A = {w for w in itertools.product(range(q), repeat=n)
             if all(sum(w[i] * h[i][c] for i in range(n)) % q == 0 for c in range(2))}
        empty = {}
        for j, k in itertools.combinations(range(n), 2):
            rest = [i for i in range(n) if i not in (j, k)]
            proj = {tuple(w[i] for i in rest) for w in A}
            empty[(j, k)] = q ** (n - 2) - len(proj)
        E = sum(empty.values())
        nz = {o: e for o, e in empty.items() if e}
        L.append(f"q={q}: |A|={len(A)} (q^(n-2)={q**(n-2)}), E={E} (Soll {(q-1)*q**(q-1)}), "
                 f"leere Flächen nur in {list(nz)}")
    open(out, "a").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1])
    teil_c(sys.argv[1])
