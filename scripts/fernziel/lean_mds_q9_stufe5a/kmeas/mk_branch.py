"""Branch modules importing Meas.<R>: branch3 theorems (3 digits) or branch4 (4 digits) for class cid."""
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2] / 'lean_export'))
import export as E
cid, s, Rmod, name = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
branches = [tuple(map(int, b.split(','))) for b in sys.argv[5].split(';')]
cl = E.classes(); X, _ = E.words(cid, cl); R = sorted(E.enc(x) for x in X); n = 9; N = len(R)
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
nodes = [0]; leaves = []
def rec(j, p, e, S):
    nodes[0] += 1
    if j == n: leaves.append(e); return
    for v in range(9):
        S2 = S + rows[j][v]
        if S2 & top == 0: rec(j + 1, 9 * p, e + p * v, S2)
out = [f"import Meas.{Rmod}", "set_option maxRecDepth 100000", "set_option maxHeartbeats 0", "set_option Elab.async false", "set_option profiler true", "set_option profiler.threshold 100000", "namespace M", ""]
info = []
for k, b in enumerate(branches):
    leaves.clear(); nodes[0] = 0
    S = root; e = 0; p = 1
    for j, v in enumerate(b): S += rows[j][v]; e += p * v; p *= 9
    if S & top == 0: rec(len(b), p, e, S)
    out.append(f"def L{k} : List ℕ := [{', '.join(map(str, leaves))}]")
    if len(b) == 3:
        out.append(f"theorem b{k} : branch3 TOP rows S0 {b[0]} {b[1]} {b[2]} L{k} = true := by decide +kernel")
    else:
        v, w, x, y = b
        out.append(f"theorem b{k} : ((S0 + (rows.headD []).getD {v} 0 + (rows.tail.headD []).getD {w} 0 + (rows.tail.tail.headD []).getD {x} 0 + (rows.tail.tail.tail.headD []).getD {y} 0) &&& TOP != 0 || doneS (dfsS TOP rows.tail.tail.tail.tail 6561 {e} (S0 + (rows.headD []).getD {v} 0 + (rows.tail.headD []).getD {w} 0 + (rows.tail.tail.headD []).getD {x} 0 + (rows.tail.tail.tail.headD []).getD {y} 0) L{k})) = true := by decide +kernel")
    info.append((b, nodes[0], len(leaves)))
out.append("end M")
open(name, 'w').write("\n".join(out) + "\n")
print(name, info, "total nodes", sum(i[1] for i in info))
