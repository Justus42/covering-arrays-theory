"""Positiv- und Negativkontrollen für beide Prüfwege:
 - Cayleytafeln aller Gruppen der Ordnung 8 und 9 (als 3-Spalten-Codes): Pfad B muss den Typ erkennen,
   Pfad A (Hash-Vergleich) ebenso; Isotope (zufällige Zeilen-/Spalten-/Symbolpermutation) ebenso.
 - Ein Lateinisches Quadrat, das keine Gruppe ist (Zyklus-Störung einer Z9-Tafel per Interkalat-Tausch).
 - Translations-4-Netze der Ordnung 9 mit phi = Jordanblock (nicht desarguessch) und phi = Multiplikation mit i
   (desarguessch): Pfad B (Endomorphismus-Test) gegen Pfad A (Hash gegen AG(2,9))."""
import random, subprocess
from species import code_graph
from nautyutil import canon_hash
import pfad_a

random.seed(1)
def pb(words, q):
    k = len(words[0])
    inp = f"{q} {k} 2 {len(words)}\n" + "\n".join(" ".join(map(str, w)) for w in words) + "\n"
    return subprocess.run(["./pfad_b"], input=inp, capture_output=True, text=True, check=True).stdout.strip()

def isotop(words, q):
    ps = [random.sample(range(q), q) for _ in range(len(words[0]))]
    w = [tuple(ps[i][x] for i, x in enumerate(t)) for t in words]
    random.shuffle(w); return w

for q in (8, 9):
    G = pfad_a.groups(q)
    ghash = {canon_hash(*code_graph([(a, b, T[a][b]) for a in range(q) for b in range(q)], 3, q)): nm for nm, T in G.items()}
    for nm, T in G.items():
        w = isotop([(a, b, T[a][b]) for a in range(q) for b in range(q)], q)
        b = pb(w, q).split()
        tb = b[b.index("quadrate") + 2]
        ta = ghash.get(canon_hash(*code_graph(w, 3, q)), "keine")
        print(f"  q={q} {nm}: Pfad B {tb}, Pfad A {ta}  {'ok' if tb == nm == ta else 'FEHLER'}")
        assert tb == nm == ta
# Negativkontrolle Nicht-Gruppe
# Z3^2-Tafel, in der ein 3x3-Teilquadrat (Zeilen/Spalten 0..2, Symbole 0..2) durch (a + 2b) mod 3 ersetzt wird
L = [[(a + b) % 3 + 3 * (((a // 3) + (b // 3)) % 3) for b in range(9)] for a in range(9)]
for a in range(3):
    for b in range(3): L[a][b] = (a + 2 * b) % 3
w = [(a, b, L[a][b]) for a in range(9) for b in range(9)]
assert all(len({L[a][b] for b in range(9)}) == 9 for a in range(9)) and all(len({L[a][b] for a in range(9)}) == 9 for b in range(9))
G = pfad_a.groups(9)
ghash = {canon_hash(*code_graph([(a, b, T[a][b]) for a in range(9) for b in range(9)], 3, 9)): nm for nm, T in G.items()}
b = pb(isotop(w, 9), 9)
ta = ghash.get(canon_hash(*code_graph(w, 3, 9)), "keine")
print(f"  Nicht-Gruppe: Pfad B '{b.split()[4]}', Pfad A '{ta}'"); assert b.split()[4] == "keine" == ta
# Translations-4-Netze q = 9
aghash, _ = pfad_a.ag_4subnet_hashes(9)
vec = lambda a: (a % 3, a // 3); num = lambda v: v[0] + 3 * v[1]
for nm, M in (("Jordanblock [[2,1],[0,2]]", ((2, 1), (0, 2))), ("Mult. mit i: [[0,2],[1,0]]", ((0, 2), (1, 0))), ("diag(1,1) = 1·I", ((1, 0), (0, 1)))):
    ph = lambda a: num(((M[0][0] * vec(a)[0] + M[0][1] * vec(a)[1]) % 3, (M[1][0] * vec(a)[0] + M[1][1] * vec(a)[1]) % 3))
    add = lambda a, b: num(((vec(a)[0] + vec(b)[0]) % 3, (vec(a)[1] + vec(b)[1]) % 3))
    neg = lambda a: num(((-vec(a)[0]) % 3, (-vec(a)[1]) % 3))
    words = [(x, y, add(y, x), add(y, neg(ph(x)))) for x in range(9) for y in range(9)]
    b = pb(isotop(words, 9), 9).split()
    dB = int(b[b.index("desarg") + 1]); tB = int(b[b.index("transl") + 1])
    dA = canon_hash(*code_graph(words, 4, 9)) in aghash
    print(f"  4-Netz phi = {nm}: Pfad B desarg {dB}, transl {tB}; Pfad A desarg {int(dA)}")
    assert dB == int(dA) and tB == 1
print("Kontrollen bestanden")
