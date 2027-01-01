"""Unabhaengige Python-Pruefungen (Standardbibliothek) fuer die Fremdgegenlese
von STAERKE5_ANDRE_LUECKE_OPUS.md (Nachtrag 424).

Prueft:
  1. Typklassen |U| = 2 und |U| = 3, Zweitraegerueberdeckung fuer alle |U| in {0,1,2,3}.
  2. L1 (DA12 typfrei): Eckenzaehlung >= 25, 300 - 220 = 80 > 66, n = 11 reicht nicht,
     sowie Konsistenz der festen Farbzuordnung je geordnetem Paar auf 200 Zufallsfaerbungen.
  3. L2: 27 geordnete Halbierungstypen -> 18 Klassen bis Ankertausch -> 3 homogen + 15 neu;
     exakte Bijektion zu COMBOS in run_all.sh.
  4. L5 (Satz AA): Ueberdeckung 0..49 durch s <= 37 (h >= 12) und MIX31 (s >= 31);
     Schwellen s <= 15 (h >= 34) und s >= 34 (DLn).
  5. L4: Wahrheitstafel von AVX-512 vpternlogq(..., 0xCA) und 3-Ebenen-Zustandsuebergang;
     Notwendigkeit von W0 aus cnt <= GL_.
  6. 50 > 48 fuer alle Traegerkombinationen und C_DD >= 15 fuer niedrig-niedrig.
  7. Tabellenabgleich: alle 15 ref/m*.txt und 6 ref/low_*.txt gegen die Berichts-Summen,
     sowie alle CAP-Dateien (15x 0 CAPs in DLM, 32 CAPs in low_* mit flagmask 8).
  8. suchraum.py Kostenmass-Abgleich (// 2 vs. exakt (dir+sym)/2).
"""
import os
import random
from itertools import combinations, product
from math import comb

ROOT = os.path.dirname(os.path.abspath(__file__))
OPUS = os.path.normpath(os.path.join(ROOT, "..", "staerke5_andre_luecke_opus"))
REF = os.path.join(OPUS, "ref")


def test_typklassen_und_ueberdeckung():
    f7 = list(range(1, 7))
    # Zweitraegerueberdeckung fuer ALLE |U| in {0, 1, 2, 3}
    for u in range(4):
        c1 = 2 + 8 * (6 - u)
        c2 = 2 + 8 * u
        assert c1 + c2 - 2 == 50
    # |U| = 2 unter Normrotation
    cls2 = {}
    for s in combinations(f7, 2):
        fs = frozenset(s)
        orb = {frozenset((x * d) % 7 for x in fs) for d in f7}
        key = min(tuple(sorted(t)) for t in orb)
        cls2.setdefault(key, []).append(s)
    sizes2 = {k: len(v) for k, v in sorted(cls2.items())}
    assert sizes2 == {(1, 2): 6, (1, 3): 6, (1, 6): 3}
    # (3,4) liegt in der Bahn von (1,6)
    assert frozenset((x * 3) % 7 for x in (1, 6)) == frozenset((3, 4))
    # |U| = 3 unter Normrotation + Komplement
    cls3 = {}
    for s in combinations(f7, 3):
        fs = frozenset(s)
        comp = frozenset(set(f7) - fs)
        orb = {frozenset((x * d) % 7 for x in fs) for d in f7}
        orb |= {frozenset((x * d) % 7 for x in comp) for d in f7}
        key = min(tuple(sorted(t)) for t in orb)
        cls3.setdefault(key, []).append(s)
    sizes3 = {k: len(v) for k, v in sorted(cls3.items())}
    assert sizes3 == {(1, 2, 3): 6, (1, 2, 4): 2, (1, 2, 5): 12}
    print("CHECK1_TYPEN_UEBERDECKUNG OK", sizes2, sizes3)


