"""Schmale Hülle um dreadnaut (nauty 2.8): Automorphismen-Erzeuger und kanonische Form gefärbter Graphen."""
import hashlib, re, subprocess

def _input(n, adj, cells, cmd):
    s = [f"n={n} g"]
    for v in range(n):
        s.append(" ".join(map(str, sorted(adj[v]))) + ";")
    s[-1] = s[-1][:-1] + "."
    part = "|".join(",".join(map(str, c)) for c in cells)
    s.append(f"f=[{part}] {cmd}\n")
    return "\n".join(s)

def run(n, adj, cells, cmd, traces=False):
    inp = ("At\n" if traces else "") + _input(n, adj, cells, cmd)
    return subprocess.run(["dreadnaut"], input=inp, capture_output=True, text=True, check=True).stdout

def grpsize_traces(n, adj, cells):
    """Gruppenordnung per Traces (für große Codes)."""
    out = run(n, adj, cells, "x", traces=True)
    return re.search(r"grpsize=([^;]+);", out).group(1)

def aut(n, adj, cells):
    """Liefert (Erzeuger als Listen, Gruppenordnung als String)."""
    out2 = run(n, adj, cells, "x")
    gens, buf, grp = [], None, None
    for line in out2.splitlines():
        if "grpsize" in line:
            grp = re.search(r"grpsize=([^;]+);", line).group(1)
            break
        if line.startswith("("):
            if buf: gens.append(buf)
            buf = line
        elif line.startswith(" ") and buf is not None:
            buf += " " + line
        else:
            if buf: gens.append(buf)
            buf = None
    if buf: gens.append(buf)
    perms = []
    for g in gens:
        p = list(range(n))
        for cyc in re.findall(r"\(([^)]*)\)", g):
            c = list(map(int, cyc.split()))
            for i in range(len(c)):
                p[c[i]] = c[(i + 1) % len(c)]
        perms.append(p)
    return perms, grp

def canon_hash(n, adj, cells):
    out = run(n, adj, cells, "c x b", traces=True)   # kanonische Form per Traces (schnell bei großen Codes)
    lines = out.splitlines()
    i = max(k for k, l in enumerate(lines) if "cpu time" in l)
    # erste Zeile(n) nach cpu time = Markierung, danach Graph "  v :  ...;"
    j = i + 1
    while j < len(lines) and ":" not in lines[j]:
        j += 1
    g = "\n".join(lines[j:])
    return hashlib.sha256(g.encode()).hexdigest()

def orbits_under(perms, items, act):
    """Bahnen einer Menge items (hashbar) unter der von perms erzeugten Gruppe; act(p, x) -> Bild."""
    parent = {x: x for x in items}
    def f(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for p in perms:
        for x in items:
            y = act(p, x)
            a, b = f(x), f(y)
            if a != b:
                parent[a] = b
    orb = {}
    for x in items:
        orb.setdefault(f(x), []).append(x)
    return list(orb.values())
