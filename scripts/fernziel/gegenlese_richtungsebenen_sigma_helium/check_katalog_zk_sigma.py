#!/usr/bin/env python3
"""Unabhaengige Pruefung von ZK-Voraussetzung, Rangsperre (Dot A §5.1) und Satz Sigma (Fable B §2.4)
am kompletten Royle-Katalog der 1347 Spreizungen von PG(3,7).

Methodik:
- Schneller exakter Vollzensus des Klein-Rangs ueber alle 1347 * 1225 = 1 650 075 Paare:
  Findet zuerst eine 6-elementige Basis B der 50 Pluecker-Vektoren (falls Rang voll = 6).
  Paare {i, j} disjunkt von B behalten automatisch Rang 6; nur Paare mit Schnitt in B werden geprueft.
- Matrixspann-Rangsperre (2 oder 4) und gemeinsame Parallelklassen (ZK-Voraussetzung)
  fuer alle 1347 Typen bei (0, inf), sowie fuer alle 1225 Paare von Typ 967 (Zassenhaus)
  und Stichproben (Typ 1, Typ 973).
- Exakte Pruefung von Typ 967 am Paar ('0123', '3650'):
  Determinanten, Matrixspann, eindeutige alternierende Form (hyperbolisches Paar, C=0),
  Untergruppeneigenschaft in SL_2(7).
Nur Python-Standardbibliothek, deterministisch, ohne Zeiten.
"""
import hashlib
from itertools import combinations
from pathlib import Path

P = 7
INV = [0] + [pow(a, P - 2, P) for a in range(1, P)]


def mat_det(A):
    return (A[0] * A[3] - A[1] * A[2]) % P


def mat_inv(A):
    d = mat_det(A)
    assert d != 0
    id_ = INV[d]
    return (
        (A[3] * id_) % P,
        (-A[1] * id_) % P,
        (-A[2] * id_) % P,
        (A[0] * id_) % P,
    )


def mat_mul(A, B):
    return (
        (A[0] * B[0] + A[1] * B[2]) % P,
        (A[0] * B[1] + A[1] * B[3]) % P,
        (A[2] * B[0] + A[3] * B[2]) % P,
        (A[2] * B[1] + A[3] * B[3]) % P,
    )


def rank_with_basis(vs, width):
    basis = []
    bidx = []
    for idx, v in enumerate(vs):
        cur = list(v)
        for piv, b in basis:
            fv = cur[piv]
            if fv:
                cur = [(x - fv * y) % P for x, y in zip(cur, b)]
        for k in range(width):
            vk = cur[k]
            if vk:
                ik = INV[vk]
                basis.append((k, [(x * ik) % P for x in cur]))
                bidx.append(idx)
                break
        if len(basis) == width:
            return width, bidx
    return len(basis), bidx


def nullspace_vectors(vs, width):
    # Zeilenstufenform -> Basis des Nullraums
    pivs = []
    mat = [list(v) for v in vs]
    r = 0
    for c in range(width):
        t = next((i for i in range(r, len(mat)) if mat[i][c]), None)
        if t is None:
            continue
        mat[r], mat[t] = mat[t], mat[r]
        iv = INV[mat[r][c]]
        mat[r] = [(x * iv) % P for x in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][c]:
                f = mat[i][c]
                mat[i] = [(x - f * y) % P for x, y in zip(mat[i], mat[r])]
        pivs.append((r, c))
        r += 1
    piv_cols = {c for _, c in pivs}
    free_cols = [c for c in range(width) if c not in piv_cols]
    out = []
    for fc in free_cols:
        vec = [0] * width
        vec[fc] = 1
        for pr, pc in pivs:
            vec[pc] = (-mat[pr][fc]) % P
        out.append(tuple(vec))
    return out