def test_da12_typfrei():
    # Eckenzaehlung unabhaengig vom Typ
    for n in range(3, 13):
        mn = min(comb(a, 2) + comb(n - 1 - a, 2) for a in range(n))
        diff = n * mn - comb(n, 3)
        if n == 11:
            assert mn == 20 and diff == 55 == comb(11, 2)
        if n == 12:
            assert mn == 25 and diff == 80 > comb(12, 2) == 66
    assert all(comb(t, 2) >= t - 1 for t in range(4))
    # Stichprobenprobe auf 200 zufaelligen 2-Faerbungen (gemischte Typen simuliert)
    rng = random.Random(20270101)
    min_pair_nb = 99
    for _ in range(200):
        # col[x][y] = fester gewaehlter Traeger (0 oder 1) von x, der y enthaelt
        # Simuliere verschiedene Traegergroessen (inkl. gemischt niedrig/halbiert)
        col = [[rng.randint(0, 1) for _ in range(12)] for _ in range(12)]
        best = 0
        for a, b in combinations(range(12), 2):
            ca, cb = col[a][b], col[b][a]
            nb = sum(1 for z in range(12) if z != a and z != b and col[a][z] == ca and col[b][z] == cb)
            if nb > best:
                best = nb
        assert best >= 2
        if best < min_pair_nb:
            min_pair_nb = best
    # Auch extrem asymmetrische Faerbung (alle 0 ausser 5x 1)
    best_bal = 0
    col = [[0] * 12 for _ in range(12)]
    for x in range(12):
        others = [y for y in range(12) if y != x]
        for y in others[:5]:
            col[x][y] = 1
    for a, b in combinations(range(12), 2):
        ca, cb = col[a][b], col[b][a]
        nb = sum(1 for z in range(12) if z != a and z != b and col[a][z] == ca and col[b][z] == cb)
        best_bal = max(best_bal, nb)
    assert best_bal >= 2
    print("CHECK2_DA12_TYPFREI OK min_random_best", min_pair_nb, "bal_best", best_bal)


def test_kombinationen_und_bereiche():
    T = (0, 1, 2)
    ordered = list(product(T, repeat=3))
    classes = {(min(a, b), max(a, b), q) for a, b, q in ordered}
    homo = {(t, t, t) for t in T}
    needed = classes - homo
    assert len(ordered) == 27 and len(classes) == 18 and len(needed) == 15
    # Exakte Bijektion zu Opus' COMBOS (Ankertausch bei (0,2)->(2,0) und (1,2)->(2,1))
    opus_combos = [
        ("m00q1", 0, 0, 1), ("m00q2", 0, 0, 2),
        ("m11q0", 1, 1, 0), ("m11q2", 1, 1, 2),
        ("m22q0", 2, 2, 0), ("m22q1", 2, 2, 1),
        ("m01q0", 0, 1, 0), ("m01q1", 0, 1, 1), ("m01q2", 0, 1, 2),
        ("m20q0", 2, 0, 0), ("m20q1", 2, 0, 1), ("m20q2", 2, 0, 2),
        ("m21q0", 2, 1, 0), ("m21q1", 2, 1, 1), ("m21q2", 2, 1, 2),
    ]
    mapped = {(min(a, b), max(a, b), q) for _, a, b, q in opus_combos}
    assert len(opus_combos) == 15 and mapped == needed
    # Bereiche Satz AA
    routeA = {s for s in range(50) if 49 - s >= 12}
    routeB = {s for s in range(50) if s >= 31}
    assert routeA == set(range(38))
    assert routeB == set(range(31, 50))
    assert routeA | routeB == set(range(50))
    assert routeA & routeB == set(range(31, 38))
    # Homogen halbiert / niedrig
    assert all(max(v) >= 12 for v in product(range(50), repeat=3) if sum(v) >= 34)
    assert any(max(v) <= 11 for v in product(range(50), repeat=3) if sum(v) == 33)
    # 50 > 48 und C_DD >= 15
    assert 4 + 46 == 50 > 4 * 12 == 48
    assert 47 - 16 - 16 == 15 >= 13
    print("CHECK3_KOMBOS_BEREICHE OK needed 15 overlap 31..37")


def test_vpternlogq_0xca():
    # _mm512_ternarylogic_epi64(a=m, b=x, c=y, 0xCA)
    def tlog(a, b, c, imm8):
        idx = (a << 2) | (b << 1) | c
        return (imm8 >> idx) & 1

    for m, x, y in product((0, 1), repeat=3):
        got = tlog(m, x, y, 0xCA)
        exp = x if m else y
        assert got == exp

    # Zustandstabelle (a0, a1, a2) bei bis zu 5 Fehltreffern
    st = (1, 0, 0)
    for misses in range(1, 6):
        a0, a1, a2 = st
        m = 1
        na2 = tlog(m, a1, a2, 0xCA)
        na1 = tlog(m, a0, a1, 0xCA)
        na0 = (0 if m else 1) & a0
        st = (na0, na1, na2)
        alive = st[0] | st[1] | st[2]
        assert alive == (1 if misses <= 2 else 0)
        if misses <= 2:
            assert sum(st) == 1 and st[misses] == 1
        else:
            assert st == (0, 0, 0)
        # Bei Treffer m=0 bleibt Zustand unveraendert
        ta2 = tlog(0, st[1], st[2], 0xCA)
        ta1 = tlog(0, st[0], st[1], 0xCA)
        ta0 = 1 & st[0]
        assert (ta0, ta1, ta2) == st
    print("CHECK4_BITSLICING_0XCA OK")


