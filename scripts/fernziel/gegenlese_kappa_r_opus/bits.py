"""Gegenlese kappa_r (Opus), Teil A: exakte F_2-Algebra zu Astra §2.

Eigene Umsetzung nach dem Text von LEMMA_Z_KAPPA_R_ASTRA.md §2, ohne check.py.
Affine Formen ueber F_2 werden als Python-int-Bitmasken dargestellt:
Bit 0 ist die Konstante, Bit 1 + pos*d + t ist Bit t des feinen Symbols
auf der pos-ten Achse ausserhalb von A.

Geprueft fuer jedes Paar A und jede Achse l ausserhalb von A:
  (E) eindeutige Ergaenzung: die d x d-Teilmatrix der Bedingungen auf Achse l
      ist invertierbar (daraus: Rang d, E J_A^fein = 1/L, Formel (2)).
  (G) alle r-2 Werte f^k_{A,e} sind modulo der Bedingungen gleich.
  (K) Komplementaritaet: f^k_{{i,j},i} + f^j_{{i,k},i} = 1 als affine Form.
  (P) Paare A != B: Rang der vereinigten feinen Bedingungen >= 2d
      (feiner Teil von Pr(J_A = J_B = 1) <= 1/(p q^2)).
Zusaetzlich grobe Komponente: Pr(I_T) = 1/p, Pr(I_T I_T') = 1/p^2,
Pr(J_A J_B) <= p^-3 als Rangaussagen ueber F_p.
Variante mit Zufallsfunktionalen: kleinste Bitzahl d', fuer die (E) gilt.
"""
import itertools
import random
import sys


def rank_f2(rows):
    """Rang einer Liste von int-Bitmasken ueber F_2 (ohne Konstantenbit)."""
    basis = {}
    r = 0
    for v in rows:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                r += 1
                break
    return r


def reduce_f2(v, basis):
    while v:
        h = v.bit_length() - 1
        if h in basis:
            v ^= basis[h]
        else:
            return v
    return 0


def make_basis(rows):
    basis = {}
    for v in rows:
        v = reduce_f2(v, basis)
        if v:
            basis[v.bit_length() - 1] = v
    return basis


class Scheme:
    """Feine Komponente nach Astra §2 (reserve=True) oder mit
    Zufallsfunktionalen (reserve=False, dprime Bits)."""

    def __init__(self, r, reserve=True, dprime=None, rng=None, free_bit=True):
        self.r = r
        R = list(range(r))
        self.triples = list(itertools.combinations(R, 3))
        if reserve:
            # free_bit: Bit 0 frei (erstes feines Bit fuer die Haelften),
            # sonst ist auch Bit 0 reserviert (d = 3*C(r-1,3), Astras Minimum)
            off = 1 if free_bit else 0
            self.d = 3 * len(list(itertools.combinations(range(r - 1), 3))) + off
            self.func = {}
            for l in R:
                idx = off
                for T in self.triples:
                    if l in T:
                        continue
                    for i in T:
                        self.func[(l, T, i)] = 1 << idx
                        idx += 1
                assert idx == self.d
        else:
            self.d = dprime
            self.func = {}
            for l in R:
                for T in self.triples:
                    if l in T:
                        continue
                    for i in T:
                        v = 0
                        while v == 0:
                            v = rng.getrandbits(self.d)
                        self.func[(l, T, i)] = v

    def var(self, A, l, vec):
        """Bitvektor vec (Laenge d) auf Achse l als Form im Raum von A."""
        out = [x for x in range(self.r) if x not in A]
        pos = out.index(l)
        return vec << (1 + pos * self.d)

    def u(self, A, T, i):
        f = 0
        for l in range(self.r):
            if l not in T:
                f ^= self.var(A, l, self.func[(l, T, i)])
        return f

    def f(self, A, e, k):
        i, j = A
        other = j if e == i else i
        T = tuple(sorted(A + (k,)))
        return self.u(A, T, e) ^ (1 if other > k else 0)

    def constraints(self, A):
        """Bedingungen von J_A (fein) als affine Formen; Wert 0 verlangt."""
        out = [x for x in range(self.r) if x not in A]
        cons = []
        for e in A:
            k0 = out[0]
            for k in out[1:]:
                cons.append(self.f(A, e, k0) ^ self.f(A, e, k))
        # Restliste je Achse: Komplement der benutzten Funktionale
        rest = {}
        for l in out:
            used = []
            for k in out:
                if k == l:
                    continue
                T = tuple(sorted(A + (k,)))
                used.append(self.func[(l, T, A[0])])
                used.append(self.func[(l, T, A[1])])
            basis = make_basis(used)
            if len(basis) != len(used):
                return None
            comp = []
            for t in range(self.d):
                v = 1 << t
                if reduce_f2(v, basis):
                    comp.append(v)
                    basis = make_basis(list(basis.values()) + [v])
            rest[l] = comp
        lens = {len(c) for c in rest.values()}
        assert len(lens) == 1
        for t in range(lens.pop()):
            form = 0
            for l in out:
                form ^= self.var(A, l, rest[l][t])
            cons.append(form)
        return cons

    def axis_block(self, A, form, l):
        out = [x for x in range(self.r) if x not in A]
        pos = out.index(l)
        return (form >> (1 + pos * self.d)) & ((1 << self.d) - 1)

    def check_pair(self, A):
        cons = self.constraints(A)
        if cons is None:
            return None
        out = [x for x in range(self.r) if x not in A]
        ok_E = len(cons) == self.d and all(
            rank_f2([self.axis_block(A, c, l) for c in cons]) == self.d
            for l in out)
        # (G): Differenzen f^k - f^k' liegen in der Huelle der Bedingungen
        # (Konstante mitgefuehrt: Bit 0)
        basis = make_basis(cons)
        ok_G = True
        for e in A:
            for k, k2 in itertools.combinations(out, 2):
                diff = self.f(A, e, k) ^ self.f(A, e, k2)
                if reduce_f2(diff, basis):
                    ok_G = False
        return ok_E, ok_G, cons


