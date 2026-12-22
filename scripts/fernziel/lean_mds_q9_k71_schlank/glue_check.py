#!/usr/bin/env python3
"""Eigene Verklebung (unabhaengig von Dots glue.py/check_glue.py) und Klassenbestimmung der Ergebnisse.

Aufruf: glue_check.py <repo> <X-id> <i> <format> <dir> [--expect n07k3-01]
  <dir>/<a>.txt fuer a = 0..8: Streifen S(i, a), Format 'dot' (stripe.cpp --all) oder 'tmpl' (strip_tmpl.c).
Schritte:
 1. Streifen kanonisieren: (Basis, Menge der 8 Aussengruppen), Woerter in Originalsymbolen von X auf J = Spalten != i.
 2. Gemeinsame Wahl je a (exakte Deckung aller Tripel auf J durch alle 729 Woerter).
 3. Aussenschichten: je Label eine Gruppe je Streifen, Paare auf J disjunkt (die Paare mit Spalte i sind automatisch);
    die 8 Schichten muessen die 72 Gruppen zerlegen.
 4. Jeder vollstaendige Code: 729 Woerter (Spalte i = a, Spalten J, Spalte 6 = Label); MDS-Test (alle 35 Tripel),
    Schicht Label 0 = X.
 5. Klasse: Spalte 6 so umbenennen, dass der Code GF(9)-linear wird (expliziter Test), dann eine Projektivitaet
    (mit Frobenius) der 7 Punkte in PG(2,9) auf die Punkte des Vertreters suchen und die resultierende Aequivalenz
    Wort fuer Wort pruefen.
"""
import sys, gzip, itertools, pathlib, json

repo = pathlib.Path(sys.argv[1]); xid = sys.argv[2]; I = int(sys.argv[3]); fmt = sys.argv[4]
root = pathlib.Path(sys.argv[5])
expect = sys.argv[sys.argv.index('--expect') + 1] if '--expect' in sys.argv else None

sys.path.insert(0, str(repo / 'data/mds_q9'))
from check_mds_q9 import gadd, gmul, is_mds  # GF(9)-Arithmetik und MDS-Test des Datensatzpruefers

def load(cid):
    with gzip.open(repo / f'data/mds_q9/codes/{cid}.txt.gz', 'rt') as fh:
        return [tuple(map(int, l.split())) for l in fh.read().splitlines()]

X = load(xid)
Jc = [c for c in range(6) if c != I]

def decode(h):
    v = [0] * 5
    for k in range(4, -1, -1): h, v[k] = divmod(h, 9)
    return tuple(v)

def read_strips(a):
    S = set()
    for line in (root / f'{a}.txt').read_text().splitlines():
        z = list(map(int, line.split()))
        if not z: continue
        if fmt == 'dot':
            assert len(z) == 81
            ws = [decode(h) for h in z]; groups = [frozenset(ws[9 * g:9 * g + 9]) for g in range(9)]
        else:
            assert len(z) == 81 * 6
            groups = [set() for _ in range(9)]
            for r in range(81): groups[z[6 * r + 5]].add(tuple(z[6 * r:6 * r + 5]))
            groups = [frozenset(g) for g in groups]
        base = frozenset(tuple(x[c] for c in Jc) for x in X if x[I] == a)
        assert groups[0] == base and all(len(g) == 9 for g in groups)
        S.add((groups[0], frozenset(groups[1:])))
    return sorted(S, key=lambda s: sorted(sorted(g) for g in s[1]))

strips = [read_strips(a) for a in range(9)]
print('Streifen je Symbol a:', [len(s) for s in strips])

T3 = list(itertools.combinations(range(5), 3)); P2 = list(itertools.combinations(range(5), 2))
def tri_set(words): return {(t, tuple(w[c] for c in t)) for w in words for t in T3}

# 2. gemeinsame Deckung
TS = [[tri_set(set(s[0]).union(*s[1])) for s in st] for st in strips]
joins = []
def go(a, used, seq):
    if a == 9: joins.append(seq); return
    for j, t in enumerate(TS[a]):
        if not (t & used): go(a + 1, used | t, seq + [j])
go(0, set(), [])
print('gemeinsame Tripeldeckungen:', len(joins))

def pairs(g): return {(p, (w[p[0]], w[p[1]])) for w in g for p in P2}

