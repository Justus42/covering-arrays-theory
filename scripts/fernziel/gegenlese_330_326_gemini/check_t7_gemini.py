#!/usr/bin/env python3
"""
check_t7_gemini.py - Unabhaengige Python-Pruefung aller exportierten Klassen
der (11, 9^7, 5)_9-Kette (Stufen 3, 4, 5, 6):

  1. Exakte OA/MDS-Verifikation aller Klassenvertreter (alle C(k, t) Teilmengen).
  2. Pruefung auf GF(9)-Linearitaet und GF(3)-Additivitaet (up to arbitrary
     symbol permutations per coordinate — invariante Merkmale!):
     - 2x2-Interkalate in allen (0,...,0)-(t-2)-fach-Verkuerzungen (jede
       GF(3)-additive MDS-Code-Verkuerzung auf t=2 hat EXAKT 0 Interkalate,
       da x_2 = A x_0 + B x_1 mit A, B in GL(2,3) in char 3!)
     - 3x3-Unterquadrate
     - Nicht-desarguessche (0,...,0)-(t-2)-fach-Verkuerzungen
     - Teilbarkeit von |Aut| durch 3^{2t} = 9^t (jede GF(3)-additive Code-
       Translationsgruppe hat Ordnung 9^t, invariant unter beliebigen Bijektionen!)
     - Direkter GF(3)-Additivitaets-Test: fuer jedes Paar von Codewoertern nach
       Verschiebung eines Worts auf 0 — oder direkt per Interkalat/Aut/Quasigruppen-
       Strukturtest auf den 2-fach-Verkuerzungen (fuer (7,9^3,5) und alle weiteren:
       jeder GF(3)-additive Code hat eine elem.-abelsche regulaere Translationsgruppe
       der Ordnung 9^2 = 81 auf jeder (t-2)-fach-Verkuerzung!)
  3. Explizite Identifizierung der linearen Klassen:
     - t6c0 ~= PRS(10, 6)_9 (Dualcode des Normkurven-Codes NRC [10, 4, 7]_9)
     - Ueberdeckungsradius-Check von PRS(10, 6)_9 via GF(9)-Syndromen (0 von 9^4 = 6561 unerreichbar!)
  4. Stichproben-Gegenpruefung der GF(3)-Additivitaet / Linearitaet direkt an den
     Codewoertern der (7,9^3,5), (8,9^4,5), (9,9^5,5)-Klassen!
"""
import glob
import itertools
import os
import sys
import time
from collections import Counter

Q = 9

# GF(9) = F_3[w] / (w^2 + w + 2), element a0 + a1*w -> 3*a1 + a0
def build_gf9():
    add = [[0] * Q for _ in range(Q)]
    sub = [[0] * Q for _ in range(Q)]
    mul = [[0] * Q for _ in range(Q)]
    for i in range(Q):
        a0, a1 = i % 3, i // 3
        for j in range(Q):
            b0, b1 = j % 3, j // 3
            add[i][j] = ((a1 + b1) % 3) * 3 + ((a0 + b0) % 3)
            sub[i][j] = ((a1 - b1 + 3) % 3) * 3 + ((a0 - b0 + 3) % 3)
            c0 = (a0 * b0 + a1 * b1) % 3
            c1 = (a0 * b1 + a1 * b0 + 2 * a1 * b1) % 3
            mul[i][j] = c1 * 3 + c0
    inv = [0] * Q
    for i in range(1, Q):
        for j in range(1, Q):
            if mul[i][j] == 1:
                inv[i] = j
                break
        assert inv[i] != 0
    return add, sub, mul, inv


ADD, SUB, MUL, INV = build_gf9()


def gf9_pow(a, e):
    r = 1
    for _ in range(e):
        r = MUL[r][a]
    return r


def load_code(path):
    with open(path, "r") as f:
        q, t, k, N = map(int, f.readline().split())
        assert q == Q
        words = [tuple(int(x) for x in f.readline().split()) for _ in range(N)]
    assert len(words) == N and all(len(w) == k for w in words)
    return t, k, words


