"""Erzeugt den Datensatz data/mds_q9 aus der Klassifikationstabelle (MDS_Q9_TABELLE_CA_OPUS.md).

Nur Erzeugung, nicht Prüfung. Läuft im Arbeitsverzeichnis scripts/fernziel/q9_tabelle_ca/work (nach setup_work.sh,
gen_classes.py, table.py) und braucht nauty/Traces, sympy und die Programme aus mds_q9_t7 (unverändert).
Aufruf: build_dataset.py <work-Verzeichnis> <Zielverzeichnis data/mds_q9>.

Je Klasse wird ein Vertreter in einer "schönen" Beschriftung abgelegt:
  - lineare Klassen: als GF(9)-linearer Code in der Standardkodierung s = a + 3b <-> a + b*i, i^2 = -1
    (Vertreter aus gf9lin.py, per Körperisomorphismus umkodiert);
  - additive, nicht lineare Klassen: als GF(3)-linearer Code (Symbol s <-> (a, b) in GF(3)^2), Beschriftung aus dem
    Zertifikat von additive.py; für (8, 9^3, 6) wird, wenn kanonisch gleich, der Code von Ball-Gamboa-Lavrauw genommen;
  - übrige Klassen: Wörter wie in classes.json.
Jede Umkodierung wird mit Traces gegen den kanonischen Hash der Tabelle geprüft (gleiche Klasse)."""
import sys, os, json, gzip, hashlib, itertools, re
WORK, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
sys.path.insert(0, WORK); sys.path.insert(0, OUT)
os.chdir(WORK)
from species import code_graph
from nautyutil import canon_hash
from linear_arcs import setup
import gf9lin
from additive import column_fixing_gens, orbit, act
from sympy.combinatorics import PermutationGroup
import check_mds_q9 as CK   # nur für die abgelegten Invarianten und Zertifikatsuche (dieselben Definitionen wie der Prüfer)

q = 9
def H(words, n): return canon_hash(*code_graph([tuple(w) for w in words], n, q))

# ---------- Körperisomorphismus gf9lin-Kodierung -> Standardkodierung
ADD, MUL = gf9lin.ADD, gf9lin.MUL
def find_iso():
    for p in itertools.permutations(range(2, 9)):
        s = (0, 1) + p
        if all(s[ADD[a][b]] == CK.gadd(s[a], s[b]) and s[MUL[a][b]] == CK.gmul(s[a], s[b]) for a in range(9) for b in range(9)):
            return s
ISO = find_iso()

