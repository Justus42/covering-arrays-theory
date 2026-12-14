"""Ein Lauf: python3 run_one.py q mode delta [maxw] [norm_eq]"""
import sys
from g4sdp import Modell
from g4solve import solve
q, mode, delta = int(sys.argv[1]), sys.argv[2], float(sys.argv[3])
maxw = None if len(sys.argv) < 5 or sys.argv[4] == "-" else int(sys.argv[4])
neq = len(sys.argv) > 5 and sys.argv[5] == "eq"
import os
lokw = os.environ.get("LOKW")
m = Modell(q, mode, delta, maxw, norm_eq=neq, lokw=None if lokw is None else int(lokw),
           loksym=os.environ.get("LOKSYM") == "1")
import os
solve(m, eps=float(os.environ.get("EPS", "1e-6")))