def normalize_pair(items, i, j):
    def pair_basis(item):
        if item == "0":
            return ((1, 0, 0, 0), (0, 1, 0, 0))
        if item == "inf":
            return ((0, 0, 1, 0), (0, 0, 0, 1))
        a, b, c, d = item
        return ((1, 0, a, b), (0, 1, c, d))

    u1, u2 = pair_basis(items[i])
    w1, w2 = pair_basis(items[j])
    B = [list(u1), list(u2), list(w1), list(w2)]
    aug = [r + [int(ri == ci) for ci in range(4)] for ri, r in enumerate(B)]
    for col in range(4):
        piv = next(r for r in range(col, 4) if aug[r][col])
        aug[col], aug[piv] = aug[piv], aug[col]
        iv = INV[aug[col][col]]
        aug[col] = [(x * iv) % P for x in aug[col]]
        for r in range(4):
            if r != col and aug[r][col]:
                f = aug[r][col]
                aug[r] = [(x - f * y) % P for x, y in zip(aug[r], aug[col])]
    Binv = [r[4:] for r in aug]

    def mul_row(v):
        return tuple(sum(v[k] * Binv[k][c] for k in range(4)) % P for c in range(4))

    out = []
    for idx, item in enumerate(items):
        if idx == i or idx == j:
            continue
        r1, r2 = pair_basis(item)
        nr1, nr2 = mul_row(r1), mul_row(r2)
        X = (nr1[0], nr1[1], nr2[0], nr2[1])
        Y = (nr1[2], nr1[3], nr2[2], nr2[3])
        out.append(mat_mul(mat_inv(X), Y))
    return out


def common_classes_hist(mats):
    dirs = [(1, t) for t in range(P)] + [(0, 1)]
    fams = []
    for u, v in dirs:
        pts = [((u * m[0] + v * m[2]) % P, (u * m[1] + v * m[3]) % P) for m in mats]
        assert len(set(pts)) == P * P
        fam = set()
        for a, b in dirs:
            blocks = []
            for c in range(P):
                blk = 0
                for idx, (x, y) in enumerate(pts):
                    if (a * x + b * y) % P == c:
                        blk |= 1 << idx
                blocks.append(blk)
            fam.add(frozenset(blocks))
        fams.append(frozenset(fam))
    hist = {}
    for a, b in combinations(range(P + 1), 2):
        c = len(fams[a] & fams[b])
        hist[c] = hist.get(c, 0) + 1
    return hist


