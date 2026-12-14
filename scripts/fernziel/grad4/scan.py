"""Schwellensuche (numerisch, SCS): kleinstes delta mit t* >= -tol.  python3 scan.py q mode lo hi [maxw] [steps]"""
import sys, time
from g4sdp import Modell
from g4solve import solve
q, mode, lo, hi = int(sys.argv[1]), sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
maxw = None if len(sys.argv) < 6 or sys.argv[5] == "-" else int(sys.argv[5])
steps = int(sys.argv[6]) if len(sys.argv) > 6 else 12
quiet = lambda *a: None
def t_of(d):
    m = Modell(q, mode, d, maxw, log=quiet)
    r = solve(m, log=quiet, eps=float(__import__("os").environ.get("EPS","1e-6")))
    print(f"  delta = {d:.6f}: t* = {r['t']:.3e} ({r['status']})", flush=True)
    return r["t"]
tol = 1e-6
assert t_of(hi) > -tol, "hi nicht zulaessig"
if t_of(lo) > -tol:
    print(f"q={q} {mode}: schon lo zulaessig"); sys.exit()
for _ in range(steps):
    mid = (lo + hi) / 2
    if t_of(mid) > -tol: hi = mid
    else: lo = mid
print(f"q={q} mode={mode} maxw={maxw}: Schwelle (numerisch) in [{lo:.6f}, {hi:.6f}]")
