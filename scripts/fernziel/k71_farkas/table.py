"""Tabelle je Spezies (Markdown) aus work/olp_simplex.txt, work/exact.txt, work/build.txt, certs/.
Spezies mit Lösungen laut Kette (mds_q9_t7/output.txt, 'U-Vertreter' > 0) werden markiert."""
import json, os, re
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mds_q9_t7")
sp = json.load(open(os.path.join(SRC, "species4.json")))
withsol = set()
for l in open(os.path.join(SRC, "output.txt")):
    m = re.search(r"\] (\S+): Kandidaten .*U-Vertreter (\d+)", l)
    if m and int(m.group(2)) > 0: withsol.add(m.group(1))
olp = {d["i"]: d for d in map(json.loads, open("work/olp_simplex.txt"))}
ex = {d["i"]: d for d in map(json.loads, open("work/exact.txt"))}
cand = {int(l.split()[0]): int(l.split()[5]) for l in open("work/build.txt")}
sup = {int(l.split()[0]): int(l.split()[3]) for l in open("work/cert.txt")}
print("| # | Spezies | Lösungen (Kette) | Kandidaten | \\|Aut(X)\\| | Bahnen-LP (Muster × Kandidaten) | LP | Simplex s | Träger | Nenner (Stellen) | Zertifikat (Bytes, gz) |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for i, (name, _) in enumerate(sp):
    o, e = olp[i], ex[i]
    den = max(len(str(b)) for _, b in json.load(open(f"work/exact_{i}.json"))["z"].values())
    print(f"| {i} | `{name}` | {'ja' if name in withsol else 'nein'} | {cand[i]} | {o['grp']} | {o['rows']} × {o['cols']} | "
          f"{'zulässig' if o['status'] == 'Optimal' and e['exact'] == 'zulässig' else o['status']} | {o['sec']} | {sup[i]} | {den} | {os.path.getsize(f'certs/{i}.json.gz')} |")
print(f"\nSpezies mit Lösungen: {len(withsol)}; LP zulässig (exakt): {sum(1 for i in ex if ex[i]['exact'] == 'zulässig')} von {len(sp)}; "
      f"Simplex zusammen {sum(o['sec'] for o in olp.values()):.0f} s")