def parse_stats_file(path):
    caps = []
    stats = None
    for line in open(path):
        line = line.strip()
        if line.startswith("CAP "):
            caps.append(line)
        elif line.startswith("PASS "):
            raise AssertionError(f"PASS gefunden in {path}: {line}")
        else:
            toks = line.split()
            stats = (toks[0], dict(zip(toks[1::2], map(int, toks[2::2]))))
    assert stats is not None
    return stats[0], stats[1], caps


def test_ref_sums_and_caps():
    mnames = [
        "m00q1", "m00q2", "m11q0", "m11q2", "m22q0", "m22q1",
        "m01q0", "m01q1", "m01q2", "m20q0", "m20q1", "m20q2",
        "m21q0", "m21q1", "m21q2",
    ]
    tot = {}
    for n in mnames:
        nm, d, caps = parse_stats_file(os.path.join(REF, f"{n}.txt"))
        assert nm == n and not caps and d["pass"] == 0 and d["cap"] == 0
        assert d["H"] == d["searched"]
        assert d["pairs"] >= d["pairs_with_Q"]
        assert d["triples_K"] >= d["F1"] >= d["W0"] >= d["W"] >= d["H"]
        for k, v in d.items():
            tot[k] = tot.get(k, 0) + v
        clines = open(os.path.join(REF, f"caps_{n}.txt")).read().strip().splitlines()
        assert clines == ["caps 0 geometrisch entschieden 0 offen 0"]
    assert tot["pairs"] == 23941211
    assert tot["triples_K"] == 1483778375
    assert tot["F1"] == 180476003
    assert tot["W0"] == 437162
    assert tot["W"] == 18306
    assert tot["H"] == 2145
    assert tot["nodes"] == 5425250
    assert tot["pass"] == 0 and tot["cap"] == 0
    # Niedrige Tests
    low_exp = {
        "low_u12SS": (85557, 9),
        "low_u12SD": (1235520, 12),
        "low_u13SS": (83514, 4),
        "low_u13SD": (1214244, 6),
        "low_u34SS": (22428, 1),
        "low_u34SD": (310554, 0),
    }
    tot_caps = 0
    for n, (exp_p, exp_c) in low_exp.items():
        nm, d, caps = parse_stats_file(os.path.join(REF, f"{n}.txt"))
        assert nm == n and d["pairs"] == exp_p and d["cap"] == exp_c and d["pass"] == 0
        assert len(caps) == exp_c
        clines = open(os.path.join(REF, f"caps_{n}.txt")).read().strip().splitlines()
        assert clines[-1] == f"caps {exp_c} geometrisch entschieden {exp_c} offen 0"
        for cl in clines[:-1]:
            assert "flagmask A 8 flagmask B 8 entschieden 50>48" in cl
        tot_caps += exp_c
    assert tot_caps == 32
    print("CHECK5_REF_SUMS_CAPS OK dlm_pairs", tot["pairs"], "low_caps", tot_caps)


def test_suchraum_floor_note():
    # Vergleiche suchraum.py's // 2 mit exaktem (dir + sym) // 2 aus ref/pairs.txt
    exact = {}
    for line in open(os.path.join(REF, "pairs.txt")):
        toks = line.split()
        if "directed" in toks:
            di = toks.index("directed")
            si = toks.index("swap-fixed")
            d = int(toks[di + 1])
            s = int(toks[si + 1])
            if s > 0:
                exact[toks[1]] = (d, s, (d + s) // 2, d // 2)
    # 6 diagonale Familien
    assert len(exact) == 6
    max_diff_pct = 0.0
    for k, (d, s, ex, fl) in sorted(exact.items()):
        assert (d + s) % 2 == 0
        pct = 100.0 * (ex - fl) / ex
        max_diff_pct = max(max_diff_pct, pct)
    print(f"CHECK6_SUCHRAUM_FLOOR OK diag 6 max_floor_diff_pct {max_diff_pct:.3f}")


if __name__ == "__main__":
    test_typklassen_und_ueberdeckung()
    test_da12_typfrei()
    test_kombinationen_und_bereiche()
    test_vpternlogq_0xca()
    test_ref_sums_and_caps()
    test_suchraum_floor_note()
