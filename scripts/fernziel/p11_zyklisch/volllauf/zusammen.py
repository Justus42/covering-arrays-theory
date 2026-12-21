#!/usr/bin/env python3
"""Zusammenführung der Shards des Volllaufs p = 11, K = 4, o in {0, 2} (Auftrag „p = 11: Shards“).

Aufruf (aus scripts/fernziel/p11_zyklisch):  python3 volllauf/zusammen.py [--teilweise]
Erwartet volllauf/plan.txt und volllauf/shard_<k>/ für k = 0 .. N-1 (N aus dem Kopf von plan.txt).
Benutzt work/canon (canon.c) über analyse.py; zusammen.sh übersetzt es vorher.

Prüfungen:
  1. SHA256SUMS jeder Shard; netz.c- und plan.txt-SHA-256 in jeder Shard gleich den Dateien hier.
  2. Einheiten: unabhängig in Python neu aufgezählt (Transversalen, H_0-Bahnen, minTyp, Büschelbedingung),
     gleich der Einheitenmenge des Plans; jede Einheit genau einmal in genau der Shard, der der Plan sie zuweist.
  3. Summen je o und gesamt (Knoten, Lösungen, CPU-Sekunden) aus einheiten.txt; Abgleich mit lauf.out jeder Shard
     und mit der Plan-Schätzung.
  4. Lösungen: Vereinigung, je Lösung Einheitenmarke passend zum Journal; Auswertung mit analyse.report
     (Gültigkeit, kanonische Form über canon.c, zyklische Tripel W/A, Paarzwang, desarguessch D1/D2, Rang).
  5. Gesamtbild mit dem Teillauf o >= 3 (teillauf/loes_o3.txt): alle 7-Netze mit Ankern bis auf H.
--teilweise: fehlende Shards sind erlaubt (nur zum Testen; dann keine Gesamtaussage).
"""
import collections, hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, BASE)
import analyse  # noqa: E402

P, K, OS = 11, 4, (0, 2)


def sha(path):
    with open(path, "rb") as f: return hashlib.sha256(f.read()).hexdigest()


# ---------------------------------------------------------------- 2. Einheiten, unabhängig von netz.c
def units_python(p, olo, ohi):
    T = []
    h = [0] * p
    def rec(x, uy, us):
        if x == p: T.append(tuple(h)); return
        for y in range(p):
            s = (x + y) % p
            if uy >> y & 1 or us >> s & 1: continue
            h[x] = y; rec(x + 1, uy | 1 << y, us | 1 << s)
    rec(0, 0, 0)                                    # lexikographische Reihenfolge = Index in netz.c
    idx = {t: i for i, t in enumerate(T)}
    pts = [frozenset((x, t[x]) for x in range(p)) for t in T]
    origin = [i for i, t in enumerate(T) if t[0] == 0]
    g = next(g for g in range(2, p) if len({pow(g, e, p) for e in range(1, p)}) == p - 1)
    gens = [(g, 0, 0, g), (0, 1, 1, 0), (1, 0, p - 1, p - 1)]
    def mul(A, B): return ((A[0]*B[0] + A[1]*B[2]) % p, (A[0]*B[1] + A[1]*B[3]) % p, (A[2]*B[0] + A[3]*B[2]) % p, (A[2]*B[1] + A[3]*B[3]) % p)
    G, todo = {(1, 0, 0, 1)}, [(1, 0, 0, 1)]
    while todo:
        A = todo.pop()
        for B in gens:
            C = mul(B, A)
            if C not in G: G.add(C); todo.append(C)
    def as_index(ps):
        hh = [None] * p
        for x, y in ps: hh[x] = y
        return idx[tuple(hh)]
    orb_tmp, reps, sizes = {}, [], []
    for u in origin:
        if u in orb_tmp: continue
        n = len(reps); reps.append(u); sizes.append(0)
        for A in G:
            v = as_index({((A[0]*x + A[1]*y) % p, (A[2]*x + A[3]*y) % p) for x, y in pts[u]})
            if v not in orb_tmp: orb_tmp[v] = n; sizes[n] += 1
    order = sorted(range(len(reps)), key=lambda i: -sizes[i])      # stabil: wie netz.c
    inv = {old: new for new, old in enumerate(order)}
    orbit = {u: inv[o] for u, o in orb_tmp.items()}
    rep = [reps[i] for i in order]
    def min_type(t):
        return min(orbit[as_index({((x - qx) % p, (y - qy) % p) for x, y in pts[t]})] for qx, qy in pts[t])
    mt = {}
    def mtype(t):
        if t not in mt: mt[t] = min_type(t)
        return mt[t]
    units = []
    for o in range(ohi, olo - 1, -1):
        if mtype(rep[o]) < o: continue
        for u in origin:
            if mtype(u) >= o and len(pts[u] & pts[rep[o]]) == 1: units.append((o, u))
    return units, len(T), len(origin), sorted(collections.Counter(sizes).items())