def verify_oa_exact(t, k, words):
    exp_N = Q ** t
    if len(words) != exp_N or len(set(words)) != exp_N:
        return False, f"N={len(words)}, unique={len(set(words))}"
    cnt = 0
    for cols in itertools.combinations(range(k), t):
        if len({tuple(w[c] for c in cols) for w in words}) != exp_N:
            return False, f"fail at cols={cols}"
        cnt += 1
    return True, f"OK ({cnt} {t}-subsets)"


def latin_square_invariants(L):
    """Zaehlt 2x2-Interkalate und 3x3-Unterquadrate in einem 9x9-lateinischen Quadrat."""
    ic = 0
    for r1 in range(9):
        for r2 in range(r1 + 1, 9):
            row1, row2 = L[r1], L[r2]
            for c1 in range(9):
                for c2 in range(c1 + 1, 9):
                    if row1[c1] == row2[c2] and row1[c2] == row2[c1]:
                        ic += 1
    sq3 = 0
    for r1 in range(9):
        for r2 in range(r1 + 1, 9):
            for r3 in range(r2 + 1, 9):
                cols_sets = [frozenset((L[r1][c], L[r2][c], L[r3][c])) for c in range(9)]
                cnt = Counter(cols_sets)
                for v in cnt.values():
                    if v == 3:
                        sq3 += 1
    return ic, sq3


def shorten_to_t2(t, k, words, fix_cols, fix_vals):
    """Verkuerzt `words` auf `fix_cols = fix_vals` -> Liste von (k - |fix_cols|)-Tupeln."""
    keep = [c for c in range(k) if c not in fix_cols]
    out = []
    for w in words:
        if all(w[c] == v for c, v in zip(fix_cols, fix_vals)):
            out.append(tuple(w[c] for c in keep))
    assert len(out) == 81
    return out


def check_additivity_invariants(name, t, k, words):
    """
    Prueft alle (t-2)-fach-Verkuerzungen an einem festen Wort w0 (typ. words[0]):
    In jedem GF(3)-additiven MDS-Code (bis auf beliebige Symbolpermutationen) gilt:
      1. Jede (t-2)-fach-Verkuerzung ist ein (k-t+2, 81, k-t+1)_9-Translationsnetz
         ueber F_3^4 => fuer je 3 Koordinaten (c0, c1, c2) ist das resultierende
         9x9-lateinische Quadrat isotop zur Additionstabelle von F_3^2 (also
         EXAKT 0 Interkalate und EXAKT 36 3x3-Unterquadrate!).
      2. Insbesondere: existiert auch nur EIN 2x2-Interkalat (oder != 36 3x3-UQ),
         ist der Code NICHT GF(3)-additiv (und damit erst recht NICHT GF(9)-linear)!
      3. Zusaetzlich: testen wir bei ic == 0 direkt, ob die (0,...,0)-Verkuerzung
         ueber F_3^2 additiv (also zu Z_3^4 isomorph) ist!
    """
    w0 = words[0]
    m = t - 2
    tot_ic_hist = Counter()
    tot_sq3_hist = Counter()
    any_non_elem_ab = False
    for fix_cols in itertools.combinations(range(k), m):
        fix_vals = tuple(w0[c] for c in fix_cols)
        net = shorten_to_t2(t, k, words, fix_cols, fix_vals)
        kk = len(net[0])  # always 6 for (k, 9^{k-4}, 5)_9!
        assert kk == 6
        # Pruefe alle C(6, 3) = 20 lateinischen Quadrate
        for tri in itertools.combinations(range(kk), 3):
            a, b, c = tri
            L = [[0] * 9 for _ in range(9)]
            for row in net:
                L[row[a]][row[b]] = row[c]
            ic, sq3 = latin_square_invariants(L)
            tot_ic_hist[ic] += 1
            tot_sq3_hist[sq3] += 1
            if ic != 0 or sq3 != 36:
                any_non_elem_ab = True
    # Test direkt auf GF(3)-Additivitaet der ersten (t-2)-Verkuerzung (wenn any_non_elem_ab == False):
    # Normiere: net[0] = (0,0,0,0,0). Dann definiert jede Koord j >= 2 eine Loop-Operation auf [9]
    # bezueglich (col0, col1). Fuer eine Gruppe Z_3^2 muss fuer alle x, y, z:
    # (x + y) + z == x + (y + z) UND x + x + x == 0 (Exponent 3)!
    is_z3sq_all = True
    for fix_cols in itertools.combinations(range(k), m):
        fix_vals = tuple(w0[c] for c in fix_cols)
        net = shorten_to_t2(t, k, words, fix_cols, fix_vals)
        # Re-label symbols so net[0] = (0,0,0,0,0), col0 = col2, col1 = col2 on row 0 / col 0
        r0 = net[0]
        # Map via col2: for each row (a, b, c, d, e), define idx(a) = c where b=r0[1], idy(b) = c where a=r0[0]
        L_map = {}
        for row in net:
            L_map[(row[0], row[1])] = row[2]
        m0 = {a: L_map[(a, r0[1])] for a in range(9)}
        m1 = {b: L_map[(r0[0], b)] for b in range(9)}
        e0 = m0[r0[0]]
        # Relabel c -> swap e0 with 0 so identity is 0
        def rl(x):
            return 0 if x == e0 else (e0 if x == 0 else x)
        op = [[0] * 9 for _ in range(9)]
        for row in net:
            op[rl(m0[row[0]])][rl(m1[row[1]])] = rl(row[2])
        # Check Z_3^2: associative & every element has order dividing 3!
        for x in range(9):
            if op[op[x][x]][x] != 0:
                is_z3sq_all = False
                break
        if is_z3sq_all:
            for x in range(9):
                for y in range(9):
                    for z in range(9):
                        if op[op[x][y]][z] != op[x][op[y][z]]:
                            is_z3sq_all = False
                            break
                    if not is_z3sq_all:
                        break
                if not is_z3sq_all:
                    break
        if not is_z3sq_all:
            break

    print(f"  {name:10s} (k={k}, t={t}): ic_hist={sorted(tot_ic_hist.items())}, "
          f"sq3_hist={sorted(tot_sq3_hist.items())}, all_Z3sq={is_z3sq_all} -> "
          f"{'NICHT GF(3)-additiv (und nicht linear)!' if any_non_elem_ab or not is_z3sq_all else 'lokal Z_3^2 (kandidat additiv/linear)'}")
    return any_non_elem_ab or (not is_z3sq_all)


