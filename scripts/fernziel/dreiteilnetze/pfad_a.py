"""Prüfweg A (nauty/Traces, kanonische Formen): 3- und 4-Teilnetze aller Zweierschnitte.

Idee: Ein Zweierschnitt {w : w_S = v} (|S| = k-2) eines (n, q^k, n-k+1)_q-MDS-Codes ist, auf die übrigen m = n-k+2
Spalten eingeschränkt, ein (m, q^2, m-1)_q-Code, also eine Klasse der Zelle (m, 2) (Spezies eines Netzes).
1. Verteilung der Schnitt-Spezies je Klasse rekursiv über einfache Verkürzungen (Spalte i, Wert a):
     D(C) = 1/(k-2) * sum_{i,a} D(C_{i,a}),  D(Spezies) = {Spezies: 1}
   (jedes Paar (S, v) entsteht aus genau k-2 Wahlen der ersten verkürzten Spalte). Jede Verkürzung wird per
   kanonischer Form (Traces) einer bekannten Klasse der Tabelle zugeordnet; unbekannte Klassen wären ein Fehler.
2. Je Spezies: jedes Spaltentripel als 3-Spalten-Code -> Hauptklasse des Lateinischen Quadrats (kanonische Form;
   Code-Äquivalenz von OA(q^2; 2, 3, q) = Hauptklassen-Äquivalenz), Vergleich mit den Cayleytafeln aller Gruppen
   der Ordnung q. Jedes Quadrupel -> Netz-Isomorphieklasse, Vergleich mit allen 4-Teilnetzen von AG(2, q).
   Für Nicht-Gruppen-Quadrate: Hash, |Autoparatopie-Gruppe| (dreadnaut), Interkalate.
Ausgabe: pfad_a.json (je Klasse Zähler, mit Pfad B verglichen in vergleich.py) und lesbarer Bericht."""
import json, sys, itertools, time
from fractions import Fraction
from multiprocessing import Pool
from species import code_graph
from nautyutil import canon_hash, aut

# ---------- endliche Körper GF(p^e) (nur für die Vergleichsobjekte AG(2, q)) ----------
IRRED = {7: (7, 1, None), 8: (2, 3, None), 9: (3, 2, None)}   # (p, e); Reduktion in gf()