codes = []
for seq in joins:
    G = [sorted(strips[a][seq[a]][1], key=sorted) for a in range(9)]
    PG = [[pairs(g) for g in G[a]] for a in range(9)]
    fams = []
    def fam(a, used, sel):
        if a == 9: fams.append(tuple(sel)); return
        for j, pp in enumerate(PG[a]):
            if not (pp & used): fam(a + 1, used | pp, sel + [j])
    fam(0, set(), [])
    parts = []
    def part(rest, chosen):
        if not rest: parts.append(list(chosen)); return
        first = min(rest)
        for F in fams:
            cells = {(a, F[a]) for a in range(9)}
            if first in cells and cells <= rest: part(rest - cells, chosen + [F])
    part({(a, j) for a in range(9) for j in range(8)}, [])
    print('  Deckung', seq, ': passende Einzelschichten', len(fams), ', Zerlegungen', len(parts))
    for P in parts:
        W = []
        for a in range(9):
            for w in strips[a][seq[a]][0]: W.append((a, w, 0))
            for s, F in enumerate(P, 1):
                for w in G[a][F[a]]: W.append((a, w, s))
        code = []
        for a, w, s in W:
            v = [0] * 7; v[I] = a
            for k, c in enumerate(Jc): v[c] = w[k]
            v[6] = s; code.append(tuple(v))
        assert len(set(code)) == 729 and is_mds(code, 7, 3)
        assert sorted(v[:6] for v in code if v[6] == 0) == sorted(X)
        codes.append(code)
print('vollstaendige Codes:', len(codes))

# 5. Klasse
INV = {s: next(t for t in range(1, 9) if gmul(s, t) == 1) for s in range(1, 9)}
neg1 = next(s for s in range(9) if gadd(s, 1) == 0)

def linear_relabel(code):
    """Sucht Umbenennung der Spalte 6, so dass der Code (Symbole sonst unveraendert) GF(9)-linear ist.
    Liefert Erzeugermatrix (3 x 7) oder None."""
    words = set(code)
    zero = (0,) * 7
    L0 = [v for v in code if v[6] == 0]
    if (0,) * 6 not in {v[:6] for v in L0}: return None
    # X-Teil: zwei Basisvektoren
    base6 = {v[:6] for v in L0}
    b1 = next(v[:6] for v in L0 if v[:6] != (0,) * 6)
    b2 = next(v[:6] for v in L0 if v[:6] not in {tuple(gmul(c, x) for x in b1) for c in range(9)})
    u = next(v for v in code if v[6] != 0)
    lab_of = {v[:6]: v[6] for v in code}
    relab = {0: 0}
    for c in range(1, 9):
        uc = tuple(gmul(c, x) for x in u[:6])
        lbl = set()
        for x in base6:
            y = tuple(gadd(p, q) for p, q in zip(x, uc))
            if y not in lab_of: return None
            lbl.add(lab_of[y])
        if len(lbl) != 1: return None
        relab[lbl.pop()] = c
    if sorted(relab) != list(range(9)): return None
    lin = {v[:6] + (relab[v[6]],) for v in code}
    g1 = b1 + (0,); g2 = b2 + (0,); g3 = u[:6] + (1,)
    span = {tuple(gadd(gadd(gmul(a, p), gmul(b, q)), gmul(c, r)) for p, q, r in zip(g1, g2, g3))
            for a in range(9) for b in range(9) for c in range(9)}
    return (g1, g2, g3, relab) if span == lin else None

def points(G):
    """Spalten der Erzeugermatrix als normierte Punkte von PG(2,9)."""
    P = []
    for j in range(7):
        v = [G[0][j], G[1][j], G[2][j]]
        k = next(i for i in range(3) if v[i])
        s = INV[v[k]]; P.append(tuple(gmul(s, x) for x in v))
    return P

def det3(M):
    def m(a, b): return gmul(a, b)
    t1 = m(M[0][0], gadd(m(M[1][1], M[2][2]), m(neg1, m(M[1][2], M[2][1]))))
    t2 = m(M[0][1], gadd(m(M[1][0], M[2][2]), m(neg1, m(M[1][2], M[2][0]))))
    t3 = m(M[0][2], gadd(m(M[1][0], M[2][1]), m(neg1, m(M[1][1], M[2][0]))))
    return gadd(gadd(t1, m(neg1, t2)), t3)

def solve_proj(src, dst):
    """Projektivitaet (3x3, bis auf Skalar) mit src[i] -> dst[i] fuer 4 Punkte in allgemeiner Lage; Brute Force
    ueber Spaltenskalierungen: M = [l0 d0 | l1 d1 | l2 d2] * inv([s0 s1 s2]); l so, dass s3 -> d3."""
    def matmul(Am, Bm): return [[ (lambda r, c: __import__('functools').reduce(gadd, [gmul(Am[r][k], Bm[k][c]) for k in range(3)]))(r, c) for c in range(3)] for r in range(3)]
    def inv3(M):
        d = det3(M)
        if d == 0: return None
        di = INV[d]
        C = [[0] * 3 for _ in range(3)]
        for r in range(3):
            for c in range(3):
                mm = [[M[i][j] for j in range(3) if j != c] for i in range(3) if i != r]
                minor = gadd(gmul(mm[0][0], mm[1][1]), gmul(neg1, gmul(mm[0][1], mm[1][0])))
                if (r + c) % 2: minor = gmul(neg1, minor)
                C[c][r] = gmul(di, minor)
        return C
    Sm = [[src[j][i] for j in range(3)] for i in range(3)]
    Si = inv3(Sm)
    if Si is None: return None
    for l0 in range(1, 9):
        for l1 in range(1, 9):
            for l2 in range(1, 9):
                Dm = [[gmul([l0, l1, l2][j], dst[j][i]) for j in range(3)] for i in range(3)]
                M = matmul(Dm, Si)
                img = [__import__('functools').reduce(gadd, [gmul(M[i][k], src[3][k]) for k in range(3)]) for i in range(3)]
                k = next((i for i in range(3) if img[i]), None)
                if k is None: continue
                s = INV[img[k]]
                if tuple(gmul(s, x) for x in img) == dst[3]: return M
    return None

