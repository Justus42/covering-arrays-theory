"""Additivität über GF(3): Ist ein (n, 9^k)-Code C äquivalent zu einem GF(3)-linearen Code in (GF(3)^2)^n?

Kriterium (bewiesen in MDS_Q9_TABELLE_CA_OPUS.md §2.3): genau dann, wenn die Gruppe A0 der spaltentreuen
Automorphismen (Symbolpermutationen je Spalte, die C festlassen) eine elementar abelsche 3-Untergruppe T der Ordnung
9^k enthält, die auf C transitiv (also regulär) wirkt. Notwendig: 3^(2k) teilt |A0| (also auch |Aut(C)|).
Jede solche T liegt in einer 3-Sylowgruppe P von A0, und alle P sind konjugiert; es genügt also, Untergruppen einer
festen P zu prüfen. A0 wird mit nauty (Spaltenknoten einzeln gefärbt) bestimmt und als Permutationsgruppe auf den
9n Symbolen behandelt (treu, weil jedes Symbol in jeder Spalte vorkommt); Gruppenrechnung mit sympy.
Ergebnis je Code: (True/False, Begründung)."""
import itertools
from sympy.combinatorics import Permutation, PermutationGroup
from nautyutil import run
from species import code_graph
import re

q = 9

def column_fixing_gens(words, n):
    N = len(words)
    nv, adj, cells = code_graph(words, n, q)
    cells = cells[:2] + [[v] for v in cells[2]]          # Spaltenknoten einzeln färben -> Spalten fest
    out = run(nv, adj, cells, "x")
    gens, buf = [], None
    for line in out.splitlines():
        if "grpsize" in line: break
        if line.startswith("("):
            if buf: gens.append(buf)
            buf = line
        elif line.startswith(" ") and buf is not None: buf += " " + line
        else:
            if buf: gens.append(buf)
            buf = None
    if buf: gens.append(buf)
    perms = []
    for g in gens:
        p = list(range(nv))
        for cyc in re.findall(r"\(([^)]*)\)", g):
            c = list(map(int, cyc.split()))
            for i in range(len(c)): p[c[i]] = c[(i + 1) % len(c)]
        sp = [p[N + v] - N for v in range(n * q)]
        assert all(0 <= x < n * q and x // q == v // q for v, x in enumerate(sp)), "Spalte nicht fest"
        if sp != list(range(n * q)): perms.append(Permutation(sp))
    return perms

def act(perm, w):
    a = perm.array_form
    return tuple(a[i * q + s] - i * q for i, s in enumerate(w))

def orbit(gens, w0, Cset):
    seen = {w0}; st = [w0]
    while st:
        w = st.pop()
        for g in gens:
            v = act(g, w)
            assert v in Cset
            if v not in seen: seen.add(v); st.append(v)
    return seen

def v3(m):
    c = 0
    while m % 3 == 0: m //= 3; c += 1
    return c

def is_elem_ab(gens):
    return all(g ** 3 == Permutation(list(range(g.size))) for g in gens) and \
        all(g * h == h * g for g, h in itertools.combinations(gens, 2))

def certificate(gens, words, n, k):
    """Zertifikat ohne Gruppentheorie: aus einer Basis b_1..b_2k von T erhält jedes Codewort c = prod b_j^(v_j) c_0
    einen Vektor v in GF(3)^(2k). Geprüft wird: v ist eine Bijektion C -> GF(3)^(2k), und je Spalte i ist
    K_i = {v : c_i = (c_0)_i} eine Untergruppe der Ordnung 9^(k-1) mit {v : c_i = x} = v_x + K_i für jedes Symbol x.
    Dann ist C (Symbole der Spalte i = GF(3)^(2k)/K_i) das Bild einer GF(3)-linearen Abbildung, also additiv."""
    Cset = set(words); w0 = words[0]
    basis, orb = [], {w0}
    for g in gens:
        o = orbit(basis + [g], w0, Cset)
        if len(o) > len(orb): basis.append(g); orb = o
    if len(basis) != 2 * k or len(orb) != len(words): return False
    lab = {w0: (0,) * (2 * k)}; frontier = [w0]
    while frontier:
        nf = []
        for w in frontier:
            for j, g in enumerate(basis):
                v = act(g, w)
                if v not in lab:
                    l = list(lab[w]); l[j] = (l[j] + 1) % 3; lab[v] = tuple(l); nf.append(v)
        frontier = nf
    if len(set(lab.values())) != len(words): return False
    add3 = lambda a, b: tuple((x + y) % 3 for x, y in zip(a, b))
    sub3 = lambda a, b: tuple((x - y) % 3 for x, y in zip(a, b))
    for i in range(n):
        K = {lab[w] for w in words if w[i] == w0[i]}
        if len(K) != 9 ** (k - 1) or any(add3(a, b) not in K for a in K for b in K): return False
        for x in range(q):
            F = [lab[w] for w in words if w[i] == x]
            if {sub3(f, F[0]) for f in F} != K: return False
    # Konsistenz der BFS-Etiketten mit der Gruppenwirkung: b_j verschiebt das Etikett um e_j
    for w in words:
        for j, g in enumerate(basis):
            l = list(lab[w]); l[j] = (l[j] + 1) % 3
            if lab[act(g, w)] != tuple(l): return False
    return True

def additive(words, n, k):
    words = [tuple(w) for w in words]; Cset = set(words)
    gens = column_fixing_gens(words, n)
    if not gens: return False, "A0 trivial", 1, 1
    G = PermutationGroup(gens); oA = G.order()
    if v3(oA) < 2 * k: return False, f"3-Anteil von |A0| = 3^{v3(oA)} < 3^{2*k}", oA, 3 ** v3(oA)
    P = G.sylow_subgroup(3); oP = P.order()
    Pg = P.generators
    if len(orbit(Pg, words[0], Cset)) < len(words): return False, f"3-Sylow (|P|=3^{v3(oP)}) nicht transitiv", oA, oP
    if oP == q ** k:
        ok = is_elem_ab(Pg)
        cert = certificate(list(Pg), words, n, k) if ok else None
        assert cert in (None, True), "Gruppentest und Zertifikat widersprechen sich"
        return ok, f"|P| = 9^{k}, P {'elementar abelsch, Zertifikat geprüft' if ok else 'nicht elementar abelsch'}", oA, oP
    # |P| > 9^k: elementar abelsche, transitive Untergruppen der Ordnung 9^k suchen (Erzeugung durch Elemente der
    # Ordnung 3 aus dem Zentralisator; Tiefensuche über Erzeugermengen, Abbruch bei Erfolg)
    els = [g for g in P.generate() if g.order() == 3]
    w0 = words[0]
    def rec(T, cand):
        TG = PermutationGroup(T) if T else None
        o = TG.order() if T else 1
        if o == q ** k:
            return len(orbit(T, w0, Cset)) == len(words)
        for i, g in enumerate(cand):
            if TG is not None and TG.contains(g): continue
            cand2 = [h for h in cand[i + 1:] if g * h == h * g]
            if rec(T + [g], cand2): return True
        return False
    ok = rec([], els)
    return ok, f"|P| = 3^{v3(oP)} > 9^{k}, Suche: {'gefunden' if ok else 'keine'}", oA, oP
