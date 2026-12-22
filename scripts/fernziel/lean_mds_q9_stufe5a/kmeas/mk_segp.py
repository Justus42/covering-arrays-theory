"""K7.1 measurement: species X (6, 81, 5), candidates (agreement <= 2), exact cover of the 3-patterns
missed by X, search tree as checked by ecTo (first admissible unhit pattern with fewest available
hitters, all hitters as children). Writes Meas/<P>D.lean (data) and Meas/<P>S<j>.lean (segments)."""
import sys, itertools, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2] / 'lean_export'))
import export as E
cid, prefix = sys.argv[1], sys.argv[2]
seglen = int(sys.argv[3]); nseg = int(sys.argv[4]); per_mod = int(sys.argv[5])
skip = int(sys.argv[6]) if len(sys.argv) > 6 else 0
cl = E.classes()
X, _ = E.words(cid, cl); X = sorted(X, key=E.enc)
t = int(sys.argv[7]) if len(sys.argv) > 7 else 2
n, k = len(X[0]), t + 1
Pc, _ = E.cand_levels_np(X, t)
L = sorted((E.enc(tuple(int(v) for v in w)) for w in Pc), key=lambda e: E.skey(e, n))
N = len(L)
C = np.array([E.dec(e, n) for e in L], dtype=np.int64)
PX, NP = E.pat_ids(np.array(X, dtype=np.int64), k)
adm = np.ones(NP, bool); adm[PX.ravel()] = False
Ts = list(itertools.combinations(range(n), k))
PID, _ = E.pat_ids(C, k)
order = np.argsort(PID.ravel(), kind="stable"); owners = order // PID.shape[1]
starts = np.searchsorted(PID.ravel()[order], np.arange(NP + 1))
def pat(i):
    T, r = Ts[i // 9 ** k], i % 9 ** k
    return [(j, r // 9 ** (k - 1 - a) % 9) for a, j in enumerate(T)]
# bit masks
M = [[sum(8 << (4 * i) for i in range(N) if C[i, j] == v) for v in range(9)] for j in range(n)]
T4 = [[sum(1 << (4 * i) for i in range(N) if C[i, j] == v) for v in range(9)] for j in range(n)]
OFF = sum((8 - k) << (4 * i) for i in range(N)); EIGHTS = sum(8 << (4 * i) for i in range(N))
MR = [[sum(1 << i for i, x in enumerate(X) if x[j] == v) for v in range(9)] for j in range(n)]
full = EIGHTS
def H(P):
    m = full
    for j, v in P: m &= M[j][v]
    return m
confc = {}
def conf(u):
    if u not in confc:
        s = OFF
        for j in range(n): s += T4[j][int(C[u, j])]
        confc[u] = s & EIGHTS
    return confc[u]
# depth-first search (iterative), recording records and the ecTo stack
need = skip + seglen * nseg
avail = np.ones(N, bool); cnt = np.bincount(PID.ravel(), minlength=NP).astype(np.int64); hit = np.zeros(NP, bool)
recs = []; stack = [("node",)]; nsol = 0; children = 0
t0 = time.time()
while stack and len(recs) < need:
    act = stack.pop()
    if act[0] == "node":
        m = np.where(adm & ~hit, cnt, 1 << 40); i = int(np.argmin(m))
        if m[i] == 1 << 40:
            nsol += 1; recs.append(None); continue   # leaf (solution) marker
        us = [int(u) for u in owners[starts[i]:starts[i + 1]] if avail[u]]
        recs.append((pat(i), sorted(us))); children += len(us)
        stack.extend(("child", u) for u in reversed(sorted(us)))
    elif act[0] == "child":
        u = act[1]; av = np.nonzero(avail)[0]; cf = av[(C[av] == C[u]).sum(1) >= k]
        avail[cf] = False; np.subtract.at(cnt, PID[cf].ravel(), 1)
        new = PID[u][~hit[PID[u]]]; hit[new] = True
        stack.append(("undo", cf, new)); stack.append(("node",))
    else:
        _, cf, new = act; hit[new] = False; np.add.at(cnt, PID[cf].ravel(), 1); avail[cf] = True
print(f"{cid}: N={N} candidates, {len(recs)} records, {children} children, solutions {nsol}, {time.time()-t0:.0f} s", flush=True)
assert None not in recs[:need], "solution leaf inside the measured records"
# simulate ecTo, collecting stacks at segment boundaries
def okP(P):
    m = (1 << len(X)) - 1
    for j, v in P: m &= MR[j][v]
    return m == 0
st = [(0, full)]; stacks = {}
for idx, (P, us) in enumerate(recs):
    if idx >= skip and (idx - skip) % seglen == 0: stacks[(idx - skip) // seglen] = list(st)
    S, A = st.pop(0); h = H(P)
    assert okP(P) and S & h == 0 and A & h == sum(1 << (4 * u + 3) for u in us)
    st = [(S | (1 << (4 * u + 3)), A ^ (A & conf(u))) for u in us] + st
    if idx == need - 1: stacks[nseg] = list(st)
print("stack sizes", [len(stacks[j]) for j in range(nseg + 1)], "children in segments",
      [sum(len(us) for _, us in recs[skip + j * seglen: skip + (j + 1) * seglen]) for j in range(nseg)])
lit = lambda x: f"0x{x:x}"
PW = sum(int(e) << (32 * i) for i, e in enumerate(L))
D = ["import KDefs", "set_option maxRecDepth 100000", "namespace M", f"namespace {prefix}",
     f"def PW : ℕ := {lit(PW)}",
     "def M : List (List ℕ) := [" + ", ".join("[" + ", ".join(lit(x) for x in r) + "]" for r in M) + "]",
     "def MR : List (List ℕ) := [" + ", ".join("[" + ", ".join(lit(x) for x in r) + "]" for r in MR) + "]",
     "def Ts : List (List ℕ) := " + str([list(T) for T in Ts]),
     "def T4 : List (List ℕ) := [" + ", ".join("[" + ", ".join(lit(x) for x in r) + "]" for r in T4) + "]",
     f"def OFF : ℕ := {lit(OFF)}", f"def EIGHTS : ℕ := {lit(EIGHTS)}",
     "def H : List (ℕ × ℕ) → ℕ := patMask M EIGHTS",
     "def cf (u : ℕ) : ℕ := let w := slotW PW 32 (u / 4); (OFF + " + " + ".join(f"colMask T4 {j} (dgt9 w {j})" for j in range(n)) + ") &&& EIGHTS",
     f"def ok : List (ℕ × ℕ) → Bool := fun P => patOk {n} {k} P && noHitM MR (2 ^ {len(X)} - 1) P",
     f"end {prefix}", "end M"]
open(f"Meas/{prefix}D.lean", "w").write("\n".join(D) + "\n")
def stlit(s): return "[" + ", ".join(f"({lit(a)}, {lit(b)})" for a, b in s) + "]"
for mi in range(0, nseg, per_mod):
    out = [f"import Meas.{prefix}D", "set_option maxRecDepth 100000", "set_option maxHeartbeats 0",
           "set_option Elab.async false", "set_option profiler true", "set_option profiler.threshold 100000", "namespace M", f"namespace {prefix}"]
    for j in range(mi, min(nseg, mi + per_mod)):
        cs = recs[skip + j * seglen: skip + (j + 1) * seglen]
        out.append(f"def cs{j} : List ECRec := [" + ",\n  ".join(f"({[tuple(p) for p in P]}, {[4 * u + 3 for u in us]})" for P, us in cs) + "]")
        out.append(f"def st{j} : List (ℕ × ℕ) := {stlit(stacks[j])}")
        out.append(f"def fin{j} : List (ℕ × ℕ) := {stlit(stacks[j + 1])}")
        out.append(f"theorem g{j} : ecTo H cf ok fin{j} cs{j} st{j} = true := by decide +kernel")
    out += [f"end {prefix}", "end M"]
    open(f"Meas/{prefix}S{mi // per_mod}.lean", "w").write("\n".join(out) + "\n")
print("written")