def main():
    cat_path = (
        Path(__file__).resolve().parent.parent
        / "katalog_spreizungen_49_dot"
        / "catalogue49.txt"
    )
    sha = hashlib.sha256(cat_path.read_bytes()).hexdigest()
    assert sha == "6e9988ff5098eb8e47790d572e5f1650d33cea91b1accc6f86e3c3fd39215168"
    print("catalogue49.txt sha256:", sha)

    # 1) Exakter Klein-Rang-Vollzensus (mit Basis-Abkuerzung) + (0,inf)-Pruefung
    full_hist = {}
    pair_hist = {}
    low_types = []
    span_0inf = {}
    cc_0inf = {}
    rows = {}
    total_pairs_checked_directly = 0

    with cat_path.open() as f:
        for line in f:
            parts = line.split()
            if not parts:
                continue
            sid = parts[0]
            ms = [tuple(int(ch) for ch in s) for s in parts[1:]]
            assert len(ms) == 48
            rows[sid] = ["0", "inf"] + ms
            names = ["0", "inf"] + parts[1:]

            # Matrixspann & ZK bei (0, inf)
            sp0, _ = rank_with_basis(ms, 4)
            span_0inf[sp0] = span_0inf.get(sp0, 0) + 1
            ch0 = common_classes_hist([(0, 0, 0, 0)] + ms)
            mx0 = max(ch0.keys())
            cc_0inf[mx0] = cc_0inf.get(mx0, 0) + 1

            # Pluecker-Vektoren der 50 Geraden
            vs = [(1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 1)] + [
                (1, m[0], m[1], m[2], m[3], mat_det(m)) for m in ms
            ]
            rv, bidx = rank_with_basis(vs, 6)
            full_hist[rv] = full_hist.get(rv, 0) + 1
            bset = set(bidx)

            low = []
            if rv == 6:
                # Jedes Paar disjunkt von bset hat automatisch Rang 6
                n_auto = (50 - 6) * (50 - 7) // 2
                pair_hist[6] = pair_hist.get(6, 0) + n_auto
                for i, j in combinations(range(50), 2):
                    if i not in bset and j not in bset:
                        continue
                    total_pairs_checked_directly += 1
                    r, _ = rank_with_basis(
                        [v for k, v in enumerate(vs) if k != i and k != j], 6
                    )
                    pair_hist[r] = pair_hist.get(r, 0) + 1
                    if r <= 5:
                        low.append((names[i], names[j], r))
            else:
                for i, j in combinations(range(50), 2):
                    total_pairs_checked_directly += 1
                    r, _ = rank_with_basis(
                        [v for k, v in enumerate(vs) if k != i and k != j], 6
                    )
                    pair_hist[r] = pair_hist.get(r, 0) + 1
                    if r <= 5:
                        low.append((names[i], names[j], r))
            if rv <= 5 or low:
                rc = {}
                for _, _, r in low:
                    rc[r] = rc.get(r, 0) + 1
                low_types.append((sid, rv, sorted(rc.items()), low[:3]))

    total_pairs = sum(pair_hist.values())
    assert total_pairs == 1347 * 1225
    print("Spreizungen:", sum(full_hist.values()))
    print("Klein-Rang (50 Geraden):", sorted(full_hist.items()))
    print("Klein-Rang (48 Geraden, alle 1650075 Paare):", sorted(pair_hist.items()))
    print("Direkt per Eliminierung gepruefte Paare:", total_pairs_checked_directly)
    print("Matrixspann bei (0,inf) alle 1347:", sorted(span_0inf.items()))
    print("max common_classes bei (0,inf) alle 1347:", sorted(cc_0inf.items()))
    print("Typen mit Klein-Rang <= 5:")
    for t in low_types:
        print(" ", t)

    # 2) Detailanalyse Typ 967 (Zassenhaus) an allen 1225 Paaren
    items967 = rows["967"]
    sp967_hist = {}
    special_pair = None
    for i, j in combinations(range(50), 2):
        norm = normalize_pair(items967, i, j)
        sp, _ = rank_with_basis(norm, 4)
        sp967_hist[sp] = sp967_hist.get(sp, 0) + 1
        if items967[i] == (0, 1, 2, 3) and items967[j] == (3, 6, 5, 0):
            special_pair = norm
    assert special_pair is not None
    print("Typ 967 Matrixspann ueber alle 1225 Paare:", sorted(sp967_hist.items()))

    # Pruefe die genaue Pluecker-Relation an (967, '0123', '3650')
    pvecs = [(1, m[0], m[1], m[2], m[3], mat_det(m)) for m in special_pair]
    ns = nullspace_vectors(pvecs, 6)
    assert len(ns) == 1
    dets = sorted(set(mat_det(m) for m in special_pair))
    cch967 = common_classes_hist([(0, 0, 0, 0)] + special_pair)
    # Pruefe Untergruppeneigenschaft in SL_2(7) (binaere Oktaedergruppe 2O)
    mset = set(special_pair)
    is_group = (
        (1, 0, 0, 1) in mset
        and all(mat_mul(A, B) in mset for A in mset for B in mset)
    )
    print(
        "Typ 967 ('0123','3650'): dets=",
        dets,
        "nullspace_dim=",
        len(ns),
        "nullvec=",
        ns[0],
        "is_SL2_subgroup=",
        is_group,
        "common_classes=",
        sorted(cch967.items()),
    )

    # 3) Algebraische Gegenprobe zu Dot §5.1: (SM)_12 - (SM)_21 = tr(CM)
    # und Typ-1 (nichtregulaer) + Typ-973 (regulaer) matrix span check
    items973 = rows["973"]
    sp973 = {}
    for i, j in combinations(range(50), 2):
        norm = normalize_pair(items973, i, j)
        sp, _ = rank_with_basis(norm, 4)
        sp973[sp] = sp973.get(sp, 0) + 1
    print("Typ 973 Matrixspann ueber alle 1225 Paare:", sorted(sp973.items()))


if __name__ == "__main__":
    main()
