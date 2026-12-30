"""§§2-4 der Vorlage an Korang-5-Lifts, q = 5, 7: exakte kombinatorische Schritte.
L2: lokale Schranke (Zaehlform) fuer jede Schwelle s;
L3: Hilfsrichtung, S >= e und Paarsumme;
L4: gemeinsame Symbole -> verschiedene B_jl-Klassen mit e >= 1 auf einer Geraden der Richtung v_i;
L5: Umkehrzaehlung (Geraden mit >= s Traegerpunkten)."""
import random
from itertools import combinations, product
from math import comb
from feld import annullator, schluessel, add, pruef_schicht, rang

random.seed(4711)


def normkurve(p):
    return [(1, t, t * t % p, t ** 3 % p, t ** 4 % p) for t in range(p)]


def rand6(p):
    unit = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    return [(1, t) + (unit[t] if t < 3 else (0, 0, 0)) for t in range(p)]


def U0(p):
    return [(0, 0) + y for y in product(range(p), repeat=3)]


def E_zufall(p, n):
    kand = [(0, b) + y for b in range(1, p) for y in product(range(p), repeat=3)]
    return random.sample(kand, n)


def E_rand6(p):
    return [(0, b) + y for b in range(1, p) for y in ((0, 0, 0), (1, 0, 0))]


def E_stern(p, cols):
    out = set()
    for j in range(1, p):
        for b in range(1, p):
            out.add(tuple(b * (x - y) % p for x, y in zip(cols[0], cols[j])))
    return sorted(out)


def faelle(p):
    nk = normkurve(p)
    r6 = rand6(p)
    yield "normkurve+E_zufall(2q)", nk, U0(p) + E_zufall(p, 2 * p)
    yield "stern", nk, U0(p) + E_stern(p, nk)
    yield "rand6", r6, U0(p) + E_rand6(p)
    yield "rand6+E_zufall(2q)", r6, U0(p) + E_zufall(p, 2 * p)


