"""Streifentest als ecTo-Zertifikat (Messung, Lean ohne Mathlib, Checker aus ../../lean_mds_q9_stufe5a/kmeas/KDefs.lean).

Aufruf: python3 mk_strip_seg.py <id> <Praefix> <Segmentlaenge> <Segmente> <je Modul> [<uebersprungen>] [<i> <a>]
Streifen S(i,a) der Klasse <id> (Standard i = 0, a = 0), normiert (Basiswoerter (c,c,c,c,c)).
Kandidaten: 5-Tupel mit verschiedenen Eintraegen und <= 2 Uebereinstimmungen mit jedem Aussenwort von X.
Muster: Paare (j<k, u, v) auf den 5 Spalten, zulaessig = von keinem Basiswort getroffen (u != v).
Suchbaum nach der Regel von export.ec_np_rec / mk_segp.py: erstes zulaessiges, nicht getroffenes Muster mit den
wenigsten verfuegbaren Treffern, alle Treffer als Kinder. Gepackte Konfliktzaehler: Ecke u <-> Bit 4u+3,
Feld = Uebereinstimmungen + (8 - 2), Bit 3 genau bei >= 2 Uebereinstimmungen (gemeinsames Paar).
Schreibt Meas/<P>D.lean (Daten) und Meas/<P>S<j>.lean (Segmente, je Satz ecTo ... = true := by decide +kernel).
"""
import sys, itertools, gzip, pathlib, time
import numpy as np

repo = pathlib.Path(__file__).resolve().parents[4]
cid, prefix = sys.argv[1], sys.argv[2]
seglen, nseg, per_mod = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
skip = int(sys.argv[6]) if len(sys.argv) > 6 else 0
I = int(sys.argv[7]) if len(sys.argv) > 7 else 0
A = int(sys.argv[8]) if len(sys.argv) > 8 else 0
X = [tuple(map(int, l.split())) for l in gzip.open(repo / f'data/mds_q9/codes/{cid}.txt.gz', 'rt').read().splitlines()]
J = [c for c in range(6) if c != I]
f = [dict() for _ in J]
base = [x for x in X if x[I] == A]
for b, x in enumerate(base):
    for k, c in enumerate(J): f[k][x[c]] = b
outer = np.array([[f[k][x[c]] for k, c in enumerate(J)] for x in X if x[I] != A], dtype=np.int64)
n, kk = 5, 2
cands = []
for w in itertools.permutations(range(9), 5):
    if (np.array(w) == outer).sum(1).max() <= 2: cands.append(w)
enc = lambda w: sum(v * 9 ** j for j, v in enumerate(w))
C = np.array(cands, dtype=np.int64); N = len(C)
Ts = list(itertools.combinations(range(n), kk))
NP = len(Ts) * 81
PID = np.stack([ti * 81 + C[:, T[0]] * 9 + C[:, T[1]] for ti, T in enumerate(Ts)], axis=1)
adm = np.ones(NP, bool)
for ti in range(len(Ts)):
    for u in range(9): adm[ti * 81 + u * 9 + u] = False
