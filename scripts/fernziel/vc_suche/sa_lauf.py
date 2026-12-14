#!/usr/bin/env python3
"""Treiber: sa.c fuer mehrere e und Seeds, danach vc exakt (alpha.py).
Aufruf: sa_lauf.py q r schritte T0 T1 seeds [start] e1 e2 ...
start: 'zuf' (zufaellig, Vorgabe) oder 'mds' (Transversale {sum g_i x_i = 0},
g_i = i, plus zufaellige Punkte; sa.c fuellt auf).
Schreibt Zeugen nach zeugen/sa_q{q}_r{r}_e{e}_s{seed}.txt, wenn vc/e > 2,
sonst nach roh/sa_zustaende/."""
import sys, os, subprocess, time
from huelle import Huelle, schreibe
from alpha import alpha

q, r, steps, T0, T1, seeds = (int(sys.argv[1]), int(sys.argv[2]), sys.argv[3],
                              sys.argv[4], sys.argv[5], int(sys.argv[6]))
rest = sys.argv[7:]
start = "zuf"
if rest and not rest[0].isdigit():
    start = rest.pop(0)
es = [int(a) for a in rest]
H = Huelle(q, r)
st = f"roh/struktur_q{q}_r{r}.txt"
if not os.path.exists(st):
    subprocess.run(["python3", "struktur.py", str(q), str(r), st], check=True)
os.makedirs("roh/sa_zustaende", exist_ok=True)
print(f"# sa_lauf.py q={q} r={r} schritte={steps} T={T0}->{T1} seeds=1..{seeds} start={start} SA_W={os.environ.get('SA_W', '4')}", flush=True)
startdat = []
if start == "mds":
    assert r <= q
    mds = []
    for n, x in enumerate(H.L):
        t = 0
        for i, c in enumerate(x):
            t = H.add[t][H.mul[i][c]]
        if t == 0:
            mds.append(n)
    assert len(mds) == q ** (r - 2) and H.ist_ueberdeckung(mds)
    startdat = [f"roh/sa_zustaende/mds_q{q}_r{r}.idx"]
    open(startdat[0], "w").write(" ".join(map(str, mds)) + "\n")
for e in es:
    for s in range(1, seeds + 1):
        tmp = f"roh/sa_zustaende/q{q}_r{r}_e{e}_s{s}_{start}.idx"
        t0 = time.time()
        o = subprocess.run(["./sa", st, str(e), steps, str(s), T0, T1, tmp] + startdat,
                           capture_output=True, text=True, check=True).stdout.strip()
        dt = time.time() - t0
        S = [int(w) for w in open(tmp).read().split()]
        ok = H.ist_ueberdeckung(S) and H.e(S) == e
        if not ok:
            print(f"e={e} seed={s}: keine Ueberdeckung gefunden ({o})", flush=True)
            continue
        a, ob, st2, _ = alpha(H, S, 300)
        vc = len(S) - a
        print(f"e={e} seed={s}: {o.split('bestes ')[1]}; vc={vc} ({st2}, vc>={len(S)-ob}) "
              f"vc/e={vc/e:.3f}  [{dt:.1f} s]", flush=True)
        if vc > 2 * e:
            pfad = f"zeugen/sa_q{q}_r{r}_e{e}_s{s}_{start}.txt"
            schreibe(pfad, H, S, f"vc={vc} methode=sa seed={s}")
            print("  Zeuge:", pfad, flush=True)
