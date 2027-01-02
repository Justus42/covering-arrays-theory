"""Messung 2: K7.1-Segmente für den schlanken Checker `KZ.ecZ` (KSlim.lean).
Suchbaum, Records und Reihenfolge wie `lean_mds_q9_stufe5a/kmeas/mk_segp.py` (gleiche Suche, gleiche
Kinderreihenfolge); nur die Kodierung ist anders (ein Nat je Zustand, Muster- und Wortcodes, Tabellen in einer Zahl).
Aufruf: mk_segz.py KLASSE PRÄFIX SEGLÄNGE SEGMENTE JE_MODUL [SKIP] [colT|colS]   (t = 2, k = 3)
Schreibt Meas/<P>D.lean und Meas/<P>S<m>.lean (Import `KSlim`); druckt eine Prüfsumme der Records."""
import sys, itertools, time, hashlib
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'lean_export'))
import export as E
cid, prefix = sys.argv[1], sys.argv[2]
seglen = int(sys.argv[3]); nseg = int(sys.argv[4]); per_mod = int(sys.argv[5])
skip = int(sys.argv[6]) if len(sys.argv) > 6 else 0
COL = sys.argv[7] if len(sys.argv) > 7 else 'colT'   # colT (Baum) oder colS (Verschiebung)
t = 2
cl = E.classes()
X, _ = E.words(cid, cl); X = sorted(X, key=E.enc)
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
# --- Suche wie mk_segp.py ---
need = skip + seglen * nseg
avail = np.ones(N, bool); cnt = np.bincount(PID.ravel(), minlength=NP).astype(np.int64); hit = np.zeros(NP, bool)
recs = []; stack = [("node",)]; nsol = 0; children = 0
t0 = time.time()
while stack and len(recs) < need:
    act = stack.pop()
    if act[0] == "node":
        m = np.where(adm & ~hit, cnt, 1 << 40); i = int(np.argmin(m))
        if m[i] == 1 << 40:
            nsol += 1; recs.append(None); continue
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
assert None not in recs[:need]
h = hashlib.sha256(repr(recs[skip:need]).encode()).hexdigest()[:16]
print(f"{cid}: N={N}, {len(recs)} records, {children} children, records sha256[:16]={h}, {time.time()-t0:.0f} s", flush=True)
# --- Kodierung ---
W = 4 * N
slab = [[sum(1 << (4 * i) for i in range(N) if C[i, j] == v) for v in range(9)] for j in range(n)]
BIG = sum(slab[j][v] << (W * (9 * j + v)) for j in range(n) for v in range(9))
ONES = sum(1 << (4 * i) for i in range(N)); E8 = ONES << 3; OFF = (8 - k) * ONES
def pcode(P): return sum((9 * j + v) << (6 * a) for a, (j, v) in enumerate(P))
def wcode(u): return sum((9 * j + int(C[u, j])) << (6 * j) for j in range(n))
# ADM: Bit c gesetzt genau für Codes zulässiger Muster (3 Spalten j1<j2<j3, von X nicht getroffen)
Xs = set(tuple(x) for x in X); ADM = 0
for T in Ts:
    for vs in itertools.product(range(9), repeat=k):
        if not any(all(x[j] == v for j, v in zip(T, vs)) for x in X):
            ADM |= 1 << pcode(list(zip(T, vs)))
def vb(u): return 1 << (4 * u)
def conf(u): return sum(1 << (4 * i) for i in range(N) if (C[i] == C[u]).sum() >= k)
confc = {}
def cf(u):
    if u not in confc: confc[u] = conf(u)
    return confc[u]
st = [ONES]; stacks = {}
for idx, (P, us) in enumerate(recs[:need]):
    if idx >= skip and (idx - skip) % seglen == 0: stacks[(idx - skip) // seglen] = list(st)
    z = st.pop(0); hm = ONES
    for j, v in P: hm &= slab[j][v]
    assert (ADM >> pcode(P)) & 1 and z & (hm << 1) == 0 and z & hm == sum(vb(u) for u in us)
    st = [(z | (vb(u) << 1)) ^ (z & cf(u)) for u in us] + st
    if idx == need - 1: stacks[nseg] = list(st)
lit = lambda x: f"0x{x:x}"
def tree(lo, hi):
    """balancierter Entscheidungsbaum a -> s_a über [lo, hi)"""
    if hi - lo == 1: return f"s{lo}"
    mid = (lo + hi) // 2
    return f"(bif a < {mid} then {tree(lo, mid)} else {tree(mid, hi)})"
def jn(xs):
    """balancierte ODER-Verknüpfung (lange Literale liest der Elaborator quadratisch, vgl. Stufe 5b-1 `jn`)"""
    return xs[0] if len(xs) == 1 else "(" + jn(xs[:len(xs) // 2]) + " ||| " + jn(xs[len(xs) // 2:]) + ")"
D = ["import KSlim", "namespace KZ", f"namespace {prefix}", "noncomputable section",
     *[f"def s{a} : Nat := {lit(slab[a // 9][a % 9])}" for a in range(9 * n)], "def BIG : Nat := " + jn([f"(s{a} <<< {W * a})" for a in range(9 * n)]), f"def W : Nat := {W}", "def colS (a : Nat) : Nat := colShift BIG W a", "def colT (a : Nat) : Nat := " + tree(0, 9 * n), f"def E8 : Nat := {lit(E8)}", f"def OFF : Nat := {lit(OFF)}",
     f"def ADM : Nat := {lit(ADM)}", "end", f"end {prefix}", "end KZ"]
Path("Meas").mkdir(exist_ok=True)
open(f"Meas/{prefix}D.lean", "w").write("\n".join(D) + "\n")
for mi in range(0, nseg, per_mod):
    out = [f"import Meas.{prefix}D", "set_option maxRecDepth 100000", "set_option maxHeartbeats 0",
           "set_option Elab.async false", "set_option profiler true", "set_option profiler.threshold 1", "namespace KZ", f"namespace {prefix}", "noncomputable section"]
    for j in range(mi, min(nseg, mi + per_mod)):
        cs = recs[skip + j * seglen: skip + (j + 1) * seglen]
        out.append(f"def cs{j} : List (Nat × List Nat) := [" + ", ".join(f"({pcode(P)}, {[wcode(u) for u in us]})" for P, us in cs) + "]")
        out.append(f"def st{j} : List Nat := [" + ", ".join(lit(z) for z in stacks[j]) + "]")
        out.append(f"def fin{j} : List Nat := [" + ", ".join(lit(z) for z in stacks[j + 1]) + "]")
        out.append(f"theorem g{j} : ecZ {COL} E8 OFF ADM fin{j} cs{j} st{j} = true := by decide +kernel")
    out += ["end", f"end {prefix}", "end KZ"]
    open(f"Meas/{prefix}S{mi // per_mod}.lean", "w").write("\n".join(out) + "\n")
print("written")
