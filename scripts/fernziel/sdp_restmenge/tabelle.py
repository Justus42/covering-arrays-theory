"""SDP-RESTMENGE: CSV aus laeufe.jsonl (letzter Lauf je Schlüssel).

Aufruf: python3 tabelle.py <laeufe.jsonl> <sdp_restmenge.csv>
Spalten: q, Lage, LP, SDP Clarabel, SDP SCS, wahres M bzw. bester Fund, Laufzeit, Blockgrößen.
SDP-Werte: volle SDP (M3 + M4), sonst M3-Stufe mit M4-Prüfung am Optimum (Spalte stufe_*).
"""
import csv
import json
import sys

M_WAHR = {(5, "FC"): "9 (exakt)", (5, "FD"): "9 (exakt)", (5, "random"): "9 (exakt)",
          (7, "FC"): "13 (bester Fund)", (9, "FC"): "27 (exakt)"}


def main(src, dst):
    runs = [json.loads(line) for line in open(src)]
    last = {}
    for r in runs:
        if r.get("extra"):
            continue
        key = (r["q"], r["lage"], r["stufe"], r["solver"], r.get("nur_m3", False))
        last[key] = r
    rows = []
    for (q, lage) in sorted({(k[0], k[1]) for k in last}):
        lp = last.get((q, lage, "lp", "clarabel", False))
        row = dict(q=q, Lage=lage, LP=f"{lp['value']:.6f}" if lp else "")
        times, blocks = [], ""
        for solver, col in [("clarabel", "SDP_Clarabel"), ("scs", "SDP_SCS")]:
            full = last.get((q, lage, "sdp", solver, False))
            m3 = last.get((q, lage, "sdp", solver, True))
            r = full or m3
            if r is None:
                row[col] = "nicht gelaufen"; row["stufe_" + solver] = ""
                continue
            row[col] = f"{r['value']:.6f}"
            if full:
                row["stufe_" + solver] = "M3+M4"
            else:
                row["stufe_" + solver] = f"M3; M4 am Optimum min.EW {r['m4_at_opt']['min_eig']:.2e}"
            row["status_" + solver] = r["status"]
            if r.get("scs_ls") or r.get("indirect"):
                row["status_" + solver] += f" ({r.get('indirect')})"
            times.append(f"{solver} {r['total_time']}s")
            b = r.get("blocks", {})
            blocks = "; ".join(f"{k}: N={v['N']} -> {v['sizes']}" for k, v in b.items())
        zs = [r["zertifikat"]["bound"] for r in runs if r["q"] == q and r["lage"] == lage and "zertifikat" in r]
        row["Zertifikat_M_le"] = f"{min(zs):.6f} -> {int(min(zs))}" if zs else ""
        row["M_wahr_bzw_bester_Fund"] = M_WAHR.get((q, lage), "")
        row["Laufzeit"] = ", ".join(times)
        row["Bloecke"] = blocks
        rows.append(row)
    cols = ["q", "Lage", "LP", "SDP_Clarabel", "SDP_SCS", "M_wahr_bzw_bester_Fund", "Zertifikat_M_le", "Laufzeit", "Bloecke",
            "stufe_clarabel", "stufe_scs", "status_clarabel", "status_scs"]
    with open(dst, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})
    for r in rows:
        print(r)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