order = np.argsort(PID.ravel(), kind="stable"); owners = order // PID.shape[1]
starts = np.searchsorted(PID.ravel()[order], np.arange(NP + 1))
def pat(i):
    T, r = Ts[i // 81], i % 81
    return [(T[0], r // 9), (T[1], r % 9)]
M = [[sum(8 << (4 * i) for i in range(N) if C[i, j] == v) for v in range(9)] for j in range(n)]
T4 = [[sum(1 << (4 * i) for i in range(N) if C[i, j] == v) for v in range(9)] for j in range(n)]
OFF = sum((8 - kk) << (4 * i) for i in range(N)); EIGHTS = sum(8 << (4 * i) for i in range(N))
MR = [[1 << v for v in range(9)] for j in range(n)]          # Basiswort b hat in jeder Spalte das Symbol b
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
need = skip + seglen * nseg
avail = np.ones(N, bool); cnt = np.bincount(PID.ravel(), minlength=NP).astype(np.int64); hit = np.zeros(NP, bool)
recs = []; stack = [("node",)]; nsol = 0; children = 0; t0 = time.time()
while stack and len(recs) < need:
    act = stack.pop()
    if act[0] == "node":
        m = np.where(adm & ~hit, cnt, 1 << 40); i = int(np.argmin(m))
        if m[i] == 1 << 40: nsol += 1; recs.append(None); continue
        us = [int(u) for u in owners[starts[i]:starts[i + 1]] if avail[u]]
        recs.append((pat(i), sorted(us))); children += len(us)
        stack.extend(("child", u) for u in reversed(sorted(us)))
    elif act[0] == "child":
        u = act[1]; av = np.nonzero(avail)[0]; cf = av[(C[av] == C[u]).sum(1) >= kk]
        avail[cf] = False; np.subtract.at(cnt, PID[cf].ravel(), 1)
        new = PID[u][~hit[PID[u]]]; hit[new] = True
        stack.append(("undo", cf, new)); stack.append(("node",))
    else:
        _, cf, new = act; hit[new] = False; np.add.at(cnt, PID[cf].ravel(), 1); avail[cf] = True
print(f"{cid} S({I},{A}): N={N} Kandidaten, {len(recs)} Records, {children} Kinder, Loesungen {nsol}, "
      f"Baum vollstaendig: {not stack}, {time.time() - t0:.0f} s", flush=True)
assert None not in recs[:need]
def okP(P):
    m = (1 << 9) - 1
    for j, v in P: m &= MR[j][v]
    return m == 0
st = [(0, full)]; stacks = {}
if len(recs) < need:  # Baum vollstaendig und kuerzer: letztes Segment kuerzer, Endstapel leer
    need = len(recs); nseg = -(-(need - skip) // seglen)
for idx, (P, us) in enumerate(recs[:need]):
    if idx >= skip and (idx - skip) % seglen == 0: stacks[(idx - skip) // seglen] = list(st)
    S, Am = st.pop(0); h = H(P)
    assert okP(P) and S & h == 0 and Am & h == sum(1 << (4 * u + 3) for u in us)
    st = [(S | (1 << (4 * u + 3)), Am ^ (Am & conf(u))) for u in us] + st
stacks[nseg] = list(st)
print("Stapel an Segmentgrenzen", [len(stacks[j]) for j in sorted(stacks)], "Kinder je Segment",
      [sum(len(us) for _, us in recs[skip + j * seglen: skip + (j + 1) * seglen]) for j in range(nseg)])
lit = lambda x: f"0x{x:x}"
PW = sum(enc(tuple(int(v) for v in C[i])) << (32 * i) for i in range(N))
D = ["import KDefs", "set_option maxRecDepth 100000", "namespace M", f"namespace {prefix}",
     f"def PW : ℕ := {lit(PW)}",
     "def M : List (List ℕ) := [" + ", ".join("[" + ", ".join(lit(x) for x in r) + "]" for r in M) + "]",
     "def MR : List (List ℕ) := [" + ", ".join("[" + ", ".join(lit(x) for x in r) + "]" for r in MR) + "]",
     "def T4 : List (List ℕ) := [" + ", ".join("[" + ", ".join(lit(x) for x in r) + "]" for r in T4) + "]",
     f"def OFF : ℕ := {lit(OFF)}", f"def EIGHTS : ℕ := {lit(EIGHTS)}",
     "def H : List (ℕ × ℕ) → ℕ := patMask M EIGHTS",
     "def cf (u : ℕ) : ℕ := let w := slotW PW 32 (u / 4); (OFF + " + " + ".join(f"colMask T4 {j} (dgt9 w {j})" for j in range(n)) + ") &&& EIGHTS",
     f"def ok : List (ℕ × ℕ) → Bool := fun P => patOk {n} {kk} P && noHitM MR (2 ^ 9 - 1) P",
     f"end {prefix}", "end M"]
pathlib.Path("Meas").mkdir(exist_ok=True)
open(f"Meas/{prefix}D.lean", "w").write("\n".join(D) + "\n")
def stlit(s): return "[" + ", ".join(f"({lit(a)}, {lit(b)})" for a, b in s) + "]"
for mi in range(0, nseg, per_mod):
    out = [f"import Meas.{prefix}D", "set_option maxRecDepth 100000", "set_option maxHeartbeats 0",
           "set_option Elab.async false", "set_option profiler true", "set_option profiler.threshold 100000",
           "namespace M", f"namespace {prefix}"]
    for j in range(mi, min(nseg, mi + per_mod)):
        cs = recs[skip + j * seglen: skip + (j + 1) * seglen]
        out.append(f"def cs{j} : List ECRec := [" + ",\n  ".join(f"({[tuple(p) for p in P]}, {[4 * u + 3 for u in us]})" for P, us in cs) + "]")
        out.append(f"def st{j} : List (ℕ × ℕ) := {stlit(stacks[j])}")
        out.append(f"def fin{j} : List (ℕ × ℕ) := {stlit(stacks[j + 1])}")
        out.append(f"theorem g{j} : ecTo H cf ok fin{j} cs{j} st{j} = true := by decide +kernel")
    out += [f"end {prefix}", "end M"]
    open(f"Meas/{prefix}S{mi // per_mod}.lean", "w").write("\n".join(out) + "\n")
print("geschrieben", nseg, "Segmente")