# ---------- additive Beschriftung aus der 3-Sylowgruppe der spaltentreuen Automorphismen
def nullspace3(rows, dim):
    M = [list(r) for r in rows]; piv = []; r = 0
    for c in range(dim):
        p = next((i for i in range(r, len(M)) if M[i][c] % 3), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; iv = 1 if M[r][c] == 1 else 2; M[r] = [(iv * x) % 3 for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f * b) % 3 for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    B = []
    for fc in [c for c in range(dim) if c not in piv]:
        h = [0] * dim; h[fc] = 1
        for i, pc in enumerate(piv): h[pc] = (-M[i][fc]) % 3
        B.append(h)
    return B

def additive_relabel(words, n, k):
    words = [tuple(w) for w in words]; Cset = set(words)
    P = PermutationGroup(column_fixing_gens(words, n)).sylow_subgroup(3)
    assert P.order() == q ** k
    w0 = words[0]; basis, orb = [], {w0}
    for g in P.generators:
        o = orbit(basis + [g], w0, Cset)
        if len(o) > len(orb): basis.append(g); orb = o
    assert len(basis) == 2 * k and len(orb) == len(words)
    lab = {w0: (0,) * (2 * k)}; fr = [w0]
    while fr:
        nf = []
        for w in fr:
            for j, g in enumerate(basis):
                v = act(g, w)
                if v not in lab:
                    l = list(lab[w]); l[j] = (l[j] + 1) % 3; lab[v] = tuple(l); nf.append(v)
        fr = nf
    out = {w: [0] * n for w in words}
    for i in range(n):
        K = [lab[w] for w in words if w[i] == w0[i]]
        f1, f2 = nullspace3(K, 2 * k)[:2] if len(nullspace3(K, 2 * k)) == 2 else (None, None)
        assert f1 is not None
        for w in words:
            a = sum(x * y for x, y in zip(f1, lab[w])) % 3; b = sum(x * y for x, y in zip(f2, lab[w])) % 3
            out[w][i] = a + 3 * b
    return [tuple(v) for v in out.values()]

# ---------- Ball-Gamboa-Lavrauw (arXiv:2012.06183v1, §6): additiver (8, 9^3, 6)_9-Code, e primitiv, e^2 = e + 1
def bgl8():
    e = next(s for s in range(9) if CK.gmul(s, s) == CK.gadd(s, 1) and len({CK.gpow(s, j) for j in range(8)}) == 8)
    M, A, P = CK.gmul, CK.gadd, CK.gpow
    neg = lambda s: CK.gmul(2, s)
    def S(*xs):
        r = 0
        for x in xs: r = A(r, x)
        return r
    e2, e3 = P(e, 2), P(e, 3)
    W = []
    for x, y, z in itertools.product(range(9), repeat=3):
        y3, z3 = P(y, 3), P(z, 3)
        W.append((x, y, z, S(x, y, z),
                  S(x, M(e3, y), y3, M(e3, z), neg(M(e2, z3))),
                  S(x, M(e3, y), neg(y3), M(e3, z), M(e2, z3)),
                  S(x, M(e, y), neg(M(e2, y3)), M(e, z), z3),
                  S(x, M(e, y), M(e2, y3), M(e, z), neg(z3))))
    return W

# ---------- Daten laden
C = json.load(open("classes.json")); T = {e["name"]: e for e in json.load(open("table.json"))}
cells = {}
for e in C:
    e.update({k2: T[e["name"]][k2] for k2 in ("aut", "linear", "add", "short", "punct")})
    cells.setdefault((e["n"], e["k"]), []).append(e)

# lineare Vertreter je Zelle (Hash -> Wörter in Standardkodierung)
linrep = {}
for (n, k), L in sorted(cells.items()):
    if not any(e["linear"] for e in L): continue
    src = {H(W, n): W for W in (gf9lin.rs(5), gf9lin.glynn()[0])} if (n, k) == (10, 5) else gf9lin.linear_reps(n, k)
    for h, W in src.items():
        W2 = [tuple(ISO[s] for s in w) for w in W]
        assert H(W2, n) == h
        linrep[(n, k, h)] = W2
print("lineare Vertreter:", len(linrep), flush=True)

B8 = bgl8(); hB8 = H(B8, 8)
print("BGL (8,9^3,6): Hash", hB8[:10], flush=True)
bgl_punct = {}
for i in range(8):
    Wp = [w[:i] + w[i + 1:] for w in B8]; bgl_punct.setdefault(H(Wp, 7), (i, Wp))

rows = []; nonlin_nets = None
for (n, k), L in sorted(cells.items()):
    L.sort(key=lambda e: (-e["aut"], e["hash"]))
    for j, e in enumerate(L, 1):
        cid = f"n{n:02d}k{k}-{j:02d}"
        lit, rep_src = [], "Tabelle (classes.json)"
        if e["linear"]:
            W = linrep[(n, k, e["hash"])]; rep_src = "GF(9)-linear (gf9lin.py, umkodiert)"
        elif e["add"][0]:
            if e["hash"] == hB8:
                W = B8; rep_src = "Ball-Gamboa-Lavrauw, arXiv:2012.06183v1 §6 (GF(9)-Formel)"
            elif e["hash"] in bgl_punct:
                i, W = bgl_punct[e["hash"]]; rep_src = f"BGL-(8,9^3,6)-Code, Spalte {i} punktiert"
            else:
                W = additive_relabel(e["words"], n, k); rep_src = "GF(3)-linear (Beschriftung aus 3-Sylowgruppe)"
        else:
            W = [tuple(w) for w in e["words"]]
        assert H(W, n) == e["hash"], cid
        W = sorted(set(map(tuple, W))); assert len(W) == q ** k
        e["cid"], e["W"], e["rep_src"] = cid, W, rep_src
        rows.append(e)
    print(f"Zelle ({n},{k}): {len(L)} Klassen", flush=True)

# Namen -> IDs für Verkürzungen/Punktierungen
name2id = {e["name"]: e["cid"] for e in rows}
os.makedirs(f"{OUT}/codes", exist_ok=True)
meta = []
for e in rows:
    n, k, W = e["n"], e["k"], e["W"]
    body = "".join(" ".join(map(str, w)) + "\n" for w in W).encode()
    fn = f"codes/{e['cid']}.txt.gz"
    with open(f"{OUT}/{fn}", "wb") as f:
        with gzip.GzipFile(filename="", mode="wb", fileobj=f, mtime=0, compresslevel=9) as g: g.write(body)
    status = "linear" if e["linear"] else ("additiv" if e["add"][0] else "nicht additiv")
    meta.append({
        "id": e["cid"], "n": n, "k": k, "d": n - k + 1, "N": q ** k, "file": fn,
        "sha256_words": hashlib.sha256(body).hexdigest(),
        "traces_hash": e["hash"], "table_name": e["name"], "aut_traces": e["aut"],
        "status": status, "linear": e["linear"], "additive": e["add"][0], "additive_reason_table": e["add"][1],
        "origin": e["src"], "representative": e["rep_src"],
        "shortenings": {name2id.get(a, a): b for a, b in sorted(e["short"].items())},
        "punctures": {name2id.get(a, a): b for a, b in sorted(e["punct"].items())},
    })
json.dump(meta, open(f"{OUT}/build/meta_raw.json", "w"), indent=1)
print("geschrieben:", len(meta), "Klassen")
