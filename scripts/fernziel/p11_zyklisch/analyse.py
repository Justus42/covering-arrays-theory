#!/usr/bin/env python3
"""Analyse der Netze mit zyklischem Ankertripel (Auftrag „p = 11: zyklisches Tripel im 7-Netz“).

Netze werden als Liste von Klassen gespeichert; eine Klasse ist eine Liste der Linienlabels der p*p Punkte
(Punkt (x, y) an Stelle x*p + y). Die Ankerklassen sind x, y, x + y.

Prüfwege:
  Zyklizität eines Tripels
    W (Zeuge, hier): explizite Isotopie zu (Z_p, +) aus der Hauptloop an einem Punkt, dann vollständige Prüfung
      gamma(L(i, j)) = gamma(u_i) + gamma(v_j) für alle i, j.
    A (Albert, hier und unabhängig in canon.c): Hauptloop am Punkt 0 assoziativ.
    R (Rang, nur Vertreter): p-Rang der Inzidenzmatrix des 3-Teilnetzes = 3p − 3 (Moorhouse Thm. 3.3).
  Desarguessch
    D1: in Ankerkoordinaten ist jede Linie jeder weiteren Klasse eine affine Gerade (Lemma §4.4 in
        DREITEILNETZE_DATEN_OPUS.md: die Einbettung ist dort bis auf Skalare eindeutig).
    D2: alle Tripel zyklisch (Moorhouse, Satz 3.8, mit Lemma §4.4).
  Isomorphie: kanonische Form aus canon.c (Rahmen = zyklisches Tripel, Ursprung, Erzeuger); für p = 7 zusätzlich
    eine unabhängige Python-Implementierung (canon_py), die dieselbe Zeichenkette liefern muss.

Aufruf: analyse.py <befehl> ...   (siehe main)
"""
import collections, itertools, subprocess, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))


def anchors(p):
    return [[x for x in range(p) for y in range(p)], [y for x in range(p) for y in range(p)],
            [(x + y) % p for x in range(p) for y in range(p)]]


def read_file(path, p):
    nets = []
    with open(path) as f:
        for line in f:
            w = line.split()
            if not w: continue
            nets.append(anchors(p) + [[ord(ch) - 97 for ch in s] for s in w])
    return nets


def net_words(classes):
    return " ".join("".join(chr(97 + v) for v in c) for c in classes)


# ---------------------------------------------------------------- Gültigkeit
def check_net(classes, p):
    """Jede Klasse zerlegt die Punkte in p Linien zu p Punkten; Linien verschiedener Klassen treffen sich genau einmal."""
    n = p * p
    for c in classes:
        if len(c) != n or collections.Counter(c) != collections.Counter({l: p for l in range(p)}): return False
    for a, b in itertools.combinations(range(len(classes)), 2):
        if len({(classes[a][q], classes[b][q]) for q in range(n)}) != n: return False
    return True


# ---------------------------------------------------------------- Zyklizität
def point_table(A, B, p):
    t = {}
    for q in range(p * p): t[(A[q], B[q])] = q
    return t


def principal_loop(A, B, C, O, p):
    at = point_table(A, B, p)
    i0, j0 = A[O], B[O]
    u = [C[at[(i, j0)]] for i in range(p)]          # u_i
    v = [C[at[(i0, j)]] for j in range(p)]          # v_j
    iu = {c: i for i, c in enumerate(u)}
    jv = {c: j for j, c in enumerate(v)}
    op = [[C[at[(iu[c1], jv[c2])]] for c2 in range(p)] for c1 in range(p)]
    return op, C[O], u, v, at


def cyclic_witness(A, B, C, p, O=0):
    op, e, u, v, at = principal_loop(A, B, C, O, p)
    g = (e + 1) % p
    gam, x, k = {e: 0}, g, 1
    while x != e:
        if x in gam or k > p: return False
        gam[x] = k; k += 1; x = op[x][g]
    if len(gam) != p: return False
    for i in range(p):
        for j in range(p):
            if gam[C[at[(i, j)]]] != (gam[u[i]] + gam[v[j]]) % p: return False
    return True


def cyclic_albert(A, B, C, p, O=0):
    op = principal_loop(A, B, C, O, p)[0]
    return all(op[op[a][b]][c] == op[a][op[b][c]] for a in range(p) for b in range(p) for c in range(p))


