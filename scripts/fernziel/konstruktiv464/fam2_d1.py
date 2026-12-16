"""Zusatz Familie 2, d = 1: U = {0, u}. Viererprojektionen injektiv <=> Traeger von u trifft jede Vierermenge
<=> |supp u| >= 3. Bis auf Symbolpermutationen und S6: u = (0,..,0,1,..,1) mit s = 3..6 Einsen. Budget 163 (326 Zeilen).
Schreibt Instanzen nach <instdir>/f2_d1_<s>.txt."""
import sys, orbit, export_inst
for s in range(3, 7):
    u = sum(1 << (2 * i) for i in range(6 - s, 6))
    U = [0, u]
    assert min(orbit.proj_sizes(U)) == 2
    export_inst.export(orbit.Model(U), f"{sys.argv[1]}/f2_d1_{s}.txt")
    print(s, "ok")