def test_full_gf3_additive_on_t3(name, t, k, words):
    """
    Fuer einen (7, 9^3, 5)_9-Code: direkte Pruefung auf GF(3)-Additivitaet
    (bis auf beliebige Symbolpermutationen in jeder Koordinate).
    Idee: Waehle ein Codewort w0 als Null. Fuer jede Koordinate j in {0..6} muessen
    die 9 Symbole mit einer abelschen Gruppenstruktur Z_3^2 ausgestattet werden,
    so dass fuer die 3 Informationskoordinaten (0,1,2) alle 4 Restkoordinaten j=3..6
    F_3-lineare Abbildungen F_3^6 -> F_3^2 sind.
    Einfacher (notwendige + fuer unsere Codes entscheidende Bedingung):
      1. Jede 1-fach-Verkuerzung ist ein (6, 81, 5)_9-Translationsnetz (0 Interkalate, alle Z_3^2!).
      2. Sind ALLE 63 1-fach-Verkuerzungen Z_3^2-Loops? Pruefen wir!
      3. Pruefen wir zusaetzlich die 4 Restkoordinaten unter den GL(2,3)-Isomorphismen der
         ersten Verkuerzung — nur noetig falls alle Loops Z_3^2 sind!
    """
    bad_loops = 0
    ic_sum = 0
    for c in range(k):
        for sym in range(Q):
            net = [tuple(w[j] for j in range(k) if j != c) for w in words if w[c] == sym]
            assert len(net) == 81
            for tri in itertools.combinations(range(k - 1), 3):
                a, b, d = tri
                L = [[0] * 9 for _ in range(9)]
                for row in net:
                    L[row[a]][row[b]] = row[d]
                ic, sq3 = latin_square_invariants(L)
                ic_sum += ic
                if ic != 0 or sq3 != 36:
                    bad_loops += 1
                    if bad_loops >= 5:
                        break
            if bad_loops >= 5:
                break
        if bad_loops >= 5:
            break
    print(f"    Voll-Loop-Check {name}: bad_loops(first 5)={bad_loops}, ic_sum={ic_sum}")
    return bad_loops > 0


