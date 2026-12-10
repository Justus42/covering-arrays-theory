"""SDP-RESTMENGE-2: CSV aus laeufe2.jsonl (Claude Code, 10.12.2026).

Aufruf: python3 tabelle2.py <laeufe2.jsonl> <sdp_restmenge_2.csv>
Je (q, Lage) der maßgebliche SDP-Lauf (Schlüssel in MASSGEBLICH) und der LP-Lauf; exakte Schranke aus
dem Feld zertifikat_exakt (exakt rational, bound_num/bound_den), Spalte SDP/q^2, Laufzeit, Spitzenspeicher.
"""
import csv
import json
import sys
from fractions import Fraction

M_WAHR = {(4, "FC"): "8 (exakt)", (5, "FC"): "9 (exakt)", (5, "FD"): "9 (exakt)", (5, "random"): "9 (exakt)",
          (7, "FC"): "13 (bester Fund)", (8, "FC"): "16 (bester Fund)", (9, "FC"): "27 (exakt)"}
# (q, Lage) -> (solver, nur_m3, frobenius) des maßgeblichen SDP-Laufs
MASSGEBLICH = {(4, "FC"): ("clarabel", True, False), (5, "FC"): ("clarabel", True, False),
               (5, "FD"): ("clarabel", True, False), (5, "random"): ("scs", True, False),
               (7, "FC"): ("scs", True, False), (8, "FC"): ("scs", True, True), (9, "FC"): ("scs", True, True)}


def main(src, dst):
    runs = [json.loads(line) for line in open(src)]
    last = {}
    for r in runs:
        key = (r["q"], r["lage"], r["stufe"], r["solver"], r.get("nur_m3", False), r.get("frobenius", False))
        last[key] = r
    rows = []
    for (q, lage), (solver, m3, fr) in sorted(MASSGEBLICH.items()):
        lp = next((v for k, v in last.items() if k[:3] == (q, lage, "lp")), None)
        sd = last.get((q, lage, "sdp", solver, m3, fr))
        if sd is None:
            continue
        ce = sd.get("zertifikat_exakt")
        exakt = ""
        if ce:
            b = Fraction(int(ce["bound_num"]), int(ce["bound_den"]))
            exakt = f"{float(b):.6f} => M <= {b.numerator // b.denominator}"
        rows.append(dict(q=q, Lage=lage, LP=f"{lp['value']:.6f}" if lp else "",
                         SDP=f"{sd['value']:.6f}", SDP_dual=f"{sd['dual_value']:.6f}" if sd.get("dual_value") else "",
                         Loeser=solver + (" (M3, M4 geprüft)" if m3 else " (M3+M4)") + (", Frobenius" if fr else ""),
                         Status=sd["status"], exakte_Schranke=exakt, M_oder_bester_Fund=M_WAHR.get((q, lage), ""),
                         SDP_durch_q2=f"{sd['value'] / q**2:.4f}",
                         M4_min_eig=f"{sd['m4_at_opt']['min_eig']:.3g}" if "m4_at_opt" in sd else "",
                         Laufzeit_s=sd.get("total_time_end", sd.get("total_time")),
                         Speicher_GB=sd.get("maxrss_gb", ""), G=sd.get("G_gesamt", sd["G"]), nv=sd["ng"] + sd["nT"],
                         Bloecke_M3=" ".join(map(str, sd["blocks"]["M3"]["sizes"][:6])) + (" ..." if len(sd["blocks"]["M3"]["sizes"]) > 6 else "")))
    rows.append(dict(q=11, Lage="FC", LP="", SDP="nicht gelaufen (Speicher)", M_oder_bester_Fund="16 (bester Fund)",
                     G=100, nv=">= 41564", Speicher_GB=">= 755 (untere Schätzung SCS)"))
    cols = ["q", "Lage", "LP", "SDP", "SDP_dual", "Loeser", "Status", "exakte_Schranke", "M_oder_bester_Fund",
            "SDP_durch_q2", "M4_min_eig", "Laufzeit_s", "Speicher_GB", "G", "nv", "Bloecke_M3"]
    with open(dst, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