def full_space_form(sch, A, form):
    """Form im Raum von A -> Form im Raum aller r Achsen (r*d Variablen)."""
    out = [x for x in range(sch.r) if x not in A]
    g = form & 1
    for pos, l in enumerate(out):
        blk = (form >> (1 + pos * sch.d)) & ((1 << sch.d) - 1)
        g |= blk << (1 + l * sch.d)
    return g


def rank_fp(rows, p):
    rows = [list(x) for x in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [(x * inv) % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                fct = rows[i][c]
                rows[i] = [(a - fct * b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def coarse_checks(r, p):
    """Grobe Komponente: C = Auswertungen der Polynome vom Grad < r-4 an
    den Stellen 0..r-1 in F_p (r = 4: C = {0}).  Paritaetspruefungen von
    C|_S fuer eine Koordinatenmenge S = Kern der Projektion; die
    Bedingung 'x_S passt zu C' hat Kodimension |S| - dim C|_S."""
    k = r - 4
    G = [[pow(a, e, p) for a in range(r)] for e in range(k)]  # k x r

    def codim(S):
        if k == 0:
            return len(S)
        sub = [[row[s] for s in S] for row in G]
        return len(S) - rank_fp(sub, p)

    R = range(r)
    comp = lambda X: tuple(x for x in R if x not in X)
    T3 = list(itertools.combinations(R, 3))
    P2 = list(itertools.combinations(R, 2))
    ok_I = all(codim(comp(T)) == 1 for T in T3)

    def joint(S1, S2):
        # Kodimension der Bedingung 'x_S1 in C|_S1 und x_S2 in C|_S2':
        # Dimension der Loesungen in F_p^r minus ... ueber Dualraum:
        # Pruefvektoren von C|_S, eingebettet in F_p^r.
        def checks(S):
            # Basis des Orthogonalraums von C|_S in F_p^S, eingebettet
            n = len(S)
            if k == 0:
                rows = []
                for t, s in enumerate(S):
                    v = [0] * r
                    v[s] = 1
                    rows.append(v)
                return rows
            sub = [[row[s] for s in S] for row in G]
            # Nullraum von sub (k x n) durch Brute-force-freie Elimination
            rows = []
            M = [list(x) for x in sub]
            # Gauss auf M, freie Variablen bestimmen
            piv_cols = []
            rk = 0
            for c in range(n):
                pv = None
                for i in range(rk, len(M)):
                    if M[i][c] % p:
                        pv = i
                        break
                if pv is None:
                    continue
                M[rk], M[pv] = M[pv], M[rk]
                inv = pow(M[rk][c], p - 2, p)
                M[rk] = [(x * inv) % p for x in M[rk]]
                for i in range(len(M)):
                    if i != rk and M[i][c] % p:
                        fct = M[i][c]
                        M[i] = [(a - fct * b) % p for a, b in zip(M[i], M[rk])]
                piv_cols.append(c)
                rk += 1
            free = [c for c in range(n) if c not in piv_cols]
            for fc in free:
                v = [0] * n
                v[fc] = 1
                for i, pc in enumerate(piv_cols):
                    v[pc] = (-M[i][fc]) % p
                w = [0] * r
                for t, s in enumerate(S):
                    w[s] = v[t]
                rows.append(w)
            return rows
        rows = checks(S1) + checks(S2)
        return rank_fp(rows, p)

    ok_II = all(joint(comp(T), comp(T2)) == 2
                for T, T2 in itertools.combinations(T3, 2))
    ok_J = all(codim(comp(A)) == 2 for A in P2)
    ok_JJ = all(joint(comp(A), comp(B)) >= 3
                for A, B in itertools.combinations(P2, 2))
    return ok_I, ok_II, ok_J, ok_JJ


def run_scheme(sch):
    R = range(sch.r)
    P2 = list(itertools.combinations(R, 2))
    allE = allG = True
    cons = {}
    for A in P2:
        res = sch.check_pair(A)
        if res is None:
            return None
        ok_E, ok_G, c = res
        allE &= ok_E
        allG &= ok_G
        cons[A] = c
    # (K)
    allK = True
    nK = 0
    for T in sch.triples:
        for i in T:
            j, k = [x for x in T if x != i]
            A1 = tuple(sorted((i, j)))
            A2 = tuple(sorted((i, k)))
            f1 = full_space_form(sch, A1, sch.f(A1, i, k))
            f2 = full_space_form(sch, A2, sch.f(A2, i, j))
            allK &= (f1 ^ f2) == 1
            nK += 1
    # (P)
    allP = True
    minrank = None
    for A, B in itertools.combinations(P2, 2):
        rows = [full_space_form(sch, A, c) >> 1 for c in cons[A]]
        rows += [full_space_form(sch, B, c) >> 1 for c in cons[B]]
        rk = rank_f2(rows)
        minrank = rk if minrank is None else min(minrank, rk)
        allP &= rk >= 2 * sch.d
    return allE, allG, allK, nK, allP, minrank


def main():
    out = []
    for r in range(4, 11):
        for fb in (False, True):
            sch = Scheme(r, reserve=True, free_bit=fb)
            E, G, K, nK, Pp, mr = run_scheme(sch)
            out.append(f"astra r={r} d={sch.d} E={E} G={G} K={K}({nK}) "
                       f"P={Pp} minrank={mr}")
    for r in range(4, 11):
        p = min(x for x in range(r, 100)
                if all(x % y for y in range(2, x)))
        ok_I, ok_II, ok_J, ok_JJ = coarse_checks(r, p)
        out.append(f"grob r={r} p={p} I_T=1/p:{ok_I} I_T*I_T'=1/p^2:{ok_II} "
                   f"J_A=1/p^2:{ok_J} J_A*J_B<=1/p^3:{ok_JJ}")
    rng = random.Random(20261230)
    for r in range(4, 11):
        base = 2 * (r - 3)
        found = None
        for s in range(0, 12):
            okc = 0
            for trial in range(10):
                sch = Scheme(r, reserve=False, dprime=base + s, rng=rng)
                res = run_scheme(sch)
                if res is not None and all(res[:3]) and res[4]:
                    okc += 1
                    break
            if okc:
                found = base + s
                break
        astra_d = 3 * len(list(itertools.combinations(range(r - 1), 3)))
        out.append(f"zufall r={r} 2(r-3)={base} kleinstes_d(10 Versuche)={found} "
                   f"astra_d={astra_d}")
    print("\n".join(out))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