def rank_mod_p(classes, p):
    """p-Rang der Inzidenzmatrix Punkte x Linien (affin, ohne Fernelemente)."""
    rows = []
    k = len(classes)
    for q in range(p * p):
        r = [0] * (k * p)
        for ci, c in enumerate(classes): r[ci * p + c[q]] = 1
        rows.append(r)
    m, ncol, rk = rows, k * p, 0
    for col in range(ncol):
        piv = next((r for r in range(rk, len(m)) if m[r][col] % p), None)
        if piv is None: continue
        m[rk], m[piv] = m[piv], m[rk]
        inv = pow(m[rk][col], p - 2, p)
        m[rk] = [(x * inv) % p for x in m[rk]]
        for r in range(len(m)):
            if r != rk and m[r][col] % p:
                f = m[r][col]
                m[r] = [(x - f * y) % p for x, y in zip(m[r], m[rk])]
        rk += 1
    return rk


# ---------------------------------------------------------------- Desarguessch
def class_is_linear(c, p):
    lines = collections.defaultdict(list)
    for q in range(p * p): lines[c[q]].append((q // p, q % p))
    for pts in lines.values():
        (x0, y0) = pts[0]
        ok = False
        for m in range(p):
            if all((y - y0 - m * (x - x0)) % p == 0 for x, y in pts): ok = True; break
        if not ok and all(x == x0 for x, y in pts): ok = True
        if not ok: return False
    return True


def analyse_net(classes, p, ranks=False):
    k = len(classes)
    trip = list(itertools.combinations(range(k), 3))
    cw = {t: cyclic_witness(*(classes[i] for i in t), p) for t in trip}
    ca = {t: cyclic_albert(*(classes[i] for i in t), p) for t in trip}
    cyc = [t for t in trip if cw[t]]
    pair = any(len(set(s) & set(t)) == 2 for s, t in itertools.combinations(cyc, 2))
    # D1: nach Normierung am ersten zyklischen Tripel (Ursprung Punkt 0) sind alle Linien affine Geraden
    d1 = bool(cyc) and all(class_is_linear(c, p) for c in normalize_to_anchors(classes, cyc[0], p))
    d2 = len(cyc) == len(trip)
    res = dict(k=k, zyk=cyc, nzyk=len(cyc), ntrip=len(trip), wa_gleich=(cw == ca), paar=pair, d1=d1, d2=d2)
    # Paarzwang relativ zum Ankertripel (0, 1, 2)
    res['paar_anker'] = any(len({0, 1, 2} & set(t)) == 2 for t in cyc)
    if ranks:
        res['rang'] = rank_mod_p(classes, p)
        rr = {t: rank_mod_p([classes[i] for i in t], p) for t in trip}
        res['rang_tripel_ok'] = all((rr[t] == 3 * p - 3) == cw[t] and rr[t] in (3 * p - 3, 3 * p - 2) for t in trip)
    return res


# ---------------------------------------------------------------- kanonische Form
def canon_c(nets, p):
    if not nets: return []
    k = len(nets[0])
    inp = f"{p} {k}\n" + "".join(net_words(n) + "\n" for n in nets)
    out = subprocess.run([os.path.join(HERE, "work", "canon")], input=inp, capture_output=True, text=True, check=True).stdout
    res = []
    for line in out.strip().split("\n"):
        w = line.split()
        res.append(dict(form=w[0], aut=int(w[1][4:]), zyk=int(w[2][4:]), tripel=[tuple(map(int, t.split("."))) for t in w[3:]]))
    return res


def canon_py(classes, p):
    """Unabhängige Python-Implementierung derselben kanonischen Form (Rahmen über Skalare statt Erzeuger)."""
    k = len(classes)
    best, cnt = None, 0
    cyc = [t for t in itertools.combinations(range(k), 3) if cyclic_witness(*(classes[i] for i in t), p)]
    for t in cyc:
        for A_, B_, C_ in itertools.permutations(t):
            A, B, C = classes[A_], classes[B_], classes[C_]
            others = [classes[d] for d in range(k) if d not in t]
            for O in range(p * p):
                op, e, u, v, at = principal_loop(A, B, C, O, p)
                g = (e + 1) % p
                gam0, x, s = {e: 0}, g, 1
                while x != e: gam0[x] = s; s += 1; x = op[x][g]
                for sc in range(1, p):
                    gam = {c: (sc * val) % p for c, val in gam0.items()}
                    X = [gam[u[A[q]]] for q in range(p * p)]
                    Y = [gam[v[B[q]]] for q in range(p * p)]
                    pt = [0] * (p * p)
                    for q in range(p * p): pt[X[q] * p + Y[q]] = q
                    encs = []
                    for D in others:
                        mp, enc = {}, []
                        for nq in range(p * p):
                            l = D[pt[nq]]
                            if l not in mp: mp[l] = len(mp)
                            enc.append(mp[l])
                        encs.append(tuple(enc))
                    encs.sort()
                    key = tuple(encs)
                    if best is None or key < best: best, cnt = key, 1
                    elif key == best: cnt += 1
    form = ".".join("".join(chr(97 + v) for v in e) for e in best) if best else "KEIN_ZYKLISCHES_TRIPEL"
    return form, cnt


# ---------------------------------------------------------------- Ausgabe je Isomorphieklasse
def report(nets, p, title, ranks=True, show=50):
    print(f"--- {title}: {len(nets)} Netze (mit Wiederholungen bis auf H) ---")
    if not nets: return {}
    bad = [i for i, n in enumerate(nets) if not check_net(n, p)]
    print(f"Gültigkeit (Klassen sind Zerlegungen, Linien verschiedener Klassen treffen sich genau einmal): {len(nets) - len(bad)}/{len(nets)}")
    cf = canon_c(nets, p)
    groups = collections.OrderedDict()
    for n, c in zip(nets, cf): groups.setdefault(c['form'], []).append((n, c))
    print(f"Isomorphieklassen: {len(groups)}")
    summary = collections.Counter()
    for gi, (form, items) in enumerate(groups.items()):
        n, c = items[0]
        a = analyse_net(n, p, ranks=ranks)
        consistent = all(set(analyse_net(m, p)['zyk']) == set(cc['tripel']) for m, cc in items[:5])
        if a['wa_gleich'] is not True or set(a['zyk']) != set(c['tripel']) or a['d1'] != a['d2'] or not consistent:
            print("  WARNUNG: Prüfwege uneinig", a, c)
        summary[(a['k'], a['d1'], a['nzyk'], a['paar'])] += 1
        if gi < show:
            extra = f" Rang {a['rang']} Tripelrang ok {a['rang_tripel_ok']}" if ranks else ""
            print(f"  Klasse {gi}: k={a['k']} |Aut|={c['aut']} zyklisch {a['nzyk']}/{a['ntrip']} desarg D1={a['d1']} D2={a['d2']} "
                  f"Paarzwang={a['paar']} (am Anker {a['paar_anker']}) Treffer={len(items)}{extra} Hash={hash_form(form)}")
    print("Zusammenfassung (k, desarguessch, #zyklische Tripel, Paarzwang): Anzahl Klassen")
    for key, v in sorted(summary.items()): print(f"  {key}: {v}")
    return groups


def hash_form(form):
    import hashlib
    return hashlib.sha256(form.encode()).hexdigest()[:10]


# ---------------------------------------------------------------- Pilot p = 7, unabhängige Aufzählung
def transversals(p):
    res = []
    for h in itertools.permutations(range(p)):
        if len({(x + h[x]) % p for x in range(p)}) == p: res.append(frozenset(x * p + h[x] for x in range(p)))
    return res


def mates(p, T):
    by_pt = collections.defaultdict(list)
    for i, t in enumerate(T):
        for q in t: by_pt[q].append(i)
    out = []
    def rec(rem, chosen):
        if not rem: out.append(tuple(sorted(chosen, key=lambda i: min(T[i])))); return
        q = min(rem)
        for i in by_pt[q]:
            if T[i] <= rem: rec(rem - T[i], chosen + [i])
    rec(frozenset(range(p * p)), [])
    return out


def mate_labels(m, T, p):
    lab = [0] * (p * p)
    for j, i in enumerate(sorted(m, key=lambda i: min(T[i]))):
        for q in T[i]: lab[q] = j
    return lab


def pilot7(files):
    p = 7
    T = transversals(p)
    print(f"Python, unabhängig: Transversalen {len(T)}, durch den Ursprung {sum(1 for t in T if 0 in t)}")
    M = mates(p, T)
    print(f"Partner (Zerlegungen in {p} disjunkte Transversalen): {len(M)}")
    lab = [mate_labels(m, T, p) for m in M]
    def orth(a, b): return len({(a[q], b[q]) for q in range(p * p)}) == p * p
    adj = {i: set() for i in range(len(M))}
    for i, j in itertools.combinations(range(len(M)), 2):
        if orth(lab[i], lab[j]): adj[i].add(j); adj[j].add(i)
    print(f"orthogonale Partnerpaare: {sum(len(v) for v in adj.values()) // 2}")
    cliques = {1: [(i,) for i in range(len(M))]}
    for s in range(2, 6):
        cliques[s] = [c + (j,) for c in cliques[s - 1] for j in range(c[-1] + 1, len(M)) if all(j in adj[i] for i in c)]
    print("normierte Netze mit Ankern (Cliquen der Größe K): " + ", ".join(f"K={s}: {len(cliques[s])}" for s in range(1, 6)))
    maximal4 = [i for i in range(len(M)) if not adj[i]]
    print(f"4-Netze (K=1) ohne orthogonalen Partner (maximal als Netz mit Ankern): {len(maximal4)} von {len(M)}")
    res = {}
    for s in range(1, 6):
        nets = [anchors(p) + [lab[i] for i in c] for c in cliques[s]]
        forms_c = canon_c(nets, p)
        fc = collections.Counter(f['form'] for f in forms_c)
        # unabhängige Python-Form für je einen Vertreter jeder C-Klasse und Stichprobe weiterer
        rep = {}
        for n, f in zip(nets, forms_c): rep.setdefault(f['form'], (n, f))
        agree = all(canon_py(n, p) == (f['form'], f['aut']) for n, f in rep.values())
        print(f"K={s}: Isomorphieklassen (canon.c) {len(fc)}; Python-Form = C-Form und |Aut| gleich für alle Vertreter: {agree}")
        res[s] = (nets, set(fc))
    # Abgleich mit der C-Suche (Dateien p7k<K>.txt)
    for s in range(1, 6):
        f = files.get(s)
        if not f: continue
        cn = read_file(f, p)
        forms = {c['form'] for c in canon_c(cn, p)}
        print(f"Abgleich K={s}: C-Suche (bis auf H) {len(cn)} Lösungen, {len(forms)} Isomorphieklassen; gleich der Python-Aufzählung: {forms == res[s][1]}")
    # Maximale 4-Netze
    max_nets = [anchors(p) + [lab[i]] for i in maximal4]
    report(max_nets, p, "p=7: maximale 4-Netze (Anker + ein Partner ohne orthogonalen Partner)")
    for s in range(1, 6):
        report(res[s][0], p, f"p=7: alle Netze mit Ankern und K={s} weiteren Klassen (Python-Aufzählung)", show=20)


# ---------------------------------------------------------------- Kontrollen
def ag_net(p, slopes):
    """Klassen: x = c (Steigung None) und y − m x = c."""
    cl = []
    for m in slopes:
        if m is None: cl.append([x for x in range(p) for y in range(p)])
        else: cl.append([(y - m * x) % p for x in range(p) for y in range(p)])
    return cl


def evans_nets(p):
    """Netze aus quadratischen Orthomorphismen (Evans 1992, Pott 1993), wie evans.py (dreiteilnetze):
    Klassen x = c und y − f(x) = c für f in S ∪ {0}, f = theta_{a,b}. Alle inklusionsmaximalen Cliquen mit
    nichtlinearem Element und maximaler Größe."""
    Q = {x * x % p for x in range(1, p)}
    def theta(a, b): return [0] + [(a if x in Q else b) * x % p for x in range(1, p)]
    V = [(a, b) for a in range(1, p) for b in range(1, p) if a * b % p in Q]
    adj = {v: set() for v in V}
    for u, v in itertools.combinations(V, 2):
        if (u[0] - v[0]) * (u[1] - v[1]) % p in Q: adj[u].add(v); adj[v].add(u)
    out = []
    def bk(R, P_, X):
        if not P_ and not X: out.append(R); return
        piv = max(P_ | X, key=lambda w: len(adj[w] & P_))
        for v in list(P_ - adj[piv]):
            bk(R + [v], P_ & adj[v], X & adj[v]); P_ = P_ - {v}; X = X | {v}
    bk([], set(V), set())
    # nichtlineare Cliquen unterhalb der AG-Größe (Größe p − 1 ergibt AG(2, p) in anderer Koordinatisierung)
    nonlin = [c for c in out if any(a != b for a, b in c) and len(c) + 2 < p + 1]
    mx = max(len(c) for c in nonlin)
    nets = []
    for S in nonlin:
        if len(S) != mx: continue
        maps = [[0] * p] + [theta(a, b) for a, b in S]
        cl = [[x for x in range(p) for y in range(p)]] + [[(y - f[x]) % p for x in range(p) for y in range(p)] for f in maps]
        nets.append(cl)
    return nets, len(out), mx + 2


def normalize_to_anchors(classes, t, p, O=0):
    """Koordinaten zu einem zyklischen Tripel t = (A, B, C): Rückgabe der übrigen Klassen in Ankerkoordinaten."""
    A, B, C = (classes[i] for i in t)
    op, e, u, v, at = principal_loop(A, B, C, O, p)
    g = (e + 1) % p
    gam, x, s = {e: 0}, g, 1
    while x != e: gam[x] = s; s += 1; x = op[x][g]
    pt = [0] * (p * p)
    for q in range(p * p): pt[gam[u[A[q]]] * p + gam[v[B[q]]]] = q
    new = [[D[pt[nq]] for nq in range(p * p)] for D in classes]
    return [new[d] for d in range(len(classes)) if d not in t]


def origin_graph(c, p):
    l0 = c[0]
    h = [None] * p
    for q in range(p * p):
        if c[q] == l0: h[q // p] = q % p
    return "".join("0123456789A"[v] for v in h)


def main():
    cmd = sys.argv[1]
    if cmd == "pilot7":
        files = {int(a.split("=")[0]): a.split("=")[1] for a in sys.argv[2:]}
        pilot7(files)
    elif cmd == "netze":
        p, path, title = int(sys.argv[2]), sys.argv[3], sys.argv[4]
        ranks = len(sys.argv) > 5 and sys.argv[5] == "rang"
        report(read_file(path, p), p, title, ranks=ranks)
    elif cmd == "nichtdesarg":
        # nur die nicht desarguesschen Netze einer Datei (schnell: D1 zuerst)
        p, path, title = int(sys.argv[2]), sys.argv[3], sys.argv[4]
        nets = read_file(path, p)
        nd = [n for n in nets if not all(class_is_linear(c, p) for c in n)]   # Dateien sind in Ankerkoordinaten
        print(f"{title}: {len(nets)} Netze, davon nicht desarguessch nach D1: {len(nd)}; "
              f"desarguessch nach D1: {len(nets) - len(nd)}")
        d2 = sum(1 for n in nets if all(cyclic_witness(*(n[i] for i in t), p) for t in itertools.combinations(range(len(n)), 3)))
        print(f"  Kontrolle D2 (alle Tripel zyklisch, Zeuge W): {d2} Netze; gleich D1: {d2 == len(nets) - len(nd)}")
        report(nd, p, title + ", nicht desarguessch", ranks=True)
    elif cmd == "ag":
        p = int(sys.argv[2])
        n = ag_net(p, [None] + list(range(p)))
        report([n], p, f"Kontrolle AG(2,{p}) ({p + 1} Klassen)", ranks=True)
    elif cmd == "evans":
        p = int(sys.argv[2])
        nets, ncl, k = evans_nets(p)
        print(f"Evans/Pott p={p}: inklusionsmaximale Cliquen {ncl}, größte nichtlineare Netze mit {k} Klassen: {len(nets)}")
        groups = report(nets, p, f"Negativkontrolle Evans/Pott p={p}", ranks=True)
        # Normierung an einem zyklischen Tripel, Bueschel für netz fix
        if len(sys.argv) > 3:
            with open(sys.argv[3], "w") as f:
                for form, items in groups.items():
                    n, c = items[0]
                    t = c['tripel'][0]
                    rest = normalize_to_anchors(n, t, p)
                    f.write(" ".join(origin_graph(r, p) for r in rest) + " " + net_words(rest) + "\n")
    elif cmd == "fixcheck":
        # prüft, ob die normierten Evans-Klassen unter den Lösungen von netz fix sind
        p, bundles, sols = int(sys.argv[2]), sys.argv[3], sys.argv[4:]
        for line, sf in zip(open(bundles), sols):
            w = line.split(); K = len(w) // 2
            target = sorted(w[K:])
            found = [sorted(l.split()) for l in open(sf)]
            ev = [anchors(p) + [[ord(ch) - 97 for ch in s] for s in target]]
            print(f"Bündel {' '.join(w[:K])}: {len(found)} Lösungen, Evans-Netz darunter: {target in found}; "
                  f"normiertes Evans-Netz gültig: {check_net(ev[0], p)}")
    elif cmd == "pgl":
        # Bahnen von PGL(2,p) auf k-Teilmengen von PG(1,p) (Kontrolle für desarguessche Netze)
        p, k = int(sys.argv[2]), int(sys.argv[3])
        pts = list(range(p)) + [p]  # p = Unendlich
        def app(M, z):
            a, b, c, d = M
            if z == p: return p if c == 0 else a * pow(c, p - 2, p) % p
            num, den = (a * z + b) % p, (c * z + d) % p
            return p if den == 0 else num * pow(den, p - 2, p) % p
        G = [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p) if (a * d - b * c) % p]
        seen, orbits = set(), 0
        for S in itertools.combinations(pts, k):
            if S in seen: continue
            orbits += 1
            for M in G: seen.add(tuple(sorted(app(M, z) for z in S)))
        print(f"PGL(2,{p})-Bahnen auf {k}-Teilmengen von PG(1,{p}): {orbits}")
    else:
        raise SystemExit("unbekannter Befehl")


if __name__ == "__main__":
    main()
