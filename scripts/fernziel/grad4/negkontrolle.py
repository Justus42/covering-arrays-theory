"""Negativkontrolle der Zertifikatspruefung: Dual aus delta_a, geprueft gegen das Modell zu delta_b.
Fuer delta_b zulaessig (echtes W oder numerisch zulaessig) muss die Pruefung scheitern."""
import sys
from g4sdp import Modell
from g4solve import solve
from cert import certify
q, da, db = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
ma = Modell(q, "bin", da)
sol = solve(ma, eps=1e-7)
mb = Modell(q, "bin", db)
assert mb.U == ma.U and all(a[2] == b[2] for a, b in zip(ma.items, mb.items))
ok, worst, _ = certify(mb, sol)
print("NEGATIVKONTROLLE BESTANDEN (Pruefung scheitert)" if not ok else "NEGATIVKONTROLLE FEHLGESCHLAGEN")
