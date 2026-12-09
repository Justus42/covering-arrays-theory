"""KORANG4-SUCHE: ein Durchgang ueber alle Kandidaten, P ILPs parallel (je ein Prozess).

Aufruf: python3 korang4_lauf.py <outdir> <P> [id ...]
- Liest <outdir>/korang4_kandidaten.json, schreibt <outdir>/ilp/<id>.json.
- Schon vorhandene Ergebnisse (z. B. q5_F0 aus Gate 0) werden nicht neu gerechnet.
- Rekordregel: |W| <= REKORD[q] -> keine weiteren ILPs fuer dieses q starten.
- K4 verletzt -> alle Laeufe sofort anhalten.
"""
import json
import os
import subprocess
import sys
import time

from korang4_suche import REKORD


def main():
    out = sys.argv[1]
    P = int(sys.argv[2])
    ilpdir = os.path.join(out, "ilp")
    os.makedirs(ilpdir, exist_ok=True)
    cands = json.load(open(os.path.join(out, "korang4_kandidaten.json")))
    if len(sys.argv) > 3:
        want = set(sys.argv[3:])
        cands = [c for c in cands if c["id"] in want]
    queue = [c for c in cands if not os.path.exists(os.path.join(ilpdir, c["id"] + ".json"))]
    running = {}
    stop_q = set()
    t0 = time.time()
    log = open(os.path.join(out, "korang4_lauf.log"), "a")

    def note(s):
        line = f"[{time.time() - t0:8.1f} s] {s}"
        print(line, flush=True)
        log.write(line + "\n")
        log.flush()

    halt = False
    while (queue or running) and not halt:
        while queue and len(running) < P:
            c = queue.pop(0)
            if c["q"] in stop_q:
                note(f"uebersprungen (Rekordregel q = {c['q']}): {c['id']}")
                continue
            pr = subprocess.Popen([sys.executable, "korang4_suche.py", "ilp", ilpdir, c["id"]],
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            running[c["id"]] = (pr, c)
            note(f"start {c['id']} (L = {c['L']})")
        time.sleep(2)
        for cid in list(running):
            pr, c = running[cid]
            if pr.poll() is None:
                continue
            outtxt = pr.stdout.read().strip()
            del running[cid]
            path = os.path.join(ilpdir, cid + ".json")
            if pr.returncode != 0 or not os.path.exists(path):
                note(f"FEHLER {cid}: rc = {pr.returncode} {outtxt[-500:]}")
                continue
            rec = json.load(open(path))
            note(f"fertig {cid}: L {rec['L']}, best {rec['best']}, lb {rec['untere_schranke']}, "
                 f"{rec['status']}, {rec['wall_s']} s, K4 {rec.get('k4_ok')}, A {rec.get('kriterium_A')}")
            if rec.get("k4_ok") is False:
                note(f"ABBRUCH: K4 verletzt bei {cid}")
                halt = True
            if rec.get("kriterium_A") is False:
                note(f"ABBRUCH: Loesung erfuellt Kriterium A nicht bei {cid}")
                halt = True
            q = rec["q"]
            if q in REKORD and rec["best"] is not None and rec["best"] <= REKORD[q]:
                note(f"REKORDSCHWELLE q = {q}: |W| = {rec['best']} bei {cid}")
                stop_q.add(q)
    if halt:
        for cid, (pr, c) in running.items():
            pr.kill()
            note(f"angehalten: {cid}")
    note(f"Ende, Wandzeit {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
