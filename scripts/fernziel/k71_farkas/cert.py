"""Zertifikate schreiben: certs/<i>.json.gz aus work/exact_{i}.json (Bahnenlösung) -> x je Kandidat (Wort, Zähler, Nenner).
Aufruf: python3 cert.py Index [Index ...]."""
import gzip, json, os, sys
import numpy as np
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mds_q9_t7")
sp = json.load(open(os.path.join(SRC, "species4.json")))
os.makedirs("certs", exist_ok=True)
for i in map(int, sys.argv[1:]):
    d = np.load(f"work/A_{i}.npz"); corb = np.load(f"work/orb_{i}.npz")["corb"]
    z = {int(o): v for o, v in json.load(open(f"work/exact_{i}.json"))["z"].items()}
    # nach Bahn sortiert, damit gzip die gleichen Brüche einer Bahn zusammenfasst
    x = [[list(map(int, w)), *z[int(o)]] for o, j, w in sorted((int(o), j, w) for j, (w, o) in enumerate(zip(d["C"].tolist(), corb)) if int(o) in z)]
    with gzip.GzipFile(f"certs/{i}.json.gz", "wb", mtime=0) as f:
        f.write(json.dumps({"species": sp[i][0], "type": "feasible", "x": x}, separators=(",", ":")).encode())
    print(i, sp[i][0], "Träger", len(x), "Bytes", os.path.getsize(f"certs/{i}.json.gz"), flush=True)