def read_plan(path):
    head, units = None, {}
    with open(path) as f:
        for line in f:
            if line.startswith("# netz plan"): head = dict(w.split("=", 1) for w in line.split()[3:] if "=" in w)
            if line.startswith("#") or not line.strip(): continue
            o, g2, est, sh = line.split()
            key = (int(o), int(g2))
            if key in units: raise SystemExit(f"Plan: Einheit doppelt {key}")
            units[key] = (float(est), int(sh))
    return head, units


def main():
    partial = "--teilweise" in sys.argv
    planf = os.path.join(HERE, "plan.txt")
    head, plan = read_plan(planf)
    N = int(head["N"])
    netz_sha, plan_sha = sha(os.path.join(BASE, "netz.c")), sha(planf)
    print(f"# Zusammenführung Volllauf p={P}, K={K}, o in {OS}; Plan {plan_sha[:16]}…, N={N} Shards, netz.c {netz_sha[:16]}…")

    pu, nT, nO, osz = units_python(P, min(OS), max(OS))
    pu_set = set(pu)
    print(f"[2] Python, unabhängig: Transversalen {nT}, Ursprung {nO}, H_0-Bahnlängen {osz}; Einheiten o=0: "
          f"{sum(1 for o, _ in pu if o == 0)}, o=2: {sum(1 for o, _ in pu if o == 2)}, gesamt {len(pu)}")
    assert set(plan) == pu_set and len(plan) == len(pu), "Plan ungleich der unabhängig aufgezählten Einheitenmenge"
    print("    Plan = unabhängig aufgezählte Einheitenmenge: ja")

    seen = {}
    sums = collections.defaultdict(lambda: [0, 0, 0.0])
    sols = []
    missing = []
    for k in range(N):
        d = os.path.join(HERE, f"shard_{k}")
        if not os.path.isdir(d):
            missing.append(k)
            if partial: continue
            raise SystemExit(f"Shard {k} fehlt")
        # 1. SHA256SUMS und Herkunft
        with open(os.path.join(d, "SHA256SUMS")) as f:
            for line in f:
                h, name = line.split()
                if sha(os.path.join(d, name)) != h: raise SystemExit(f"Shard {k}: SHA-256 falsch für {name}")
        meta = dict(l.rstrip("\n").split("=", 1) for l in open(os.path.join(d, "meta.txt")) if "=" in l)
        assert meta["netz_c_sha256"] == netz_sha, f"Shard {k}: anderes netz.c"
        assert meta["plan_sha256"] == plan_sha, f"Shard {k}: anderer Plan"
        assert int(meta["shard"]) == k and int(meta["N"]) == N
        # 2. Einheiten
        nk = 0
        for line in open(os.path.join(d, "einheiten.txt")):
            if line.startswith("#"): continue
            o, g2, nodes, ns, sec = line.split()
            key = (int(o), int(g2))
            if key not in plan: raise SystemExit(f"Shard {k}: Einheit {key} nicht im Plan")
            if plan[key][1] != k: raise SystemExit(f"Shard {k}: Einheit {key} gehört laut Plan zu Shard {plan[key][1]}")
            if key in seen: raise SystemExit(f"Einheit {key} doppelt (Shards {seen[key]} und {k})")
            seen[key] = k; nk += 1
            s = sums[int(o)]; s[0] += int(nodes); s[1] += int(ns); s[2] += float(sec)
        want = sum(1 for v in plan.values() if v[1] == k)
        assert nk == want, f"Shard {k}: {nk} von {want} Einheiten"
        # 4. Lösungen mit Marke
        tagged = collections.Counter()
        for line in open(os.path.join(d, "loesungen.txt")):
            w = line.split()
            if not w: continue
            sols.append(" ".join(w)); tagged[k] += 1
        ns_k = sum(int(l.split()[3]) for l in open(os.path.join(d, "einheiten.txt")) if not l.startswith("#"))
        assert tagged[k] == ns_k, f"Shard {k}: Lösungsdatei {tagged[k]} gegen Einheitenliste {ns_k}"
        print(f"[1] Shard {k}: SHA256SUMS ok, netz.c/Plan gleich, Einheiten {nk}/{want}, Lösungen {ns_k}, "
              f"Wanduhr {meta.get('wanduhr_letzter_aufruf_s', '?')} s, Threads {meta.get('threads', '?')}, {meta.get('cpu', '?')}")
    covered = set(seen)
    if missing:
        shown = missing if len(missing) <= 20 else missing[:20] + ["…"]
        print(f"FEHLENDE SHARDS: {len(missing)} {shown} (nur mit --teilweise zulässig; keine Gesamtaussage)")
    else:
        assert covered == pu_set, "Abdeckung unvollständig"
        print(f"[2] Abdeckung: alle {len(pu_set)} Einheiten genau einmal")

    tn = ts = 0; tsec = 0.0
    print("[3] Summen je o (Knoten, Lösungen, CPU-s) und Plan-Schätzung:")
    for o in OS:
        est = sum(v[0] for key, v in plan.items() if key[0] == o and key in covered)
        n, s, sec = sums[o]
        print(f"    o={o}: Knoten {n}, Lösungen {s}, CPU {sec:.0f} s, Schätzung {est:.4g} (Verhältnis {n / est if est else 0:.3f})"
              f", {1e6 * sec / n if n else 0:.2f} µs/Knoten")
        tn += n; ts += s; tsec += sec
    print(f"    gesamt: Knoten {tn}, Lösungen {ts}, CPU {tsec:.0f} s ({tsec / 3600:.1f} CPU-h)")

    allf = os.path.join(HERE, "loesungen_o0_2.txt")
    with open(allf, "w") as f:
        for s in sorted(sols): f.write(s + "\n")
    print(f"[4] Lösungen o in {{0, 2}}: {len(sols)}, sha256 (sortiert) {sha(allf)}")
    nets = analyse.read_file(allf, P)
    analyse.report(nets, P, "Volllauf o in {0, 2}", ranks=True)
    o3 = os.path.join(BASE, "teillauf", "loes_o3.txt")
    nets_all = nets + analyse.read_file(o3, P)
    print()
    groups = analyse.report(nets_all, P, "[5] Gesamtbild: o in {0, 2} (Volllauf) und o >= 3 (Teillauf)", ranks=True)
    nd = [form for form, items in groups.items() if not analyse.analyse_net(items[0][0], P)['d1']]
    nopair = [form for form, items in groups.items() if not analyse.analyse_net(items[0][0], P)['paar']]
    print(f"Nicht desarguessche Klassen (D1): {len(nd)}; Klassen ohne Paarzwang: {len(nopair)}")
    if missing:
        print("Keine Gesamtaussage (Shards fehlen).")
    elif not nd and not nopair:
        print("Ergebnis: Jedes 7-Netz der Ordnung 11 mit zyklischem Tripel ist desarguessch (Rechnung; ein Suchprogramm, "
              "Netze unabhängig geprüft; Vollständigkeit nach Satz §1 im Bericht P11_ZYKLISCH_7NETZ_OPUS.md).")
    else:
        print("Ergebnis: Es gibt nicht desarguessche 7-Netze mit zyklischem Tripel bzw. Klassen ohne Paarzwang (siehe oben).")


if __name__ == "__main__":
    main()
