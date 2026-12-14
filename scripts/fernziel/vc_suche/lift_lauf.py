#!/usr/bin/env python3
"""Suche nach liftbaren S in L_r und Lift nach L_{r+m} (siehe struktur_lift.py).

Lemma (Lift): S^(m) ∩ {x_{r+1..r+m} = c} = S + sum c_k t_k, also
e(S^(m)) = q^m e(S) und vc(S^(m)) >= q^m vc(S).
Aufruf: lift_lauf.py q r schritte T0 T1 seeds 't1,t2,..' zeit_alpha e1 e2 ...
"""
import sys, os, subprocess, time
from huelle import Huelle, schreibe
from alpha import alpha

q, r, steps, T0, T1, seeds = (int(sys.argv[1]), int(sys.argv[2]), sys.argv[3],
                              sys.argv[4], sys.argv[5], int(sys.argv[6]))
tsp = sys.argv[7]
ts = [tuple(int(c) for c in a) for a in tsp.split(",")]
zeit = float(sys.argv[8])
es = [int(a) for a in sys.argv[9:]]
m = len(ts)
H = Huelle(q, r)
Hm = Huelle(q, r + m) if q ** (r + m - 1) <= 200000 else None
st = f"roh/struktur_q{q}_r{r}_lift_{tsp.replace(',', '-')}.txt"
if not os.path.exists(st):
    subprocess.run(["python3", "struktur_lift.py", str(q), str(r), st] + tsp.split(","), check=True)
mds = []
for n, x in enumerate(H.L):
    t = 0
    for i, c in enumerate(x):
        t = H.add[t][H.mul[i][c]]
    if t == 0:
        mds.append(n)
os.makedirs("roh/sa_zustaende", exist_ok=True)
start = f"roh/sa_zustaende/mds_q{q}_r{r}.idx"
open(start, "w").write(" ".join(map(str, mds)) + "\n")
if os.environ.get("START"):      # Startzustand aus einem Zeugen (huelle.lies-Format)
    from huelle import lies
    _, _, pts = lies(os.environ["START"])
    start = f"roh/sa_zustaende/start_{os.path.basename(os.environ['START'])}.idx"
    open(start, "w").write(" ".join(str(H.idx[p]) for p in pts) + "\n")
print(f"# lift_lauf.py q={q} r={r} -> r+m={r+m} t={tsp} schritte={steps} T={T0}->{T1} "
      f"seeds=1..{seeds} SA_W={os.environ.get('SA_W', '4')} zeit_alpha={zeit} "
      f"start={os.environ.get('START', 'mds')}", flush=True)


def heben(S):
    out = []
    from itertools import product
    for y in S:
        for c in product(range(q), repeat=m):
            x = list(H.L[y])
            for ck, tk in zip(c, ts):
                x = [H.add[a][H.mul[ck][b]] for a, b in zip(x, tk)]
            out.append(Hm.idx[tuple(x) + c])
    return out


for e in es:
    for s in range(1, seeds + 1):
        tmp = f"roh/sa_zustaende/lift_q{q}_r{r}_{tsp.replace(',', '-')}_e{e}_s{s}.idx"
        t0 = time.time()
        o = subprocess.run(["./sa", st, str(e), steps, str(s), T0, T1, tmp, start],
                           capture_output=True, text=True, check=True).stdout.strip()
        S = [int(w) for w in open(tmp).read().split()]
        if not (H.ist_ueberdeckung(S) and H.e(S) == e):
            print(f"e={e} seed={s}: keine Ueberdeckung ({o})", flush=True)
            continue
        a, ob, st2, _ = alpha(H, S, 300)
        vc = len(S) - a
        zeile = (f"e={e} seed={s}: {o.split('bestes ')[1]}; vc={vc} ({st2}) vc/e={vc/e:.3f} "
                 f"[{time.time()-t0:.1f} s]")
        if Hm is not None:
            S1 = heben(S)
            ok = Hm.ist_ueberdeckung(S1) and Hm.e(S1) == q ** m * e
            zeile += f" | Lift r={r+m}: Ueberdeckung={'ja' if ok else 'NEIN'}"
            if ok and vc > 2 * e:
                t1 = time.time()
                a1, ob1, st3, _ = alpha(Hm, S1, zeit)
                vc1, e1 = len(S1) - a1, q ** m * e
                zeile += (f", e'={e1}, vc'={vc1} ({st3}, vc' >= {len(S1)-ob1}, "
                          f"Lemma: >= {q**m*vc}) vc'/e'={vc1/e1:.3f} [{time.time()-t1:.1f} s]")
                p1 = f"zeugen/lift_q{q}_r{r+m}_aus_r{r}_e{e}_s{s}.txt"
                schreibe(p1, Hm, S1, f"vc={vc1} ({st3}) methode=lift t={tsp} aus r={r} e={e} seed={s}")
                zeile += f" Zeuge {p1}"
        print(zeile, flush=True)
        if vc > 2 * e:
            p = f"zeugen/liftbar_q{q}_r{r}_{tsp.replace(',', '-')}_e{e}_s{s}.txt"
            schreibe(p, H, S, f"vc={vc} methode=sa+liftbar t={tsp} seed={s}")
            print("  Zeuge:", p, flush=True)