def apply_point(M, p, frob):
    if frob: p = tuple(gmul(x, gmul(x, x)) for x in p)  # x -> x^3
    img = [__import__('functools').reduce(gadd, [gmul(M[i][k], p[k]) for k in range(3)]) for i in range(3)]
    k = next(i for i in range(3) if img[i]); s = INV[img[k]]
    return tuple(gmul(s, x) for x in img)

def find_equiv(Gs, Gt):
    Ps, Pt = points(Gs), points(Gt)
    frame = None
    for q in itertools.combinations(range(7), 4):
        if all(det3([Ps[i] for i in t]) for t in itertools.combinations(q, 3)): frame = q; break
    for frob in (0, 1):
        src = [tuple(gmul(x, gmul(x, x)) for x in Ps[i]) if frob else Ps[i] for i in frame]
        for img in itertools.permutations(range(7), 4):
            dst = [Pt[i] for i in img]
            if any(det3([dst[i] for i in t]) == 0 for t in itertools.combinations(range(4), 3)): continue
            M = solve_proj(src, dst)
            if M is None: continue
            mp = [apply_point(M, Ps[j], frob) for j in range(7)]
            if sorted(mp) == sorted(Pt): return M, frob, [Pt.index(p) for p in mp]
    return None

if expect:
    Y = load(expect)
    # Vertreter: als linearer Code abgelegt (Datensatz); Erzeugermatrix aus Woertern
    Yset = set(Y)
    gens = []
    span = {(0,) * 7}
    for w in Y:
        if w in span: continue
        gens.append(w)
        span = {tuple(gadd(x, gmul(c, y)) for x, y in zip(s, w)) for s in span for c in range(9)}
        if len(gens) == 3: break
    assert span == Yset, 'Vertreter nicht linear'
    Gt = gens
    nok = 0
    for code in codes:
        r = linear_relabel(code)
        assert r is not None, 'Code nicht linear nach Umbenennung von Spalte 6'
        g1, g2, g3, relab = r
        eq = find_equiv([g1, g2, g3], Gt)
        assert eq is not None, 'keine Projektivitaet gefunden'
        M, frob, perm = eq
        # Aequivalenz explizit: Punkte j -> perm[j]; Codewoerter x*G_s -> (x*G_s) durch Spaltenskalierung + Frobenius
        # Wortweise Pruefung: Bild jedes Wortes ist Wort von Y nach Spaltenpermutation und Spaltensymbolabbildung.
        lin = [v[:6] + (relab[v[6]],) for v in code]
        # Semilineare Monomialabbildung y_{perm[j]} = c_j * fr(v_j): c_0..c_2 durchprobieren (8^3),
        # c_3..c_6 sind dann ueber die Projektion auf die Spalten 0,1,2 (Staerke 3: bijektiv) festgelegt.
        def fr(x): return gmul(x, gmul(x, x)) if frob else x
        T = (0, 1, 2)
        Yidx = {tuple(y[perm[j]] for j in T): y for y in Y}
        done = False
        for c in itertools.product(range(1, 9), repeat=3):
            rest = {}; good = True
            for v in lin:
                y = Yidx[tuple(gmul(c[k], fr(v[T[k]])) for k in range(3))]
                for j in range(3, 7):
                    a_, b_ = fr(v[j]), y[perm[j]]
                    if a_ == 0:
                        if b_ != 0: good = False; break
                        continue
                    if rest.setdefault(j, gmul(b_, INV[a_])) != gmul(b_, INV[a_]): good = False; break
                if not good: break
            if good and len(rest) == 4:
                cvec = list(c) + [rest[j] for j in range(3, 7)]; done = True; break
        assert done, 'keine Skalierung gefunden'
        # endgueltige Wort-fuer-Wort-Pruefung der Aequivalenz code -> Y
        image = set()
        for v in code:
            w = list(v[:6]) + [relab[v[6]]]
            y = [0] * 7
            for j in range(7): y[perm[j]] = gmul(cvec[j], fr(w[j]))
            image.add(tuple(y))
        assert image == set(Y)
        nok += 1
    print(f'aequivalent zu {expect} (explizite Abbildung, wortweise geprueft): {nok} von {len(codes)}')
print('FERTIG')