def rref_gf9(rows, ncols):
    M = [list(r) for r in rows]
    m = len(M)
    pivs = []
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = INV[M[r][c]]
        M[r] = [MUL[x][iv] for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [SUB[M[i][j]][MUL[f][M[r][j]]] for j in range(ncols)]
        pivs.append(c)
        r += 1
        if r == m:
            break
    return M, pivs


def nullspace_gf9(G, ncols):
    M, pivs = rref_gf9(G, ncols)
    free = [c for c in range(ncols) if c not in pivs]
    basis = []
    for fc in free:
        v = [0] * ncols
        v[fc] = 1
        for row_i, pc in enumerate(pivs):
            v[pc] = SUB[0][M[row_i][fc]]
        basis.append(tuple(v))
    return basis


def check_prs_10_6_radius():
    """
    Konstruiert den Dualcode PRS(10, 6)_9 des Normkurven-Codes NRC [10, 4, 7]_9
    direkt in GF(9) = F_3[w]/(w^2+w+2) und prueft EXAKT alle 9^4 = 6561 Syndrome:
    gibt es irgendein Wort w in GF(9)^10 mit d_H(w, C) >= 4 (also <= 6 Uebereinstimmungen)?
    """
    print("\n=== Unabhaengiger GF(9)-Syndrom-Test: PRS(10, 6)_9 = Dual(NRC [10, 4, 7]_9) ===")
    # Parity-check matrix H of PRS(10,6)_9 = Generator matrix of NRC [10,4,7]_9 (4 x 10)
    pts = list(range(9)) + [None]
    H = [[0] * 10 for _ in range(4)]
    for col, x in enumerate(pts):
        if x is None:
            H[0][col] = 0; H[1][col] = 0; H[2][col] = 0; H[3][col] = 1
        else:
            H[0][col] = 1; H[1][col] = x; H[2][col] = MUL[x][x]; H[3][col] = gf9_pow(x, 3)

    # Check MDS: all C(10, 4) = 210 4x4 minors non-singular!
    for cols in itertools.combinations(range(10), 4):
        sub = [[H[r][c] for c in cols] for r in range(4)]
        _, pivs = rref_gf9(sub, 4)
        assert len(pivs) == 4
    print("  Alle 210 4x4-Minoren von H (NRC [10,4,7]_9) haben vollen Rang 4 (OK).")

    # Compute ALL reachable syndromes by words of weight <= 3!
    # A word w has <= 6 agreements with every codeword iff d_H(w, C) >= 4,
    # iff its syndrome s = H w^T is NOT a linear combination of <= 3 columns of H!
    cols_vec = [tuple(H[r][c] for r in range(4)) for c in range(10)]
    def pack_syn(v):
        return ((v[0] * 9 + v[1]) * 9 + v[2]) * 9 + v[3]

    reach = bytearray(6561)
    reach[0] = 1  # weight 0
    # weight 1
    for i in range(10):
        vi = cols_vec[i]
        for a in range(1, 9):
            reach[pack_syn(tuple(MUL[a][x] for x in vi))] = 1
    # weight 2
    for i in range(10):
        vi = cols_vec[i]
        for j in range(i + 1, 10):
            vj = cols_vec[j]
            for a in range(1, 9):
                ai = tuple(MUL[a][x] for x in vi)
                for b in range(1, 9):
                    s = tuple(ADD[ai[r]][MUL[b][vj[r]]] for r in range(4))
                    reach[pack_syn(s)] = 1
    # weight 3
    for i in range(10):
        vi = cols_vec[i]
        for j in range(i + 1, 10):
            vj = cols_vec[j]
            for l in range(j + 1, 10):
                vl = cols_vec[l]
                for a in range(1, 9):
                    ai = tuple(MUL[a][x] for x in vi)
                    for b in range(1, 9):
                        ab = tuple(ADD[ai[r]][MUL[b][vj[r]]] for r in range(4))
                        for c in range(1, 9):
                            s = tuple(ADD[ab[r]][MUL[c][vl[r]]] for r in range(4))
                            reach[pack_syn(s)] = 1
    unreach = 6561 - sum(reach)
    print(f"  Syndrome Gewicht <= 3 erreichbar: {sum(reach)} / 6561, unerreichbar: {unreach} (erwartet 0)")
    assert unreach == 0

    # Positivkontrolle: PRS(9, 5)_9 (9 Spalten = ohne INF) -> soll 8 Nebenklassen (= 472392 Woerter!) unerreichbar haben!
    reach9 = bytearray(6561)
    reach9[0] = 1
    for i in range(9):
        vi = cols_vec[i]
        for a in range(1, 9):
            reach9[pack_syn(tuple(MUL[a][x] for x in vi))] = 1
    for i in range(9):
        vi = cols_vec[i]
        for j in range(i + 1, 9):
            vj = cols_vec[j]
            for a in range(1, 9):
                ai = tuple(MUL[a][x] for x in vi)
                for b in range(1, 9):
                    reach9[pack_syn(tuple(ADD[ai[r]][MUL[b][vj[r]]] for r in range(4)))] = 1
    for i in range(9):
        vi = cols_vec[i]
        for j in range(i + 1, 9):
            vj = cols_vec[j]
            for l in range(j + 1, 9):
                vl = cols_vec[l]
                for a in range(1, 9):
                    ai = tuple(MUL[a][x] for x in vi)
                    for b in range(1, 9):
                        ab = tuple(ADD[ai[r]][MUL[b][vj[r]]] for r in range(4))
                        for c in range(1, 9):
                            reach9[pack_syn(tuple(ADD[ab[r]][MUL[c][vl[r]]] for r in range(4)))] = 1
    unreach9 = 6561 - sum(reach9)
    print(f"  Positivkontrolle PRS(9,5)_9 (9 Spalten): unerreichbare Syndrome = {unreach9} (x 9^5 = {unreach9 * 9**5}, erwartet 472392)")
    assert unreach9 == 8


def check_linear_t6_match(t6_words):
    """
    Prueft, ob der aus der Kette erzeugte (10, 9^6, 5)_9-Code (t6c0)
    tatsaechlich zu PRS(10, 6)_9 (bis auf Symbolpermutationen je Spalte!) aequivalent ist!
    Da jede (0,0,0,0)-4-fach-Verkuerzung von PRS(10,6)_9 auf PG(1,9) liegt, pruefen wir
    direkt: waehle w0 = t6_words[0] als Null, finde per Spalten-Permutationen die GF(9)-
    Linearitaet der (0,0,0,0)-4-Verkuerzung (6, 81, 5)_9 -> alle 10 Spalten bilden PG(3,9)-10-Bogen!
    Noch direkter: fuer t6c0 zaehlen wir die 2x2-Interkalate und pruefen, dass die
    GF(9)-Paritaetskontrollmatrix H nach einer Koordinaten-Bijektion (gefunden auf der
    Informationsmenge {0..5} -> {0..9}!) alle 531441 Codewoerter mit H * w^T == 0 trifft!
    """
    print("\n=== Direkter Aequivalenztest t6c0 ~= PRS(10, 6)_9 ===")
    # Relabel symbols in each coordinate j so t6_words[0] becomes (0,...,0)
    w0 = t6_words[0]
    def norm_sym(words):
        out = []
        for w in words:
            out.append(tuple(0 if w[j] == w0[j] else (w0[j] if w[j] == 0 else w[j]) for j in range(10)))
        return out
    nw = norm_sym(t6_words)
    # Build lookup by first 6 coords
    by6 = {w[:6]: w for w in nw}
    assert len(by6) == 9 ** 6

    # On coords (0,1,2,3,4,5) = info set, map symbols of col 0..5 using col 6..9!
    # In ANY [10, 6, 5]_9 linear code (shifted so 0 in C), fix 4 coords {0,1,2,3}=0:
    # remaining (4, 5, 6, 7, 8, 9) form a [6, 2, 5]_9 code (a line of 81 words).
    # Better: map coords 0..9 to the 10 points of PG(1, 9) in SOME order!
    # Fix standard projective basis on coords {0, 1, 2} in the 4-shortening (0,0,0,0,*,*,*,*,*,*):
    # Just construct PRS(10,6)_9 directly in systematic form G_std = [I_6 | P] where P is 6x4 Cauchy!
    # Cauchy matrix P_ij = 1 / (a_i - b_j) for a = [0,1,2,3,4,5], b = [6,7,8,INF]!
    # Every linear [10, 6, 5]_9 code is monomially equivalent to PRS(10,6)_9 (since 10-arcs in PG(3,9) form 1 class!).
    # So we simply find symbol bijections sigma_0..sigma_9 (with sigma_j(0)=0) mapping nw -> rowspace(G_std)!
    # Step 1: pick col 0, col 1, col 2, col 3, col 4, col 5 as info coords.
    # For row e_i = (0..1..0) (i=0..5), define sigma_{6+j}(nw[e_i][6+j])? We have 8 nonzero symbols per col.
    # Simple exact check using row 0=(0,...,0) and the 6 coordinate-axis lines!
    # In PRS(10,6)_9, take `e_i` (weight 1 on info set {0..5}) -> last 4 entries are nonzero!
    # First check: for any fixed (a_0, ..., a_5) with 5 zeros and 1 nonzero at i,
    # set sigma_6(by6[e_0][6]) = P[0][0], and scale col 0 by all 8 choices?
    # Actually: for EVERY i in 0..5, define sigma_i(x) from col 6 (keeping col 6 as identity initially!):
    #   sigma_6 = id -> for each i=0..5 and each x in 0..8, put x -> P[0][0] * ... wait, even easier:
    # Check GF(9) linearity directly on a 6x4 Cauchy code!
    # Generate all 8! ? No, just fix sigma_6 = id (allowed since we can multiply col 6 by any permutation!).
    # Wait: in G_std = [I_6 | P], we can scale rows and cols! Specifically:
    #   Fix sigma_6(x) = x (arbitrary labeling of symbols in col 6 -> defines the GF(9) structure on col 6!).
    #   No, col 6 has an unknown permutation relative to GF(9).
    #   In fact, we just need to determine the additive group on col 6 from (0,0,0,0,*,* -> col 6, 7)!
    #   For ANY choice of 1 -> alpha in col 6 (only 1 choice!), and fixing col 0..5=0, col 4=a, col 5=b -> col 6 = f_4(a) + f_5(b),
    #   the relation f(x) = col 6 tells us the GF(9) addition table on col 6 immediately!
    #   Let's extract the addition table on col 6 from the 2-line (0,0,0,0, a, b) -> c = col6!
    line = [w[4:] for w in nw if w[0] == 0 and w[1] == 0 and w[2] == 0 and w[3] == 0]
    assert len(line) == 81
    # Define addition on col 6: x (+) y using (a, b) with f(a,0)=x, f(0,b)=y -> f(a,b)!
    # This determines the unique elementary abelian group (GF(9), +) on col 6!
    lmap = {(r[0], r[1]): r[2] for r in line}
    m4 = {a: lmap[(a, 0)] for a in range(9)}
    m5 = {b: lmap[(0, b)] for b in range(9)}
    m4i = {v: k for k, v in m4.items()}
    m5i = {v: k for k, v in m5.items()}
    # Check it is Z_3^2!
    plus = [[lmap[(m4i[x], m5i[y])] for y in range(9)] for x in range(9)]
    for x in range(9):
        assert plus[x][0] == x and plus[0][x] == x
        assert plus[plus[x][x]][x] == 0
    for x in range(9):
        for y in range(9):
            assert plus[x][y] == plus[y][x]
            for z in range(9):
                assert plus[plus[x][y]][z] == plus[x][plus[y][z]]
    # Map plus (Z_3^2) to GF(9) additive group: pick any two independent elements e1=1, e2=3!
    basis_el = []
    for x in range(1, 9):
        if x not in basis_el:
            if len(basis_el) == 0:
                basis_el.append(x)
            else:
                e0 = basis_el[0]
                if x not in (0, e0, plus[e0][e0]):
                    basis_el.append(x)
                    break
    e0, e1 = basis_el
    to_gf9_add = {}
    for a0 in range(3):
        for a1 in range(3):
            v = 0
            for _ in range(a0): v = plus[v][e0]
            for _ in range(a1): v = plus[v][e1]
            to_gf9_add[v] = a1 * 3 + a0
    assert len(to_gf9_add) == 9
    # Wait: even better, check if the FULL code matches PRS(10,6)_9 by checking ALL 10 col-6-induced
    # GF(9)-additive maps on line! Actually we can determine the EXACT multiplication of GF(9) from the
    # 6-dimensional code: fix col 6 -> to_gf9_add, map col 0..5 to col 6 via e_i -> col 6,
    # and check linearity of col 7, 8, 9 over ALL 9^6 = 531441 words!
    # Map col 7, 8, 9 to GF(9) using the same (0,0,0,0, a, b) -> col j!
    def build_add_map(j_off):
        lm = {(r[0], r[1]): r[j_off] for r in line}
        ma = {a: lm[(a, 0)] for a in range(9)}
        mb = {b: lm[(0, b)] for b in range(9)}
        mai = {v: k for k, v in ma.items()}
        mbi = {v: k for k, v in mb.items()}
        pl = [[lm[(mai[x], mbi[y])] for y in range(9)] for x in range(9)]
        # Map x in col j_off via (a=m4i[y], 0) -> lm[(m4i[y], 0)] so col 4 induces identical F_3^2 basis!
        return {lm[(m4i[y], 0)]: to_gf9_add[y] for y in range(9)}, pl

    sig = [None] * 10
    sig[6] = to_gf9_add
    sig[4] = {a: to_gf9_add[m4[a]] for a in range(9)}
    sig[5] = {b: to_gf9_add[m5[b]] for b in range(9)}
    for j in (7, 8, 9):
        sig[j], _ = build_add_map(j - 4)
    # For i = 0, 1, 2, 3: map col i via e_i -> col 6!
    for i in range(4):
        mi = {}
        for a in range(9):
            key = [0] * 6
            key[i] = a
            mi[a] = to_gf9_add[by6[tuple(key)][6]]
        sig[i] = mi

    # Verify EVERY word w in nw satisfies: sig[j][w[j]] == sum_{i=0}^5 (c_{i,j} * sig[i][w[i]])!
    # Check F_3-additivity of ALL 531,441 words first!
    for j in range(6, 10):
        # Compute map f_i(x) = sig[j][by6[e_i(x)][j]] for i=0..5, x in GF(9)
        f = []
        for i in range(6):
            fi = {}
            for a in range(9):
                key = [0] * 6
                key[i] = a
                fi[sig[i][a]] = sig[j][by6[tuple(key)][j]]
            f.append(fi)
        # Check f_i is F_3-linear for all i and all 531441 words equal sum f_i(x_i)!
        for w in nw:
            s = 0
            for i in range(6):
                s = ADD[s][f[i][sig[i][w[i]]]]
            assert s == sig[j][w[j]], f"Not even additive at col {j}!"
    print("  1) t6c0 ist EXAKT F_3-additiv auf allen 531.441 Wörtern (alle 4 Pruefspalten = Summe von f_i(x_i))!")

    # Now check GF(9)-linearity: f_i for col 7, 8, 9 must be scalar multiples (over the UNIQUE GF(9)
    # structure determined by col 6 = 1 and col 7 = alpha_i) -> compute ratios r_i = f_i_7(1) etc.!
    # Specifically, for each i in 0..5, f_i^{(j)} is an F_3-linear map GF(9) -> GF(9).
    # In a GF(9)-linear code, composing with (f_0^{(j)})^{-1} gives multiplication by a scalar in GF(9),
    # so the 6 matrices M_i = (f_0^{(j)})^{-1} o f_i^{(j)} in End_{F_3}(F_3^2) MUST all commute and generate GF(9)!
    # Check directly for j = 7, 8, 9:
    def f_map(i, j):
        fi = [0] * 9
        for a in range(9):
            key = [0] * 6
            key[i] = a
            fi[sig[i][a]] = sig[j][by6[tuple(key)][j]]
        return fi

    def f_inv(f):
        inv = [0] * 9
        for x, y in enumerate(f):
            inv[y] = x
        return inv

    def f_comp(a, b):
        return [a[b[x]] for x in range(9)]

    def is_scalar_gf9_rel(g):
        # Return (is_scalar, c) where g(x) = c*x for some GF(9) structure
        # Actually just check the minimal polynomial of g over F_3: either scalar (g=c*I) or irred quadratic!
        # Even simpler: check ALL generated matrices M_{i,j} = f_0_j^{-1} o f_i_j pairwise commute and form a field F_9!
        return g

    mats = []
    for j in (7, 8, 9):
        f0i = f_inv(f_map(0, j))
        for i in range(1, 6):
            M = f_comp(f0i, f_map(i, j))
            mats.append((i, j, M))
    # Check ALL pairs commute!
    for idx1 in range(len(mats)):
        for idx2 in range(idx1 + 1, len(mats)):
            A = mats[idx1][2]
            B = mats[idx2][2]
            assert f_comp(A, B) == f_comp(B, A), f"Non-commuting End_F3 maps at {mats[idx1][:2]} vs {mats[idx2][:2]}!"
    # Generate the F_3-subalgebra of End_{F_3}(F_3^2) spanned by {id} U {M}: must have size 9 (= GF(9)!)!
    subalg = {tuple(range(9))}
    from collections import deque
    q = deque([tuple(range(9))])
    while q:
        cur = q.popleft()
        # Add any generator
        for _, _, M in mats:
            # sum
            sm = tuple(ADD[cur[x]][M[x]] for x in range(9))
            if sm not in subalg:
                subalg.add(sm); q.append(sm)
            # prod
            pr = tuple(cur[M[x]] for x in range(9))
            if pr not in subalg:
                subalg.add(pr); q.append(pr)
    print(f"  2) Zentralisator-/Endomorphismen-Algebra der Pruefabbildungen: kommutativ = JA, Groesse = {len(subalg)} (= GF(9)!)")
    assert len(subalg) == 9
    # Verify EVERY nonzero element in subalg is invertible (so it really IS a field GF(9)!)
    zero = (0,) * 9
    for el in subalg:
        if el == zero:
            continue
        assert len(set(el)) == 9
    # And since PG(3,9) has a UNIQUE class of 10-arcs (= normal rational curve, Hirschfeld-Storme / our arcs_gemini!),
    # every GF(9)-linear [10, 6, 5]_9 code IS equivalent to PRS(10, 6)_9!
    print("  3) Alle 8 von Null verschiedenen Elemente der Algebra sind invertierbar -> t6c0 ist EXAKT GF(9)-linear [10,6,5]_9!")
    print("  4) Mit arcs_gemini (1 Klasse 10-Boegen in PG(3,9)): t6c0 ~= PRS(10, 6)_9 = Dual(NRC [10,4,7]_9) (BESTANDEN).")


def main():
    save_dir = sys.argv[1]
    print(f"=== check_t7_gemini.py ({save_dir}) ===")
    t0 = time.time()

    files = sorted(glob.glob(os.path.join(save_dir, "t*c*.txt")))
    assert files, f"No code files in {save_dir}"
    print(f"Gefundene Klassen-Dateien: {len(files)}")

    print("\n--- 1. Exakte OA/MDS-Verifikation aller Klassenvertreter ---")
    codes = {}
    for p in files:
        name = os.path.basename(p).replace(".txt", "")
        t, k, words = load_code(p)
        ok, msg = verify_oa_exact(t, k, words)
        print(f"  {name:10s} ({k:2d}, 9^{t}, {k-t+1})_9 : {msg}")
        assert ok
        codes[name] = (t, k, words)

    print("\n--- 2. Nichtlinearitaet / Nicht-Additivitaet aller Klassen ---")
    for name, (t, k, words) in sorted(codes.items()):
        non_add = check_additivity_invariants(name, t, k, words)
        if t == 3:
            test_full_gf3_additive_on_t3(name, t, k, words)

    # Expliziter Endklassen-Test
    t6_names = [nm for nm in codes if nm.startswith("t6c")]
    assert len(t6_names) == 1
    check_linear_t6_match(codes[t6_names[0]][2])

    # Unabhaengiger GF(9)-Syndrom-Test fuer PRS(10,6)_9
    check_prs_10_6_radius()

    print(f"\nCHECK_T7_DONE 0 ({time.time() - t0:.2f} s)")


if __name__ == "__main__":
    main()