def gf(q):
    """Elemente als Ganzzahlen 0..q-1 (Koeffizientenvektor zur Basis p), add/mul als Tafeln."""
    p, e, _ = IRRED.get(q, (q, 1, None))   # Primzahl q: Restklassen
    def vec(a): return [(a // p ** i) % p for i in range(e)]
    def num(v): return sum(c * p ** i for i, c in enumerate(v))
    def polymul(a, b):
        r = [0] * (2 * e - 1)
        for i, x in enumerate(vec(a)):
            for j, y in enumerate(vec(b)): r[i + j] = (r[i + j] + x * y) % p
        # Reduktion: q = 8: x^3 = x + 1; q = 9: x^2 = -1 (x^2 + 1 irreduzibel über GF(3))
        for d in range(2 * e - 2, e - 1, -1):
            c = r[d]; r[d] = 0
            if q == 8: r[d - 3] = (r[d - 3] + c) % p; r[d - 2] = (r[d - 2] + c) % p
            if q == 9: r[d - 2] = (r[d - 2] - c) % p
        return num(r[:e])
    add = [[num([(x + y) % p for x, y in zip(vec(a), vec(b))]) for b in range(q)] for a in range(q)]
    mul = [[polymul(a, b) if e > 1 else a * b % p for b in range(q)] for a in range(q)]
    # Körpertest
    for a in range(1, q): assert sorted(mul[a][b] for b in range(1, q)) == list(range(1, q))
    return add, mul

def ag_4subnet_hashes(q):
    add, mul = gf(q)
    neg = [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]
    slopes = list(range(q)) + ["inf"]
    pts = [(x, y) for x in range(q) for y in range(q)]
    def col(s):  # Geradenindex des Punktes in Richtung s
        return [x if s == "inf" else add[y][neg[mul[s][x]]] for x, y in pts]
    cols = {s: col(s) for s in slopes}
    hs = set()
    for S4 in itertools.combinations(slopes, 4):
        words = list(zip(*[cols[s] for s in S4]))
        hs.add(canon_hash(*code_graph(words, 4, q)))
    h3 = canon_hash(*code_graph(list(zip(*[cols[s] for s in slopes[:3]])), 3, q))
    return hs, h3

def transl_4subnet_hashes(q):
    """Alle Translations-4-Netze der Ordnung q = p^e: Punkte G^2, G = F_p^e, Klassen x = c, y = c, y = -x + c,
    y = phi(x) + c mit phi in GL(e, p), phi + I invertierbar (Komponenten einer partiellen Spreizung)."""
    p, e, _ = IRRED.get(q, (q, 1, None))
    vec = lambda a: tuple((a // p ** i) % p for i in range(e))
    num = lambda v: sum(c * p ** i for i, c in enumerate(v))
    hs = set()
    def inv(M):
        seen = set()
        for a in range(q):
            v = vec(a); w = tuple(sum(M[i][j] * v[j] for j in range(e)) % p for i in range(e))
            seen.add(w)
        return len(seen) == q
    for ent in itertools.product(range(p), repeat=e * e):
        M = [list(ent[i * e:(i + 1) * e]) for i in range(e)]
        MI = [[(M[i][j] + (i == j)) % p for j in range(e)] for i in range(e)]
        if not (inv(M) and inv(MI)): continue
        def ph(a):
            v = vec(a); return num(tuple(sum(M[i][j] * v[j] for j in range(e)) % p for i in range(e)))
        add = lambda a, b: num(tuple((x + y) % p for x, y in zip(vec(a), vec(b))))
        neg = lambda a: num(tuple((-x) % p for x in vec(a)))
        words = [(x, y, add(y, x), add(y, neg(ph(x)))) for x in range(q) for y in range(q)]
        hs.add(canon_hash(*code_graph(words, 4, q)))
    return hs

# ---------- Gruppen der Ordnung q (Cayleytafeln) ----------
def groups(q):
    G = {}
    def table(elems, mulf):
        ix = {g: i for i, g in enumerate(elems)}
        return [[ix[mulf(a, b)] for b in elems] for a in elems]
    if q == 7: G["Z7"] = table(list(range(7)), lambda a, b: (a + b) % 7)
    if q == 9:
        G["Z9"] = table(list(range(9)), lambda a, b: (a + b) % 9)
        G["Z3^2"] = table([(a, b) for a in range(3) for b in range(3)], lambda x, y: ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3))
    if q == 8:
        G["Z8"] = table(list(range(8)), lambda a, b: (a + b) % 8)
        G["Z4xZ2"] = table([(a, b) for a in range(4) for b in range(2)], lambda x, y: ((x[0] + y[0]) % 4, (x[1] + y[1]) % 2))
        G["Z2^3"] = table(list(range(8)), lambda a, b: a ^ b)
        # D4 = <r, s | r^4 = s^2 = 1, s r s = r^-1>, Elemente (i, j) = r^i s^j
        G["D4"] = table([(i, j) for i in range(4) for j in range(2)],
                        lambda x, y: ((x[0] + (y[0] if x[1] == 0 else -y[0])) % 4, (x[1] + y[1]) % 2))
        # Q8 als Einheitsquaternionen (Vorzeichen, Achse)
        def qm(x, y):
            (s1, a1), (s2, a2) = x, y
            T = {(0, 0): (1, 0), (0, 1): (1, 1), (0, 2): (1, 2), (0, 3): (1, 3),
                 (1, 0): (1, 1), (2, 0): (1, 2), (3, 0): (1, 3),
                 (1, 1): (-1, 0), (2, 2): (-1, 0), (3, 3): (-1, 0),
                 (1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
                 (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}
            s, a = T[(a1, a2)]
            return (s1 * s2 * s, a)
        G["Q8"] = table([(s, a) for s in (1, -1) for a in range(4)], qm)
    for nm, T in G.items():   # Gruppenaxiome prüfen
        r = range(q)
        assert all(T[T[a][b]][c] == T[a][T[b][c]] for a in r for b in r for c in r), nm
    return G

def interkalate(words):
    q = max(max(w) for w in words) + 1
    L = {(a, b): c for a, b, c in words}
    return sum(1 for r1, r2 in itertools.combinations(range(q), 2) for c1, c2 in itertools.combinations(range(q), 2)
               if L[r1, c1] == L[r2, c2] and L[r1, c2] == L[r2, c1])

# ---------- Spezies-Analyse ----------
def analyse_species(args):
    h, words, q, ghash, aghash = args[:5]
    trhash = args[5] if len(args) > 5 else set()
    m = len(words[0])
    tri, quad = {}, {}
    sqinfo = {}
    for T in itertools.combinations(range(m), 3):
        w3 = [tuple(w[i] for i in T) for w in words]
        hh = canon_hash(*code_graph(w3, 3, q))
        tri[T] = ghash.get(hh, "L:" + hh[:10])
        if hh not in ghash and hh[:10] not in sqinfo:
            _, grp = aut(*code_graph(w3, 3, q))
            sqinfo[hh[:10]] = {"aut": grp, "interkalate": interkalate(w3)}
    for Q in itertools.combinations(range(m), 4):
        w4 = [tuple(w[i] for i in Q) for w in words]
        hh = canon_hash(*code_graph(w4, 4, q))
        quad[Q] = (hh in aghash, hh in trhash)
    return h, {"m": m, "tri": {",".join(map(str, T)): v for T, v in tri.items()},
               "quad": {",".join(map(str, Q)): v[0] for Q, v in quad.items()},
               "transl": {",".join(map(str, Q)): v[1] for Q, v in quad.items()}, "sqinfo": sqinfo}

def shortenings(args):
    words, n, q, i = args
    out = []
    if True:
        for a in range(q):
            sw = [w[:i] + w[i + 1:] for w in words if w[i] == a]
            out.append(canon_hash(*code_graph(sw, n - 1, q)))
    return out

def main(q, files, outname, procs=4):
    T0 = time.time()
    C = []
    for f in files: C += json.load(open(f))
    for e in C: e["words"] = [tuple(w) for w in e["words"]]
    byhash = {}
    for e in C: byhash[(e["n"], e["k"], e["hash"])] = e
    G = groups(q)
    ghash = {canon_hash(*code_graph([(a, b, T[a][b]) for a in range(q) for b in range(q)], 3, q)): nm for nm, T in G.items()}
    assert len(ghash) == len(G), "Gruppentafeln nicht paarweise verschieden"
    aghash, h3 = ag_4subnet_hashes(q)
    trhash = transl_4subnet_hashes(q)
    assert aghash <= trhash
    print(f"q={q}: Gruppen {list(G)}; AG(2,{q}): {len(aghash)} Isomorphieklassen von 4-Teilnetzen; "
          f"{len(trhash)} Klassen von Translations-4-Netzen; 3-Teilnetz von AG = {ghash.get(h3)}  [{time.time()-T0:.0f} s]", flush=True)
    # 1. Spezies-Analyse für alle Klassen mit k = 2
    sp = [e for e in C if e["k"] == 2]
    with Pool(procs) as P:
        SA = dict(P.map(analyse_species, [(e["hash"], e["words"], q, ghash, aghash, trhash) for e in sp]))
    print(f"  {len(sp)} Spezies analysiert  [{time.time()-T0:.0f} s]", flush=True)
    # 2. Verkürzungen
    hi = [e for e in C if e["k"] >= 3]
    jobs = [(e["words"], e["n"], q, i) for e in hi for i in range(e["n"])]
    with Pool(procs) as P:
        SH = P.map(shortenings, jobs, chunksize=1)
    print(f"  Verkürzungen von {len(hi)} Klassen  [{time.time()-T0:.0f} s]", flush=True)
    short, j = {}, 0
    for e in hi:
        short[(e["n"], e["k"], e["hash"])] = sum(SH[j:j + e["n"]], []); j += e["n"]
    memo = {}
    def D(key):
        if key in memo: return memo[key]
        n, k, h = key
        if k == 2:
            r = {h: Fraction(1)}
        else:
            r = {}
            for hh in short[key]:
                kk = (n - 1, k - 1, hh)
                assert kk in byhash, f"Verkürzung von {key} nicht in der Tabelle: {kk}"
                for s, c in D(kk).items(): r[s] = r.get(s, 0) + c / (k - 2)
        memo[key] = r
        return r
    res = []
    for e in sorted(C, key=lambda e: (e["k"], e["n"], e["name"])):
        key = (e["n"], e["k"], e["hash"])
        d = D(key)
        assert all(c.denominator == 1 for c in d.values())
        cnt = {"schnitte": 0, "quadrate": 0, "vier": 0, "desarg": 0, "interkalate_nichtgruppe": 0,
               "typen": {}, "nichtgruppe_klassen": {}, "ea_vert": [0] * 5, "desarg_nach_ea": [0] * 5, "spezies": {},
               "grp_vert": [0] * 5, "transl": 0}
        ea_names = {"Z7", "Z2^3", "Z3^2"}
        for s, c in d.items():
            c = int(c); A = SA[s]
            cnt["schnitte"] += c; cnt["spezies"][s[:10]] = c
            for T, v in A["tri"].items():
                cnt["quadrate"] += c
                if v.startswith("L:"):
                    cnt["typen"]["keine"] = cnt["typen"].get("keine", 0) + c
                    cnt["nichtgruppe_klassen"][v[2:]] = cnt["nichtgruppe_klassen"].get(v[2:], 0) + c
                    cnt["interkalate_nichtgruppe"] += c * A["sqinfo"][v[2:]]["interkalate"]
                else:
                    cnt["typen"][v] = cnt["typen"].get(v, 0) + c
            for Q, v in A["quad"].items():
                a = list(map(int, Q.split(",")))
                ea = sum(A["tri"][",".join(map(str, T))] in ea_names for T in itertools.combinations(a, 3))
                gr = sum(not A["tri"][",".join(map(str, T))].startswith("L:") for T in itertools.combinations(a, 3))
                cnt["vier"] += c; cnt["desarg"] += c * v; cnt["ea_vert"][ea] += c; cnt["desarg_nach_ea"][ea] += c * v
                cnt["grp_vert"][gr] += c; cnt["transl"] += c * A["transl"][Q]
        sqinfo = {}
        for s in d:
            sqinfo.update(SA[s]["sqinfo"])
        cnt["sqinfo"] = {h: sqinfo[h] for h in cnt["nichtgruppe_klassen"]}
        res.append({"q": q, "n": e["n"], "k": e["k"], "name": e["name"], "hash": e["hash"][:10], **cnt})
    json.dump(res, open(outname, "w"), indent=0)
    print(f"  fertig  [{time.time()-T0:.0f} s]", flush=True)

if __name__ == "__main__":
    q = int(sys.argv[1]); out = sys.argv[2]; files = sys.argv[3:]
    main(q, files, out)
