"""Table module Meas/<R>.lean for the count step: the 4-bit tables `rows` (tab16 of the class, as in
MdsQ9/Chain/Cand16.lean), TOP = top16 R and S0 = root16 (7 - s) R, as hex literals (unchecked here;
in mds-q9 they are checked against the word list). Usage: mk_tables.py <class id> <s> <R module name>"""
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2] / 'lean_export'))
import export as E
cid, s, Rmod = sys.argv[1], int(sys.argv[2]), sys.argv[3]
cl = E.classes(); X, _ = E.words(cid, cl); R = sorted(E.enc(x) for x in X); n = len(X[0]); N = len(R)
dg = lambda a, j: a // 9 ** j % 9
rows = []
for j in range(n):
    row = []
    for v in range(9):
        h = bytearray(b'0' * N)
        for i, a in enumerate(R):
            if dg(a, j) == v: h[N - 1 - i] = ord('1')
        row.append(int(h, 16))
    rows.append(row)
top = int('8' * N, 16); root = int(format(7 - s, 'x') * N, 16)
out = ["import KDefs", "set_option maxRecDepth 100000", "namespace M", "",
       "def rows : List (List ℕ) := [" + ",\n".join("[" + ", ".join("0x" + format(x, 'x') for x in r) + "]" for r in rows) + "]",
       f"def TOP : ℕ := 0x{top:x}", f"def S0 : ℕ := 0x{root:x}", "end M"]
open(f"Meas/{Rmod}.lean", "w").write("\n".join(out) + "\n")
print(f"Meas/{Rmod}.lean: {N} words, n = {n}, s = {s}")