def pruefe(name, cols, W, p):
    n = len(cols)
    fasern, delta = pruef_schicht(cols, W, p)
    e = {}
    for (i, j), (ann, cnt) in fasern.items():
        e[i, j] = e[j, i] = (ann, cnt)
    def ev(i, j, w):
        ann, cnt = e[i, j]
        return cnt.get(schluessel(ann, w, p), 0) - 1
    mplane = {}
    for (i, j), (_, cnt) in fasern.items():
        mplane[i, j] = mplane[j, i] = max(cnt.values()) - 1

    # ---- L2: lokale Schranke
    l2 = 0
    for i in range(n):
        raeume = {}
        for j, k in combinations([x for x in range(n) if x != i], 2):
            if rang([cols[i], cols[j], cols[k]], p) < 3:
                continue
            ann = annullator([cols[i], cols[j], cols[k]], p, 5)
            raeume.setdefault(tuple(ann), ann)
        for ann in raeume.values():
            inU = [j for j in range(n) if j != i and schluessel(ann, cols[j], p) == (0, 0)]
            klassen = {}
            for w in W:
                kk = schluessel(ann, w, p)
                klassen[kk] = klassen.get(kk, 0) + 1
            assert len(klassen) == p * p and min(klassen.values()) >= p
            b = [c - p for c in klassen.values()]
            ebenen = {}
            for j in inU:
                ebenen.setdefault(tuple(e[i, j][0]), mplane[i, j])
            for s in range(1, p):
                schwer = sum(1 for m in ebenen.values() if m >= s)
                schranke = sum(comb(p + bb, 2) for bb in b if bb >= s) / comb(1 + s, 2)
                assert schwer <= schranke + 1e-9
                l2 += 1

    # ---- L3: Hilfsrichtung
    l3 = 0
    for i, j in permutations2(n):
        ann_ij, cnt_ij = e[i, j]
        for k in range(n):
            if k in (i, j) or rang([cols[i], cols[j], cols[k]], p) < 3:
                continue
            annU = annullator([cols[i], cols[j], cols[k]], p, 5)
            ann_ik, cnt_ik = e[i, k]
            # Ueberschuss je U-Klasse und e_ik in ihr
            proU = {}
            for w in W:
                proU.setdefault(schluessel(annU, w, p), []).append(w)
            for wz in W:
                ez = ev(i, j, wz)
                if ez < 1:
                    continue
                pts = proU[schluessel(annU, wz, p)]
                klassen = {}
                for w in pts:
                    kk = schluessel(ann_ik, w, p)
                    klassen[kk] = klassen.get(kk, 0) + 1
                assert len(klassen) == p  # q k-Parallelen, jede getroffen
                S = sum(c - 1 for c in klassen.values())
                assert S == len(pts) - p and S >= ez
                es = [c - 1 for c in klassen.values()]
                if max(es) * 2 < S:
                    assert 2 * (S * S - sum(x * x for x in es)) >= S * S
                l3 += 1

    # ---- L4: gemeinsame Symbole an einer gemeinsamen i-Geraden
    l4 = 0
    for i in range(n):
        c = next(t for t in range(5) if cols[i][t])
        inv = pow(cols[i][c], -1, p)
        U = {}
        for j in range(n):
            if j == i:
                continue
            for w in W:
                for t in range(1, p):
                    pt = add(w, cols[j], p, -t)
                    b = pt[c] * inv % p
                    base = add(pt, cols[i], p, -b)
                    U.setdefault(base, {}).setdefault(j, set()).add(b)
        for base, Uj in U.items():
            for j, l in combinations(sorted(Uj), 2):
                if rang([cols[i], cols[j], cols[l]], p) < 3:
                    continue
                gem = Uj[j] & Uj[l]
                if not gem:
                    continue
                ann_jl, cnt_jl = e[j, l]
                kl = [schluessel(ann_jl, add(base, cols[i], p, b), p) for b in gem]
                assert len(set(kl)) == len(gem)
                assert all(cnt_jl.get(k, 0) >= 2 for k in kl)
                # kollinear in V/B_jl in Richtung pi(v_i)
                d = schluessel(ann_jl, cols[i], p)
                k0 = schluessel(ann_jl, base, p)
                for b, k in zip(gem, kl):
                    assert k == tuple((x + b * y) % p for x, y in zip(k0, d))
                l4 += 1

    # ---- L5: Umkehrzaehlung, Geraden der Richtung pi_jl(v_i)
    l5 = 0
    for j, l in combinations(range(n), 2):
        ann_jl, cnt_jl = e[j, l]
        supp = [k for k, v in cnt_jl.items() if v >= 2]
        for s in range(2, p + 1):
            geraden = set()
            for i in range(n):
                if i in (j, l):
                    continue
                d = schluessel(ann_jl, cols[i], p)
                if not any(d):
                    continue
                for k0 in supp:
                    lin = frozenset(tuple((x + b * y) % p for x, y in zip(k0, d)) for b in range(p))
                    if sum(1 for k in lin if cnt_jl.get(k, 0) >= 2) >= s:
                        geraden.add(lin)
            assert len(geraden) * s * (s - 1) <= len(supp) * (len(supp) - 1)
            l5 += 1
    mmax = max(mplane.values())
    print(f"p={p} {name:24s} delta={delta} m_max={mmax} L2={l2} L3={l3} L4={l4} L5={l5}")


def permutations2(n):
    return [(i, j) for i in range(n) for j in range(n) if i != j]


def stern_gemeinsam(p):
    """Astras Zaehlung in §7: Symbole an der Geraden <v_0> durch 0, Summe ueber geordnete j != k."""
    cols = normkurve(p)
    W = set(U0(p) + E_stern(p, cols))
    sym = {j: {b for b in range(p) if any(add(tuple(b * x % p for x in cols[0]), cols[j], p, t) in W
                                           for t in range(1, p))} for j in range(1, p)}
    return sum(len(sym[j] & sym[k]) for j in sym for k in sym if j != k)


print("== k2: lokale Schritte §§2-4 ==")
for p in (5, 7, 11):
    g = stern_gemeinsam(p)
    assert g == (p - 1) ** 2 * (p - 2)
    print(f"p={p} stern: gemeinsame Symbole (Astra §7) = {g} = (p-1)^2(p-2)")
for p in (5, 7):
    for name, cols, W in faelle(p):
        pruefe(name, cols, W, p)
